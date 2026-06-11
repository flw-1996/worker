
from itertools import combinations, permutations
from collections import defaultdict
from functools import lru_cache
from typing import Optional
from backend.tools.lte_nr_arfcn.arfcn_convert import arfcn_to_freq as nr_arfcn_to_freq_mhz, lte_earfcn_to_freq


@lru_cache(maxsize=64)
def _generate_coefficient_combinations(max_len: int, target_sum: int) -> list[tuple]:
    seen = set()

    def normalize(path):
        return tuple(sorted(path, key=lambda x: (-abs(x), -x)))

    def helper(path, sum_abs, depth, last_abs):
        if depth > max_len or sum_abs > target_sum:
            return
        if depth >= 1 and sum_abs == target_sum:
            seen.add(normalize(path))
            return
        for i in range(-target_sum, target_sum + 1):
            if i == 0:
                continue
            ai = abs(i)
            if last_abs is not None and ai > last_abs:
                continue
            path.append(i)
            helper(path, sum_abs + ai, depth + 1, ai)
            path.pop()

    helper([], 0, 0, None)
    return list(seen)


def _unique_permutations(arr: tuple) -> set:
    return set(permutations(arr))


def compute_pim(
    carriers: list[dict],
    orders: list[int],
    range_left: float,
    range_right: float,
) -> list[dict]:
    dl_carriers = sorted(
        [c for c in carriers if c.get("type") == "DL"],
        key=lambda c: int(c["id"][2:]) if isinstance(c["id"], str) and c["id"].startswith("DL") else c["id"]
    )

    results = []
    pim_id = 0

    for n in sorted(orders):
        if n < 2:
            continue

        coeff_combos = _generate_coefficient_combinations(len(dl_carriers), n)

        for coeffs_norm in coeff_combos:
            k = len(coeffs_norm)
            if k == 0 or k > len(dl_carriers):
                continue

            for indices in combinations(range(len(dl_carriers)), k):
                used = [dl_carriers[i] for i in indices]
                for coeffs in _unique_permutations(coeffs_norm):
                    f0s = [c * carrier["f0"] for c, carrier in zip(coeffs, used)]
                    bws = [abs(c) * carrier["bw"] for c, carrier in zip(coeffs, used)]
                    center = sum(f0s)
                    bw = sum(bws)

                    if center - bw / 2 > range_right or center + bw / 2 < range_left:
                        continue

                    components = [
                        {
                            "c": c,
                            "cid": carrier["id"],
                            "f0": carrier["f0"],
                            "bw": carrier["bw"],
                            "f0_contrib": f0_c,
                            "bw_contrib": bw_c,
                        }
                        for c, carrier, f0_c, bw_c in zip(coeffs, used, f0s, bws)
                    ]
                    results.append({
                        "id": pim_id,
                        "order": n,
                        "center": center,
                        "bw": bw,
                        "components": components,
                    })
                    pim_id += 1

    return results


def analyze_pim_ac(
    carriers: list[dict],
    orders: list[int],
    range_left: float,
    range_right: float,
) -> dict:

    pims = compute_pim(carriers, orders, range_left, range_right)

    ul_carriers = [c for c in carriers if c.get("type") == "UL"]
    dl_map = {c["id"]: c for c in carriers if c.get("type") == "DL"}

    aggressor: dict = {}  # dl_id -> {ul_id -> [hits]}
    victim: dict = {}     # ul_id -> {dl_id -> [hits]}

    for pim in pims:
        pim_lo = pim["center"] - pim["bw"] / 2
        pim_hi = pim["center"] + pim["bw"] / 2

        for ul in ul_carriers:
            ul_lo = ul["f0"] - ul["bw"] / 2
            ul_hi = ul["f0"] + ul["bw"] / 2

            overlap_lo = max(ul_lo, pim_lo)
            overlap_hi = min(ul_hi, pim_hi)
            overlap_bw = max(0.0, overlap_hi - overlap_lo)

            if overlap_bw <= 0:
                continue

            overlap_rate = overlap_bw / ul["bw"]
            hit = {"pim": pim, "overlap_bw": overlap_bw, "overlap_rate": overlap_rate}

            involved_dl_ids = {comp["cid"] for comp in pim["components"] if comp["cid"] in dl_map}
            for dl_id in involved_dl_ids:
                aggressor.setdefault(dl_id, {}).setdefault(ul["id"], []).append(hit)
                victim.setdefault(ul["id"], {}).setdefault(dl_id, []).append(hit)

    return {"pims": pims, "aggressor": aggressor, "victim": victim}


