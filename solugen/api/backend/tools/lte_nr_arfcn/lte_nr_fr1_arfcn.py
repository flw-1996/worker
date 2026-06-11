# 3GPP TS 38.104 NR FR1 ARFCN Calculator
from .band_tables import (
    BAND_INFO, BAND_ARFCN, BAND_BW_TABLE, NRB_TABLE,
    LTE_BAND_INFO, LTE_BAND_FREQ_INFO, LTE_BAND_BW_TABLE,
)

import random

# 3GPP TS 38.104 Table 5.4.2.1-1
def _arfcn_to_freq_mhz(arfcn: int) -> float:
    if arfcn <= 599999:
        return round(arfcn * 5 / 1000, 6)
    elif arfcn <= 2016666:
        return round(3000 + (arfcn - 600000) * 15 / 1000, 6)
    else:
        return round(24250.08 + (arfcn - 2016667) * 60 / 1000, 6)



def _freq_mhz_to_arfcn(freq_mhz: float) -> int:
    if freq_mhz < 3000:
        return int(freq_mhz * 1000 / 5)
    elif freq_mhz < 24250.08:
        return int(600000 + (freq_mhz - 3000) * 1000 / 15)
    else:
        return int(2016667 + (freq_mhz - 24250.08) * 1000 / 60)


_MULTI_SCS_BANDS = {"n41", "n48", "n77", "n78", "n79", "n90", "n104"}

def _default_scs(band: str) -> int:
    return 30 if band in _MULTI_SCS_BANDS else 15


def _lte_earfcn_to_freq(earfcn: int, fdl_low: float, ndl_offset: int) -> float:
    return round(fdl_low + 0.1 * (earfcn - ndl_offset), 4)


def nr_arfcn_to_freq_mhz(arfcn: int) -> float:
    return _arfcn_to_freq_mhz(arfcn)


def lte_earfcn_to_freq(earfcn: int, band=None) -> dict:
    if band is not None:
        b = str(band).upper().lstrip("B")
        b_key = f"B{b}"
        lte_info = LTE_BAND_INFO.get(int(b)) if b.isdigit() else None
        if lte_info is None:
            return {"error": f"LTE band '{band}' not found"}
        dl_freq = _lte_earfcn_to_freq(earfcn, lte_info["FDL_low"], lte_info["NDL_offset"])
        result = {"dl_freq_mhz": dl_freq}
        if lte_info["FUL_low"] is not None:
            ul_freq = round(dl_freq + (lte_info["FUL_low"] - lte_info["FDL_low"]), 4)
            result["ul_freq_mhz"] = ul_freq
        return result
    # No band: try to infer from EARFCN range
    for band_num, info in LTE_BAND_INFO.items():
        lo, hi = info["NDL_range"]
        if lo <= earfcn <= hi:
            dl_freq = _lte_earfcn_to_freq(earfcn, info["FDL_low"], info["NDL_offset"])
            result = {"dl_freq_mhz": dl_freq}
            if info["FUL_low"] is not None:
                result["ul_freq_mhz"] = round(dl_freq + (info["FUL_low"] - info["FDL_low"]), 4)
            return result
    return {"error": f"EARFCN {earfcn} not found in any LTE band"}


