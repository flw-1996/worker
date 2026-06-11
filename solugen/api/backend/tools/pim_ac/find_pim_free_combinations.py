
from backend.tools.lte_nr_arfcn.lte_nr_fr1_arfcn import get_arfcn_by_band_bandwidth
from backend.tools.pim_ac.pim_ac import analyze_pim_ac


def _to_carriers(placed: list[dict]) -> list[dict]:
    carriers = []
    for i, c in enumerate(placed):
        bw_khz = c["bw_mhz"] * 1000
        if c.get("dl_freq_mhz") is not None:
            carriers.append({"id": f"DL{i}", "type": "DL", "f0": c["dl_freq_mhz"] * 1000, "bw": bw_khz})
        if c.get("ul_freq_mhz") is not None:
            carriers.append({"id": f"UL{i}", "type": "UL", "f0": c["ul_freq_mhz"] * 1000, "bw": bw_khz})
    return carriers


def _pim_range(placed: list[dict]) -> tuple[float, float]:
    edges = []
    for c in placed:
        bw_khz = c["bw_mhz"] * 1000
        if c.get("dl_freq_mhz") is not None:
            f = c["dl_freq_mhz"] * 1000
            edges += [f - bw_khz / 2, f + bw_khz / 2]
        if c.get("ul_freq_mhz") is not None:
            f = c["ul_freq_mhz"] * 1000
            edges += [f - bw_khz / 2, f + bw_khz / 2]
    span = max(edges) - min(edges)
    return min(edges) - span * 0.5, max(edges) + span * 0.5


def find_pim_free_combinations(
    cells: list[dict],
    orders: list[int] = None,
    scs_khz: int = None,
    range_left_khz: float = None,
    range_right_khz: float = None,
    max_attempts: int = 100000,
) -> dict:
    if orders is None:
        orders = [3, 5]

    n_cells = len(cells)
    names = [cell.get("name", f"cell{i+1}") for i, cell in enumerate(cells)]
    bws = [cell["bw"] for cell in cells]
    bands = []
    for cell in cells:
        band_num = int(str(cell["band"]).lower().lstrip("nb"))
        rat = cell.get("rat", "nr").lower()
        bands.append(f"b{band_num}" if rat == "lte" else f"n{band_num}")

    per_cell_scs = [cell.get("scs") or scs_khz for cell in cells]
    per_cell_raster = [cell.get("raster") for cell in cells]
    # adjacent_flags all False: let get_arfcn_by_band_bandwidth place randomly within each band
    adjacent_flags = [False] * n_cells

    # Validate once: a dry-run placement to catch config errors early
    probe = get_arfcn_by_band_bandwidth(
        bandwidths=bws, bands=bands,
        adjacent_flags=adjacent_flags,
        per_cell_scs=per_cell_scs,
        per_cell_raster=per_cell_raster,
    )
    if "error" in probe:
        return {"error": probe["error"]}

    def _place() -> list[dict] | None:
        r = get_arfcn_by_band_bandwidth(
            bandwidths=bws, bands=bands,
            adjacent_flags=adjacent_flags,
            per_cell_scs=per_cell_scs,
            per_cell_raster=per_cell_raster,
        )
        if "error" in r:
            return None
        placed = []
        for i, slot in enumerate(r["results"]):
            placed.append({
                "name": names[i],
                "bw_mhz": bws[i],
                "band": bands[i],
                "rat": slot.get("rat", "nr"),
                "dl_freq_mhz": slot.get("dl_freq_mhz"),
                "ul_freq_mhz": slot.get("ul_freq_mhz"),
                **{k: v for k, v in slot.items()
                   if k not in ("rat", "dl_freq_mhz", "ul_freq_mhz", "cell_index", "bandwidth_mhz", "band")},
            })
        return placed

    def _analyze(placed, chk_orders):
        rl, rr = (range_left_khz, range_right_khz) if (range_left_khz and range_right_khz) else _pim_range(placed)
        carriers = _to_carriers(placed)
        id_to_cell = {f"DL{i}": i for i in range(n_cells)}
        result = analyze_pim_ac(carriers, chk_orders, rl, rr)
        return {id_to_cell[dl_id] for dl_id in result["aggressor"] if dl_id in id_to_cell}

    def _search(chk_orders):
        # print(f"[PIM] orders={chk_orders} max_attempts={max_attempts}")
        failed_keys: set[tuple] = set()
        for attempt in range(1, max_attempts + 1):
            placed = _place()
            if placed is None:
                continue
            key = tuple(c["dl_freq_mhz"] for c in placed)
            if key in failed_keys:
                continue
            bad = _analyze(placed, chk_orders)
            freqs = ", ".join(f"{c['name']}={c['dl_freq_mhz']}MHz" for c in placed)
            if not bad:
                # print(f"[PIM] orders={chk_orders} SUCCESS at attempt={attempt}: {freqs}")
                return {"orders": chk_orders, "cells": placed, "attempts": attempt}
            # print(f"[PIM] orders={chk_orders} attempt={attempt} PIM detected: {freqs}")
            failed_keys.add(key)
        # print(f"[PIM] orders={chk_orders} reached max_attempts={max_attempts} without solution")
        return None

    result = _search(orders)
    if result:
        return result

    fallback = None
    if 5 in orders:
        fallback = _search([o for o in orders if o != 5])

    return {
        "error": f"No PIM-free combination found after {max_attempts} attempts (orders={orders})",
        "fallback": fallback,
    }