def has_pim_victim_incremental(
    existing_carriers: list[dict],
    new_carriers: list[dict],
    orders: list[int],
    range_left: float,
    range_right: float,
) -> bool:
    all_carriers = existing_carriers + new_carriers
    dl_all = sorted([c for c in all_carriers if c.get("type") == "DL"], key=lambda c: c["id"])
    ul_all = [c for c in all_carriers if c.get("type") == "UL"]
    if not ul_all:
        return False

    new_dl_ids = {c["id"] for c in new_carriers if c.get("type") == "DL"}
    new_ul_ranges = [(c["f0"] - c["bw"] / 2, c["f0"] + c["bw"] / 2)
                     for c in new_carriers if c.get("type") == "UL"]
    all_ul_ranges = [(c["f0"] - c["bw"] / 2, c["f0"] + c["bw"] / 2) for c in ul_all]

    for n in sorted(orders):
        if n < 2:
            continue
        coeff_combos = _generate_coefficient_combinations(len(dl_all), n)
        for coeffs_norm in coeff_combos:
            k = len(coeffs_norm)
            if k == 0 or k > len(dl_all):
                continue
            for indices in combinations(range(len(dl_all)), k):
                used = [dl_all[i] for i in indices]
                used_ids = {c["id"] for c in used}
                has_new_dl = bool(used_ids & new_dl_ids)
                # Skip pure-old-DL combos when there are no new UL carriers
                if not has_new_dl and not new_ul_ranges:
                    continue
                for coeffs in _unique_permutations(coeffs_norm):
                    center = sum(c * carrier["f0"] for c, carrier in zip(coeffs, used))
                    bw = sum(abs(c) * carrier["bw"] for c, carrier in zip(coeffs, used))
                    pim_lo = center - bw / 2
                    pim_hi = center + bw / 2
                    if pim_lo > range_right or pim_hi < range_left:
                        continue
                    # Pure-old-DL PIM: only check new UL victims
                    if not has_new_dl:
                        for ul_lo, ul_hi in new_ul_ranges:
                            if min(ul_hi, pim_hi) > max(ul_lo, pim_lo):
                                return True
                    else:
                        # New-DL-involved PIM: check all UL victims
                        for ul_lo, ul_hi in all_ul_ranges:
                            if min(ul_hi, pim_hi) > max(ul_lo, pim_lo):
                                return True
    return False