def _get_mixed_arfcn_by_band_cells(band_str: str, cells: list, adjacent: bool, default_scs: int) -> dict:
    """
    Mixed-RAT cell placement on a single band.
    band_str: NR band string e.g. "n1" (freq range shared by NR and LTE on same band number)
    cells: list of dicts, each with keys:
        rat: "nr" or "lte" (default "nr")
        bw: bandwidth MHz
        scs: NR SCS kHz (optional, auto-select if omitted)
        adjacent: per-cell adjacency to previous cell (optional, overrides global adjacent)
    """
    s = band_str.lower().strip()
    if s.startswith("n") and s[1:].isdigit():
        nr_band = s
        band_num = int(s[1:])
    elif (s.startswith("b") and s[1:].isdigit()) or s.isdigit():
        band_num = int(s.lstrip("b"))
        nr_band = f"n{band_num}"
    else:
        return {"error": f"Cannot parse band '{band_str}' for mixed mode"}

    nr_info = BAND_INFO.get(nr_band)
    lte_info = LTE_BAND_INFO.get(band_num)
    if not nr_info and not lte_info:
        return {"error": f"Band '{band_str}' not found in NR or LTE tables"}

    if nr_info and nr_info["dl_freq_range"][0] is not None:
        dl_low = nr_info["dl_freq_range"][0]
        dl_high = nr_info["dl_freq_range"][1]
        duplex_mode = nr_info["duplex_mode"]
    elif lte_info and lte_info["FDL_low"] is not None:
        _fi = LTE_BAND_FREQ_INFO.get(f"B{band_num}", {})
        dl_low = _fi.get("dl_freq_range", [lte_info["FDL_low"]])[0]
        dl_high = _fi.get("dl_freq_range", [None, round(lte_info["FDL_low"] + 0.1 * (lte_info["NDL_range"][1] - lte_info["NDL_offset"]), 4)])[1]
        duplex_mode = lte_info["duplex_mode"]
    else:
        return {"error": f"Band '{band_str}' has no DL frequency range"}

    def _make_nr_slot(arfcn, bw, _scs, _ul_dl_offset, _duplex_mode):
        freq = _arfcn_to_freq_mhz(arfcn)
        ul_freq = freq if _duplex_mode != "FDD" else freq + _ul_dl_offset
        half = bw / 2
        slot = {
            "rat": "nr", "dl_arfcn": arfcn, "dl_freq_mhz": round(freq, 3),
            "dl_freq_low_mhz": round(freq - half, 3), "dl_freq_high_mhz": round(freq + half, 3),
            "ul_arfcn": arfcn if _duplex_mode != "FDD" else _freq_mhz_to_arfcn(ul_freq),
            "ul_freq_mhz": round(ul_freq, 3),
        }
        if _duplex_mode == "FDD":
            slot["ul_freq_low_mhz"] = round(ul_freq - half, 3)
            slot["ul_freq_high_mhz"] = round(ul_freq + half, 3)
        return slot

    def _make_lte_slot_mixed(earfcn, bw, _lte_info):
        fdl_low = _lte_info["FDL_low"]
        ndl_offset = _lte_info["NDL_offset"]
        ful_low = _lte_info["FUL_low"]
        nul_offset = _lte_info["NUL_offset"]
        dl_freq = _lte_earfcn_to_freq(earfcn, fdl_low, ndl_offset)
        half = bw / 2
        slot = {
            "rat": "lte", "dl_earfcn": earfcn, "dl_freq_mhz": dl_freq,
            "dl_freq_low_mhz": round(dl_freq - half, 4), "dl_freq_high_mhz": round(dl_freq + half, 4),
        }
        if _lte_info["duplex_mode"] != "SDL" and ful_low is not None:
            ul_freq = round(dl_freq + (ful_low - fdl_low), 4)
            ul_earfcn = nul_offset + (earfcn - ndl_offset)
            slot["ul_earfcn"] = ul_earfcn
            slot["ul_freq_mhz"] = ul_freq
            if _lte_info["duplex_mode"] == "FDD":
                slot["ul_freq_low_mhz"] = round(ul_freq - half, 4)
                slot["ul_freq_high_mhz"] = round(ul_freq + half, 4)
        return slot

    def _valid_nr_arfcns(bw, _scs, center_min, center_max):
        nrb_map = NRB_TABLE.get(_scs, {})
        nrb = nrb_map.get(bw)
        if nrb is None:
            return []
        occ = nrb * 12 * _scs / 1000
        arfcn_key = f"{nr_band}_{_scs}" if nr_band in _MULTI_SCS_BANDS else nr_band
        arfcn_info = BAND_ARFCN.get(arfcn_key)
        if not arfcn_info:
            return []
        a_min, a_max = arfcn_info["dl_arfcn_range"]
        step = arfcn_info["Nref_step"]
        raw = int(center_min * 1000 / 5)
        a_start = a_min + ((raw - a_min + step - 1) // step) * step
        raw_end = int(center_max * 1000 / 5)
        a_end = min(a_min + ((raw_end - a_min) // step) * step, a_max)
        return [a for a in range(a_start, a_end + 1, step)
                if _arfcn_to_freq_mhz(a) - occ / 2 >= dl_low
                and _arfcn_to_freq_mhz(a) + occ / 2 <= dl_high]

    def _valid_lte_earfcns(bw, center_min, center_max):
        if not lte_info:
            return []
        fdl_low = lte_info["FDL_low"]
        ndl_offset = lte_info["NDL_offset"]
        ndl_min, ndl_max = lte_info["NDL_range"]
        half = bw / 2
        e_min = max(ndl_min, ndl_offset + round((center_min - fdl_low) / 0.1))
        e_max = min(ndl_max, ndl_offset + round((center_max - fdl_low) / 0.1))
        return [e for e in range(e_min, e_max + 1)
                if _lte_earfcn_to_freq(e, fdl_low, ndl_offset) - half >= dl_low
                and _lte_earfcn_to_freq(e, fdl_low, ndl_offset) + half <= dl_high]

    result_cells = []
    prev_high = dl_low

    for i, cell_spec in enumerate(cells):
        rat = cell_spec.get("rat", "nr").lower()
        bw = cell_spec["bw"]
        is_adj = cell_spec.get("adjacent", adjacent if i > 0 else None)
        min_after = sum(c["bw"] for c in cells[i + 1:])
        half = bw / 2

        if i == 0:
            c_min = dl_low + half
            c_max = dl_high - half - min_after
        elif is_adj:
            c_min = prev_high + half
            c_max = dl_high - half - min_after
        else:
            c_min = prev_high + half + 0.1
            c_max = dl_high - half - min_after

        if rat == "nr":
            _scs = cell_spec.get("scs") or default_scs or _default_scs(nr_band)
            nr_ul_info = BAND_INFO.get(nr_band, {})
            _ul_dl_offset = 0
            if nr_ul_info.get("ul_freq_range", [None])[0] is not None:
                _ul_dl_offset = nr_ul_info["ul_freq_range"][0] - nr_ul_info["dl_freq_range"][0]
            valid = _valid_nr_arfcns(bw, _scs, c_min, c_max)
            if not valid:
                return {"error": f"Cell {i+1} (NR, bw={bw}MHz, scs={_scs}kHz): no valid ARFCN"}
            chosen = valid[0] if is_adj else random.choice(valid)
            slot = _make_nr_slot(chosen, bw, _scs, _ul_dl_offset, duplex_mode)
            slot["scs_khz"] = _scs
            prev_high = _arfcn_to_freq_mhz(chosen) + half
        else:
            if not lte_info:
                return {"error": f"Cell {i+1}: LTE band B{band_num} not found"}
            allowed = LTE_BAND_BW_TABLE.get(band_num, [])
            if allowed and bw not in allowed:
                return {"error": f"Cell {i+1}: LTE bw={bw}MHz not supported for B{band_num}. Supported: {sorted(allowed)}"}
            valid = _valid_lte_earfcns(bw, c_min, c_max)
            if not valid:
                return {"error": f"Cell {i+1} (LTE, bw={bw}MHz): no valid EARFCN"}
            chosen = valid[0] if is_adj else random.choice(valid)
            slot = _make_lte_slot_mixed(chosen, bw, lte_info)
            prev_high = _lte_earfcn_to_freq(chosen, lte_info["FDL_low"], lte_info["NDL_offset"]) + half

        result_cells.append({"cell_index": i + 1, "bandwidth_mhz": bw, **slot})

    return {
        "band": band_str, "duplex_mode": duplex_mode,
        "cell_count": len(cells), "adjacent": adjacent,
        "total": len(cells), "results": result_cells,
    }


def get_arfcn_by_band_bandwidth(
    bandwidths: list = None,
    adjacent_flags: list = None,
    cells: list = None,
    bands: list = None,
    per_cell_raster: list = None,
    per_cell_scs: list = None,
) -> dict:
    """
    Args:
        bandwidths: Per-cell bandwidth list, e.g. [20, 20]
        adjacent_flags: Per-cell adjacency list (True = adjacent to previous cell)
        cells: Mixed-RAT cell list for mix mode (requires bands[0] as the shared band)
        bands: Per-cell band list (same length as bandwidths, or single entry for mixed-RAT mode)
        per_cell_raster: Per-cell NR raster kHz override
        per_cell_scs: Per-cell NR SCS kHz override
    """
    # Mixed-RAT mode
    if cells:
        if not bands:
            return {"error": "'bands' is required for mixed-RAT mode"}
        band_str = bands[0].lower().strip()
        return _get_mixed_arfcn_by_band_cells(band_str, cells, False, None)

    # Multi-band mode: place each cell within its own band's DL freq range,
    # avoiding all previously occupied DL intervals (regardless of band overlap).
    if bandwidths and bands and len(bands) == len(bandwidths):
        norm_bands = [b.lower().strip() for b in bands]

        def _get_dl_range(b):
            """Return (dl_low, dl_high) for any band string."""
            if b.startswith("n") and b[1:].isdigit():
                info = BAND_INFO.get(b)
                if info and info["dl_freq_range"][0] is not None:
                    return info["dl_freq_range"][0], info["dl_freq_range"][1]
            band_num = int(b.lstrip("nb")) if b.lstrip("nb").isdigit() else None
            if band_num is not None:
                info = LTE_BAND_FREQ_INFO.get(f"B{band_num}")
                if info and info["dl_freq_range"][0] is not None:
                    return info["dl_freq_range"][0], info["dl_freq_range"][1]
            return None, None

        def _min_start(occupied, band_lo, band_hi, is_adj):
            #Return the minimum low-edge for a new cell given occupied intervals in the same freq space
            touching = [hi for (lo, hi) in occupied if hi > band_lo and lo < band_hi]
            if not touching:
                return band_lo
            return max(touching) if is_adj else max(touching) + 0.1

        def _place_one_cell(b, bw, occupied_dl, occupied_ul, is_adj, scs, min_remaining=0, raster=None):
            """Place a single cell in band b, avoiding occupied DL and UL intervals.
            Returns (slot_dict, dl_lo, dl_hi, ul_lo, ul_hi) or raises ValueError.
            ul_lo/ul_hi are None for TDD/SDL bands.
            """
            is_nr = b.startswith("n") and b[1:].isdigit()
            half = bw / 2

            # SUL-only NR band: place on UL freq range, no DL
            if is_nr:
                nr_info = BAND_INFO[b]
                if nr_info["duplex_mode"] == "SUL":
                    ul_low, ul_high = nr_info["ul_freq_range"]
                    if ul_low is None:
                        raise ValueError(f"Band '{b}' has no UL frequency range")
                    arfcn_key = b
                    arfcn_info = BAND_ARFCN.get(arfcn_key)
                    if not arfcn_info or arfcn_info["ul_arfcn_range"][0] is None:
                        raise ValueError(f"No UL ARFCN info for SUL band {b}")
                    _scs = scs or _default_scs(b)
                    nrb_map = NRB_TABLE.get(_scs, {})
                    nrb = nrb_map.get(bw)
                    if nrb is None:
                        raise ValueError(f"BW {bw}MHz not in NRB table for SCS {_scs}kHz")
                    ul_min_low = _min_start(occupied_ul, ul_low, ul_high, is_adj)
                    c_min = max(ul_low + half, ul_min_low + half)
                    c_max = ul_high - half - min_remaining
                    if c_min > c_max:
                        raise ValueError(f"SUL band '{b}' has no room (bw={bw}MHz)")
                    a_min, a_max = arfcn_info["ul_arfcn_range"]
                    step = arfcn_info["Nref_step"]
                    raw = _freq_mhz_to_arfcn(c_min)
                    a_start = a_min + ((raw - a_min + step - 1) // step) * step
                    a_end = min(a_min + ((_freq_mhz_to_arfcn(c_max) - a_min) // step) * step, a_max)
                    valid = [a for a in range(a_start, a_end + 1, step)
                             if _arfcn_to_freq_mhz(a) >= c_min and _arfcn_to_freq_mhz(a) <= c_max]
                    if not valid:
                        raise ValueError(f"SUL band '{b}' (bw={bw}MHz, scs={_scs}kHz): no valid UL ARFCN")
                    chosen_a = valid[0] if is_adj else random.choice(valid)
                    freq = _arfcn_to_freq_mhz(chosen_a)
                    slot = {
                        "rat": "nr", "ul_arfcn": chosen_a, "ul_freq_mhz": round(freq, 3),
                        "ul_freq_low_mhz": round(freq - half, 3), "ul_freq_high_mhz": round(freq + half, 3),
                        "scs_khz": _scs,
                    }
                    placed_ul = (freq - half, freq + half)
                    return slot, None, None, placed_ul

            dl_low, dl_high = _get_dl_range(b)
            if dl_low is None:
                raise ValueError(f"Band '{b}' has no DL frequency range")

            # Resolve UL range and duplex mode
            if is_nr:
                nr_info = BAND_INFO[b]
                duplex_mode_b = nr_info["duplex_mode"]
                ul_low = nr_info["ul_freq_range"][0] if duplex_mode_b == "FDD" else None
                ul_high = nr_info["ul_freq_range"][1] if duplex_mode_b == "FDD" else None
                ul_offset = (ul_low - dl_low) if ul_low is not None else 0
            else:
                band_num = int(b.lstrip("nb"))
                lte_info = LTE_BAND_INFO.get(band_num)
                if not lte_info:
                    raise ValueError(f"LTE Band B{band_num} not found")
                duplex_mode_b = lte_info["duplex_mode"]
                ul_low = lte_info["FUL_low"] if duplex_mode_b == "FDD" else None
                _lte_fi = LTE_BAND_FREQ_INFO.get(f"B{band_num}", {})
                ul_high = _lte_fi.get("ul_freq_range", [None, None])[1] if _lte_fi.get("ul_freq_range") else (
                    round(ul_low + 0.1 * (lte_info["NUL_range"][1] - lte_info["NUL_offset"]), 4) if ul_low else None
                )
                ul_offset = (ul_low - lte_info["FDL_low"]) if ul_low is not None else 0

            dl_min_low = _min_start(occupied_dl, dl_low, dl_high, is_adj)
            c_min = max(dl_low + half, dl_min_low + half)
            c_max = dl_high - half - min_remaining

            if duplex_mode_b == "TDD" or duplex_mode_b == "SDL":
                # TDD/SDL: DL and UL share the same range (or no UL), no cross-constraint
                pass

            elif duplex_mode_b == "FDD" and ul_low is not None and ul_high is not None:
                if ul_low > dl_low:
                    # FDD UL > DL (e.g. n13, n14: UL 777–787, DL 746–756)
                    # UL center = DL center + ul_offset (ul_offset > 0)
                    # Constraint: ul_low <= DL_center + ul_offset - half  →  c_min >= ul_low - ul_offset + half
                    ul_c_min = ul_low - ul_offset + half
                    c_min = max(c_min, ul_c_min)
                    # Constraint: DL_center + ul_offset + half <= ul_high  →  c_max <= ul_high - ul_offset - half
                    ul_c_max = ul_high - ul_offset - half - min_remaining
                    c_max = min(c_max, ul_c_max)
                else:
                    # FDD DL > UL (normal FDD, e.g. n1, n66: DL higher than UL)
                    # UL center = DL center + ul_offset (ul_offset < 0)
                    # Constraint: DL_center + ul_offset + half <= ul_high  →  c_max <= ul_high - ul_offset - half
                    ul_c_max = ul_high - ul_offset - half - min_remaining
                    c_max = min(c_max, ul_c_max)
                    # Constraint: ul_low <= DL_center + ul_offset - half  →  c_min >= ul_low - ul_offset + half
                    ul_c_min = ul_low - ul_offset + half
                    c_min = max(c_min, ul_c_min)

            if c_min > c_max:
                dl_bw = round(dl_high - dl_low, 1)
                ul_bw = round(ul_high - ul_low, 1) if ul_low is not None and ul_high is not None else None
                limiting = []
                if ul_bw is not None and ul_bw < dl_bw:
                    limiting.append(f"UL band is narrower than DL ({ul_bw} MHz vs {dl_bw} MHz)")
                if dl_min_low > dl_low:
                    limiting.append(f"DL already occupied up to {round(dl_min_low, 1)} MHz")
                reason = "; ".join(limiting) if limiting else "band too narrow"
                raise ValueError(
                    f"Band '{b}' ({duplex_mode_b}): no room for {bw} MHz cell. {reason}. "
                    f"DL {dl_low}–{dl_high} MHz"
                    + (f", UL {ul_low}–{ul_high} MHz" if ul_low is not None else "")
                )

            if is_nr:
                _scs = scs or _default_scs(b)
                _raster = raster if raster else _default_scs(b)
                arfcn_key = f"{b}_{_raster}" if b in _MULTI_SCS_BANDS else b
                arfcn_info = BAND_ARFCN.get(arfcn_key)
                if not arfcn_info or arfcn_info["dl_arfcn_range"][0] is None:
                    raise ValueError(f"No ARFCN info for {b}")
                nrb_map = NRB_TABLE.get(_scs, {})
                nrb = nrb_map.get(bw)
                if nrb is None:
                    raise ValueError(f"BW {bw}MHz not in NRB table for SCS {_scs}kHz")
                occ_bw = nrb * 12 * _scs / 1000
                a_min, a_max = arfcn_info["dl_arfcn_range"]
                step = arfcn_info["Nref_step"]
                raw = _freq_mhz_to_arfcn(c_min)
                a_start = a_min + ((raw - a_min + step - 1) // step) * step
                raw_end = _freq_mhz_to_arfcn(c_max)
                a_end = min(a_min + ((raw_end - a_min) // step) * step, a_max)
                _ul_arfcn_offset = 0
                if nr_info["duplex_mode"] == "FDD" and arfcn_info["ul_arfcn_range"][0] is not None:
                    _ul_arfcn_offset = arfcn_info["dl_arfcn_range"][0] - arfcn_info["ul_arfcn_range"][0]
                valid = [a for a in range(a_start, a_end + 1, step)
                         if _arfcn_to_freq_mhz(a) >= c_min
                         and _arfcn_to_freq_mhz(a) <= c_max
                         and (ul_low is None or _arfcn_to_freq_mhz(a - _ul_arfcn_offset) - half >= ul_low)
                         and (ul_high is None or _arfcn_to_freq_mhz(a - _ul_arfcn_offset) + half <= ul_high)]
                if not valid:
                    raise ValueError(f"Band '{b}' (NR, bw={bw}MHz, scs={_scs}kHz): no valid ARFCN after occupied intervals")
                chosen_a = valid[0] if is_adj else random.choice(valid)
                freq = _arfcn_to_freq_mhz(chosen_a)
                arfcn_info_ul = BAND_ARFCN.get(arfcn_key)
                ul_arfcn = chosen_a
                if nr_info["duplex_mode"] == "FDD" and arfcn_info_ul and arfcn_info_ul["ul_arfcn_range"][0] is not None:
                    dl_arfcn_lo = arfcn_info_ul["dl_arfcn_range"][0]
                    ul_arfcn_lo = arfcn_info_ul["ul_arfcn_range"][0]
                    ul_arfcn = chosen_a - (dl_arfcn_lo - ul_arfcn_lo)
                ul_freq = _arfcn_to_freq_mhz(ul_arfcn) if nr_info["duplex_mode"] == "FDD" else freq
                slot = {
                    "rat": "nr", "dl_arfcn": chosen_a, "dl_freq_mhz": round(freq, 3),
                    "dl_freq_low_mhz": round(freq - half, 3), "dl_freq_high_mhz": round(freq + half, 3),
                    "scs_khz": _scs,
                }
                if nr_info["duplex_mode"] != "SDL":
                    slot["ul_arfcn"] = ul_arfcn
                    slot["ul_freq_mhz"] = round(ul_freq, 3)
                    slot["ul_freq_low_mhz"] = round(ul_freq - half, 3)
                    slot["ul_freq_high_mhz"] = round(ul_freq + half, 3)
                if nr_info["duplex_mode"] == "FDD":
                    slot["ul_freq_low_mhz"] = round(ul_freq - half, 3)
                    slot["ul_freq_high_mhz"] = round(ul_freq + half, 3)
                placed_ul = (ul_freq - half, ul_freq + half) if nr_info["duplex_mode"] == "FDD" else None
                return slot, freq - half, freq + half, placed_ul
            else:
                allowed = LTE_BAND_BW_TABLE.get(band_num, [])
                if allowed and bw not in allowed:
                    raise ValueError(f"LTE bw={bw}MHz not supported for B{band_num}. Supported: {sorted(allowed)}")
                fdl_low = lte_info["FDL_low"]
                ndl_offset = lte_info["NDL_offset"]
                ndl_min, ndl_max = lte_info["NDL_range"]
                nul_offset = lte_info["NUL_offset"]
                e_min = max(ndl_min, ndl_offset + round((c_min - fdl_low) / 0.1))
                e_max = min(ndl_max, ndl_offset + round((c_max - fdl_low) / 0.1))
                _ul_freq_info = LTE_BAND_FREQ_INFO.get(f"B{band_num}", {})
                ul_freq_high = _ul_freq_info.get("ul_freq_range", [None, None])[1] if _ul_freq_info.get("ul_freq_range") else None
                valid = [e for e in range(e_min, e_max + 1)
                         if _lte_earfcn_to_freq(e, fdl_low, ndl_offset) >= c_min
                         and _lte_earfcn_to_freq(e, fdl_low, ndl_offset) <= c_max
                         and (ul_freq_high is None or round(_lte_earfcn_to_freq(e, fdl_low, ndl_offset) + ul_offset + half, 4) <= ul_freq_high)]
                if not valid:
                    raise ValueError(f"Band B{band_num} (LTE, bw={bw}MHz): no valid EARFCN after occupied intervals")
                chosen_e = valid[0] if is_adj else random.choice(valid)
                dl_freq = _lte_earfcn_to_freq(chosen_e, fdl_low, ndl_offset)
                slot = {
                    "rat": "lte", "dl_earfcn": chosen_e, "dl_freq_mhz": dl_freq,
                    "dl_freq_low_mhz": round(dl_freq - half, 4), "dl_freq_high_mhz": round(dl_freq + half, 4),
                }
                placed_ul = None
                if lte_info["duplex_mode"] != "SDL" and ul_low is not None:
                    ul_freq = round(dl_freq + ul_offset, 4)
                    ul_earfcn = nul_offset + (chosen_e - ndl_offset)
                    slot["ul_earfcn"] = ul_earfcn
                    slot["ul_freq_mhz"] = ul_freq
                    if lte_info["duplex_mode"] == "FDD":
                        slot["ul_freq_low_mhz"] = round(ul_freq - half, 4)
                        slot["ul_freq_high_mhz"] = round(ul_freq + half, 4)
                        placed_ul = (ul_freq - half, ul_freq + half)
                return slot, dl_freq - half, dl_freq + half, placed_ul

        def _norm_band_num(b):
            #Normalize band string to integer for same-band comparison: 'n1', '1', 'b1' → 1
            s = b.lower().lstrip("nb")
            return int(s) if s.isdigit() else b

        norm_band_nums = [_norm_band_num(b) for b in norm_bands]

        # Pre-compute for each cell: total bw of subsequent cells in the same band
        # so c_max is capped to leave room for them.
        band_remaining_after = []  # minimum freq space needed after cell i for subsequent same-band cells
        for i in range(len(norm_bands)):
            remaining = 0.0
            for j in range(i + 1, len(norm_bands)):
                if norm_band_nums[j] != norm_band_nums[i]:
                    continue
                remaining += bandwidths[j]
                adj_j = adjacent_flags[j] if (adjacent_flags and j < len(adjacent_flags) and adjacent_flags[j] is not None) else False
                if not adj_j:
                    remaining += 0.1
            band_remaining_after.append(remaining)

        all_results = []
        occupied_dl = {}  # {band_num_key: [(lo, hi), ...]} — per-band DL occupied intervals
        occupied_ul = {}  # {band_num_key: [(lo, hi), ...]} — per-band UL occupied intervals
        for i, (b, bw) in enumerate(zip(norm_bands, bandwidths)):
            is_adj = adjacent_flags[i] if (adjacent_flags and i < len(adjacent_flags) and adjacent_flags[i] is not None) else False
            cell_raster = per_cell_raster[i] if (per_cell_raster and i < len(per_cell_raster)) else None
            cell_scs = per_cell_scs[i] if (per_cell_scs and i < len(per_cell_scs) and per_cell_scs[i] is not None) else None
            effective_scs = cell_scs or _default_scs(b)
            band_key = norm_band_nums[i]  # use normalized band number so NR/LTE on same band share occupied lists
            try:
                slot, dl_lo, dl_hi, placed_ul = _place_one_cell(
                    b, bw, occupied_dl.get(band_key, []), occupied_ul.get(band_key, []), is_adj, effective_scs,
                    band_remaining_after[i], cell_raster
                )
            except ValueError as e:
                return {"error": str(e)}
            if dl_lo is not None:
                occupied_dl.setdefault(band_key, []).append((dl_lo, dl_hi))
            if placed_ul:
                occupied_ul.setdefault(band_key, []).append(placed_ul)
            all_results.append({"cell_index": i + 1, "bandwidth_mhz": bw, "band": b, **slot})
        return {
            "bands": list(dict.fromkeys(norm_bands)),
            "cell_count": len(all_results),
            "total": len(all_results),
            "results": all_results,
        }

    return {"error": "'bands' is required for multi-band mode"}


def get_nr_band_raster() -> dict:
    #Return {band_num: [raster_khz, ...]} for NR bands with multiple raster options
    return {
        int(band.lstrip("n")): sorted(
            int(k.split("_")[1])
            for k in BAND_ARFCN
            if k.startswith(band + "_")
        )
        for band in _MULTI_SCS_BANDS
        if any(k.startswith(band + "_") for k in BAND_ARFCN)
    }


def get_band_freq_ranges() -> dict:
    #Return {nr: {band_num: {dl, ul}}, lte: {band_num: {dl, ul}}} for all bands
    nr = {
        int(k.lstrip("n")): {"dl": v["dl_freq_range"], "ul": v["ul_freq_range"]}
        for k, v in BAND_INFO.items()
    }
    lte = {}
    for k, v in LTE_BAND_INFO.items():
        fi = LTE_BAND_FREQ_INFO.get(f"B{k}", {})
        dl = fi.get("dl_freq_range") or [v["FDL_low"], round(v["FDL_low"] + 0.1 * (v["NDL_range"][1] - v["NDL_offset"]), 4)]
        ul_fi = fi.get("ul_freq_range")
        ul = ul_fi if ul_fi else ([v["FUL_low"], round(v["FUL_low"] + 0.1 * (v["NUL_range"][1] - v["NUL_offset"]), 4)] if v["FUL_low"] else None)
        lte[k] = {"dl": dl, "ul": ul}
    return {"nr_freq": nr, "lte_freq": lte}

