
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
    ul_edges = []
    for c in placed:
        if c.get("ul_freq_mhz") is not None:
            f = c["ul_freq_mhz"] * 1000
            bw = c["bw_mhz"] * 1000
            ul_edges += [f - bw / 2, f + bw / 2]
    if not ul_edges:
        # TDD: fall back to DL edges
        for c in placed:
            if c.get("dl_freq_mhz") is not None:
                f = c["dl_freq_mhz"] * 1000
                bw = c["bw_mhz"] * 1000
                ul_edges += [f - bw / 2, f + bw / 2]
    return min(ul_edges), max(ul_edges)


def _get_victims(placed: list[dict], orders: list[int]) -> dict[int, list]:
    rl, rr = _pim_range(placed)
    carriers = _to_carriers(placed)
    n_cells = len(placed)
    id_to_name = {f"DL{i}": placed[i]["name"] for i in range(n_cells)}
    id_to_name.update({f"UL{i}": placed[i]["name"] for i in range(n_cells)})
    result = analyze_pim_ac(carriers, orders, rl, rr)
    grouped: dict[int, list] = {o: [] for o in orders}
    for ul_id, dl_hits in result["victim"].items():
        victim_name = id_to_name.get(ul_id, ul_id)
        seen_pim_ids: set[int] = set()
        for dl_id, hits in dl_hits.items():
            for hit in hits:
                pim = hit["pim"]
                if pim["id"] in seen_pim_ids:
                    continue
                seen_pim_ids.add(pim["id"])
                aggressors = list(dict.fromkeys(
                    id_to_name.get(comp["cid"], comp["cid"]) for comp in pim["components"]
                ))
                grouped.setdefault(pim["order"], []).append({
                    "cell": victim_name,
                    "pim_order": pim["order"],
                    "pim_center_mhz": round(pim["center"] / 1000, 4),
                    "pim_bw_mhz": round(pim["bw"] / 1000, 4),
                    "overlap_bw_mhz": round(hit["overlap_bw"] / 1000, 4),
                    "overlap_rate": round(hit["overlap_rate"], 4),
                    "aggressors": aggressors,
                })
    return grouped


def find_pim_with_order3(
    cells: list[dict],
    scs_khz: int = None,
    pim_mode: str = "order3_5",
    max_attempts: int = 100000,
) -> dict:
    """
    pim_mode:
      - "order3_5":    同时存在 3 阶和 5 阶 PIM
      - "order3_only": 只存在 3 阶 PIM，不存在 5 阶 PIM
      - "order5_only": 只存在 5 阶 PIM，不存在 3 阶 PIM

    Returns:
        成功时：
        {
            "cells": [...],
            "has_order3": True,
            "has_order5": bool,
            "victims": [...],      # 所有 PIM 干扰详情（3阶+5阶合并）
            "victims_order3": [...],
            "victims_order5": [...],
            "attempts": int
        }
        失败时：{"error": str}
    """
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
    adjacent_flags = [False] * n_cells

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

    failed_keys: set[tuple] = set()

    for attempt in range(1, max_attempts + 1):
        placed = _place()
        if placed is None:
            continue

        key = tuple(c["dl_freq_mhz"] for c in placed)
        if key in failed_keys:
            continue

        grouped = _get_victims(placed, [3, 5])
        victims_3 = grouped.get(3, [])
        victims_5 = grouped.get(5, [])
        has_order3 = bool(victims_3)
        has_order5 = bool(victims_5)

        # 根据 pim_mode 过滤
        if pim_mode == "order3_5" and not (has_order3 and has_order5):
            failed_keys.add(key)
            # print(f"[PIM] attempt={attempt} order3_5 mode: missing order-3 or order-5, skip")
            continue
        if pim_mode == "order3_only" and not (has_order3 and not has_order5):
            failed_keys.add(key)
            # print(f"[PIM] attempt={attempt} order3_only mode: condition not met, skip")
            continue
        if pim_mode == "order5_only" and not (has_order5 and not has_order3):
            failed_keys.add(key)
            # print(f"[PIM] attempt={attempt} order5_only mode: condition not met, skip")
            continue
        if pim_mode not in ("order3_5", "order3_only", "order5_only") and not has_order3:
            failed_keys.add(key)
            continue

        freqs = ", ".join(f"{c['name']}={c['dl_freq_mhz']}MHz" for c in placed)
        # print(f"[PIM3] attempt={attempt} SUCCESS ({pim_mode}): {freqs}")

        return {
            "cells": placed,
            "has_order3": has_order3,
            "has_order5": has_order5,
            "victims": victims_3 + victims_5,
            "victims_order3": victims_3,
            "victims_order5": victims_5,
            "attempts": attempt,
        }

    return {"error": f"No matching combination found after {max_attempts} attempts (mode={pim_mode})"}