def check_pim(
    cells: list[dict],
    orders: list[int] = None,
    base_url: str = "https://solugen.cnbj.gic.ericsson.se/solu/tools/pim/visualizer",
) -> dict:
    """
    Check whether a given set of cells (with known frequencies) are PIM-free.

    Each cell dict supports:
        dl_freq_mhz:  DL center frequency in MHz  (required if dl_arfcn not given)
        dl_arfcn:     NR DL ARFCN                 (required if dl_freq_mhz not given)
        ul_freq_mhz:  UL center frequency in MHz  (optional; derived from duplex offset if omitted)
        ul_arfcn:     NR UL ARFCN                 (optional; used to derive ul_freq_mhz)
        dl_earfcn:    LTE DL EARFCN               (optional; used to derive dl_freq_mhz for LTE)
        ul_earfcn:    LTE UL EARFCN               (optional)
        bw:           channel bandwidth in MHz     (required)
        name:         cell label                   (optional)

    Returns:
        {
            "pim_free": bool,
            "orders": [int, ...],
            "cells": [{"name", "dl_freq_mhz", "ul_freq_mhz", "bw_mhz"}, ...],
            "victims": [          # only present when pim_free=False
                {
                    "cell": str,          # victim cell name
                    "pim_order": int,
                    "pim_center_mhz": float,
                    "pim_bw_mhz": float,
                    "overlap_bw_mhz": float,
                    "overlap_rate": float,   # 0-1
                    "aggressors": [str, ...]  # aggressor cell names
                }
            ]
        }
    """
    if orders is None:
        orders = [3, 5]

    # Build carrier list from cell specs
    carriers: list[dict] = []
    cell_names: list[str] = []
    placed: list[dict] = []

    for i, cell in enumerate(cells):
        name = cell.get("name", f"cell{i + 1}")
        cell_names.append(name)
        bw = float(cell["bw"])
        bw_khz = bw * 1000

        # Resolve DL freq
        rat = cell.get("rat", "nr").lower()
        if cell.get("dl_freq_mhz") is not None:
            dl_freq = float(cell["dl_freq_mhz"])
        elif cell.get("dl_arfcn") is not None:
            if rat == "lte":
                r = lte_earfcn_to_freq(cell["dl_arfcn"], cell.get("band"))
                if "error" in r:
                    return {"error": f"Cell '{name}': {r['error']}"}
                dl_freq = r["dl_freq_mhz"]
            else:
                dl_freq = nr_arfcn_to_freq_mhz(cell["dl_arfcn"])
        elif cell.get("dl_earfcn") is not None:
            r = lte_earfcn_to_freq(cell["dl_earfcn"], cell.get("band"))
            if "error" in r:
                return {"error": f"Cell '{name}': {r['error']}"}
            dl_freq = r["dl_freq_mhz"]
        else:
            return {"error": f"Cell '{name}': must provide dl_freq_mhz or dl_arfcn"}

        # Resolve UL freq
        if cell.get("ul_freq_mhz") is not None:
            ul_freq = float(cell["ul_freq_mhz"])
        elif cell.get("ul_arfcn") is not None:
            if rat == "lte":
                r = lte_earfcn_to_freq(cell["ul_arfcn"], cell.get("band"))
                if "error" in r:
                    return {"error": f"Cell '{name}': {r['error']}"}
                ul_freq = r.get("ul_freq_mhz") or r.get("dl_freq_mhz")
            else:
                ul_freq = nr_arfcn_to_freq_mhz(cell["ul_arfcn"])
        elif cell.get("ul_earfcn") is not None:
            r = lte_earfcn_to_freq(cell["ul_earfcn"], cell.get("band"))
            if "error" in r:
                return {"error": f"Cell '{name}': {r['error']}"}
            ul_freq = r.get("ul_freq_mhz") or r.get("dl_freq_mhz")
        else:
            ul_freq = None  # TDD or SDL — no separate UL

        carriers.append({"id": f"DL{i}", "type": "DL", "f0": dl_freq * 1000, "bw": bw_khz})
        if ul_freq is not None:
            carriers.append({"id": f"UL{i}", "type": "UL", "f0": ul_freq * 1000, "bw": bw_khz})

        placed.append({"name": name, "dl_freq_mhz": dl_freq, "ul_freq_mhz": ul_freq, "bw_mhz": bw})

    if not carriers:
        return {"error": "No valid cells provided"}

    # Determine analysis window
    all_edges = []
    for c in carriers:
        all_edges.append(c["f0"] - c["bw"] / 2)
        all_edges.append(c["f0"] + c["bw"] / 2)
    span = max(all_edges) - min(all_edges)
    range_left  = min(all_edges) - span * 0.5
    range_right = max(all_edges) + span * 0.5

    result = analyze_pim_ac(carriers, orders, range_left, range_right)

    # Map carrier id back to cell name
    id_to_name = {f"DL{i}": cell_names[i] for i in range(len(cell_names))}
    id_to_name.update({f"UL{i}": cell_names[i] for i in range(len(cell_names))})

    viz_url = build_visualizer_url(cells, base_url=base_url)

    if not result["victim"]:
        return {
            "pim_free": True,
            "orders": orders,
            "cells": placed,
            "visualizer_url": viz_url,
        }

    victims = []
    for ul_id, dl_hits in result["victim"].items():
        victim_name = id_to_name.get(ul_id, ul_id)
        for dl_id, hits in dl_hits.items():
            for hit in hits:
                pim = hit["pim"]
                aggressors = [id_to_name.get(comp["cid"], comp["cid"]) for comp in pim["components"]]
                victims.append({
                    "cell": victim_name,
                    "pim_order": pim["order"],
                    "pim_center_mhz": round(pim["center"] / 1000, 4),
                    "pim_bw_mhz": round(pim["bw"] / 1000, 4),
                    "overlap_bw_mhz": round(hit["overlap_bw"] / 1000, 4),
                    "overlap_rate": round(hit["overlap_rate"], 4),
                    "aggressors": list(dict.fromkeys(aggressors)),
                })

    return {
        "pim_free": False,
        "orders": orders,
        "cells": placed,
        "victims": victims,
        "visualizer_url": viz_url,
    }


def build_visualizer_url(cells: list[dict], base_url: str = "https://solugen.cnbj.gic.ericsson.se/solu/tools/pim/visualizer") -> str:
    """
    Build a PIM Visualizer URL pre-populated with the given cells.

    Each cell dict: same schema as check_pim (dl_freq_mhz/dl_arfcn, ul_freq_mhz/ul_arfcn, bw, name).
    Returns a URL string with `data` query param containing the carrier JSON.
    """
    import json as _json
    import urllib.parse

    carriers = []
    for i, cell in enumerate(cells):
        name = cell.get("name", f"cell{i + 1}")
        bw_khz = float(cell["bw"]) * 1000

        rat = cell.get("rat", "nr").lower()
        if cell.get("dl_freq_mhz") is not None:
            dl_f0 = float(cell["dl_freq_mhz"]) * 1000
        elif cell.get("dl_arfcn") is not None:
            if rat == "lte":
                r = lte_earfcn_to_freq(cell["dl_arfcn"], cell.get("band"))
                dl_f0 = r["dl_freq_mhz"] * 1000 if "error" not in r else None
            else:
                dl_f0 = nr_arfcn_to_freq_mhz(cell["dl_arfcn"]) * 1000
        elif cell.get("dl_earfcn") is not None:
            r = lte_earfcn_to_freq(cell["dl_earfcn"], cell.get("band"))
            dl_f0 = r["dl_freq_mhz"] * 1000 if "error" not in r else None
        else:
            dl_f0 = None
        if dl_f0 is None:
            continue

        def _compact(v): return int(v) if v == int(v) else v
        carriers.append({"type": "DL", "name": name, "f0": _compact(dl_f0), "bw": _compact(bw_khz)})

        if cell.get("ul_freq_mhz") is not None:
            ul_f0 = float(cell["ul_freq_mhz"]) * 1000
        elif cell.get("ul_arfcn") is not None:
            if rat == "lte":
                r = lte_earfcn_to_freq(cell["ul_arfcn"], cell.get("band"))
                ul_f0 = (r.get("ul_freq_mhz") or r.get("dl_freq_mhz")) * 1000 if "error" not in r else None
            else:
                ul_f0 = nr_arfcn_to_freq_mhz(cell["ul_arfcn"]) * 1000
        elif cell.get("ul_earfcn") is not None:
            r = lte_earfcn_to_freq(cell["ul_earfcn"], cell.get("band"))
            ul_f0 = (r.get("ul_freq_mhz") or r.get("dl_freq_mhz")) * 1000 if "error" not in r else None
        else:
            ul_f0 = None

        if ul_f0 is not None:
            carriers.append({"type": "UL", "name": name, "f0": _compact(ul_f0), "bw": _compact(bw_khz)})

    data_param = urllib.parse.quote(_json.dumps(carriers, separators=(",", ":")), safe="")
    return f"{base_url}#data={data_param}"
