from .band_tables import BAND_INFO, BAND_ARFCN, LTE_BAND_INFO, LTE_BAND_FREQ_INFO, LTE_BAND_BW_TABLE

_MULTI_SCS_BANDS = {"n41", "n48", "n77", "n78", "n79", "n90", "n104"}


def arfcn_to_freq(arfcn: int) -> float:
    if arfcn <= 599999:
        # 0 - 3000 MHz: FREF = NREF × 5 kHz
        return round(arfcn * 5 / 1000, 6)
    elif arfcn <= 2016666:
        # 3000 - 24250 MHz: FREF = 3000 MHz + (NREF - 600000) × 15 kHz
        return round(3000 + (arfcn - 600000) * 15 / 1000, 6)
    else:
        # 24250.08 - 100000 MHz (FR2): FREF = 24250.08 MHz + (NREF - 2016667) × 60 kHz
        return round(24250.08 + (arfcn - 2016667) * 60 / 1000, 6)


def freq_to_arfcn(freq_mhz: float) -> int:
    if freq_mhz < 3000:
        # 0 - 3000 MHz: NREF = FREF / 5 kHz
        return int(freq_mhz * 1000 / 5)
    elif freq_mhz < 24250.08:
        # 3000 - 24250 MHz: NREF = 600000 + (FREF - 3000 MHz) / 15 kHz
        return int(600000 + (freq_mhz - 3000) * 1000 / 15)
    else:
        # 24250.08 - 100000 MHz (FR2): NREF = 2016667 + (FREF - 24250.08 MHz) / 60 kHz
        return int(2016667 + (freq_mhz - 24250.08) * 1000 / 60)


def validate_arfcn_step(arfcn: int, band: str, scs_khz: int = None) -> str | None:
    b = band.lower().strip()
    key = f"{b}_{scs_khz}" if scs_khz and b in _MULTI_SCS_BANDS else b
    info = BAND_ARFCN.get(key) or BAND_ARFCN.get(f"{b}_15") or BAND_ARFCN.get(f"{b}_30")
    if not info or info["dl_arfcn_range"][0] is None:
        return None
    step, lo = info["Nref_step"], info["dl_arfcn_range"][0]
    if (arfcn - lo) % step != 0:
        return f"ARFCN {arfcn} not applicable for {b}: not a multiple of Nref_step={step} (base={lo})"
    return None


def get_band_info(band: str) -> dict:
    band = band.lower().strip()
    if band not in BAND_INFO:
        return {"error": f"Band '{band}' not supported"}
    info = BAND_INFO[band]
    arfcn_key = band if band in BAND_ARFCN else f"{band}_15" if f"{band}_15" in BAND_ARFCN else f"{band}_30"
    arfcn = BAND_ARFCN.get(arfcn_key, {})
    from .band_tables import BAND_BW_TABLE
    bw_table = BAND_BW_TABLE.get(band, {})
    dl = info["dl_freq_range"]
    ul = info["ul_freq_range"]
    duplex_spacing = round(dl[0] - ul[0], 3) if dl[0] is not None and ul[0] is not None else None
    nref_step_by_scs = None
    delta_f_raster_by_scs = None
    if band in _MULTI_SCS_BANDS:
        nref_step_by_scs = {}
        delta_f_raster_by_scs = {}
        for key, val in BAND_ARFCN.items():
            if key.startswith(band + "_"):
                scs = key.split("_")[1]
                nref_step_by_scs[int(scs)] = val["Nref_step"]
                delta_f_raster_by_scs[int(scs)] = val["delta_f_raster"]
    return {
        "band": band,
        "duplex_mode": info["duplex_mode"],
        "dl_freq_range": dl,
        "ul_freq_range": ul,
        "duplex_spacing_mhz": duplex_spacing,
        "dl_arfcn_range": arfcn.get("dl_arfcn_range"),
        "ul_arfcn_range": arfcn.get("ul_arfcn_range"),
        "nref_step": arfcn.get("Nref_step"),
        "delta_f_raster": arfcn.get("delta_f_raster"),
        "nref_step_by_scs": nref_step_by_scs,
        "delta_f_raster_by_scs": delta_f_raster_by_scs,
        "supported_bw": bw_table,
    }


def list_bands() -> list:
    return sorted(BAND_INFO.keys(), key=lambda b: int(''.join(filter(str.isdigit, b))))


def nr_convert(arfcn: int = None, freq_mhz: float = None, band: str = None, scs_khz: int = None) -> dict:
    if arfcn is None and freq_mhz is None:
        return {"error": "Provide either arfcn or freq_mhz"}

    if arfcn is not None:
        freq = arfcn_to_freq(arfcn)
        result = {"arfcn": arfcn, "freq_mhz": freq}
        if band:
            b = band.lower().strip()
            info = BAND_INFO.get(b)
            if not info:
                return {"error": f"Band '{b}' not supported"}
            
            key = f"{b}_{scs_khz}" if scs_khz and b in _MULTI_SCS_BANDS else b
            arfcn_info = BAND_ARFCN.get(key) or BAND_ARFCN.get(f"{b}_15") or BAND_ARFCN.get(f"{b}_30")
            
            dl = info["dl_freq_range"]
            ul = info["ul_freq_range"]
            in_dl = dl[0] is not None and dl[0] <= freq <= dl[1]
            in_ul = ul[0] is not None and ul[0] <= freq <= ul[1]
            
            # Check if ARFCN is in DL range
            if in_dl:
                warnings = []
                warn = validate_arfcn_step(arfcn, b, scs_khz)
                if warn:
                    warnings.append(warn)
                result["band"] = b
                result["duplex_mode"] = info["duplex_mode"]
                # For TDD bands, UL = DL
                if info["duplex_mode"] == "TDD":
                    result["ul_arfcn"] = arfcn
                    result["ul_freq_mhz"] = freq
                # For FDD bands, calculate and validate UL ARFCN
                elif info["duplex_mode"] == "FDD" and ul[0] is not None and arfcn_info:
                    if arfcn_info["ul_arfcn_range"][0] is not None:
                        ul_arfcn_lo, ul_arfcn_hi = arfcn_info["ul_arfcn_range"]
                        dl_arfcn_lo, dl_arfcn_hi = arfcn_info["dl_arfcn_range"]
                        ul_arfcn = arfcn - (dl_arfcn_lo - ul_arfcn_lo)
                        ul_freq = arfcn_to_freq(ul_arfcn)
                        result["ul_arfcn"] = ul_arfcn
                        result["ul_freq_mhz"] = ul_freq
                        if ul_arfcn < ul_arfcn_lo or ul_arfcn > ul_arfcn_hi:
                            warnings.append(f"DL ARFCN {arfcn} maps to UL ARFCN {ul_arfcn}, which is out of UL range [{ul_arfcn_lo}, {ul_arfcn_hi}]")
                if warnings:
                    result["warning"] = "; ".join(warnings)
                return result
            
            # Check if ARFCN is in UL range
            elif in_ul:
                warnings = []
                duplex_mode = info["duplex_mode"]
                # For SUL bands, discard the initial DL keys and return UL only
                if duplex_mode == "SUL":
                    result = {"band": b, "duplex_mode": duplex_mode,
                              "ul_arfcn": arfcn, "ul_freq_mhz": freq}
                    return result
                result["band"] = b
                result["duplex_mode"] = duplex_mode
                result["note"] = "Input interpreted as UL ARFCN"
                result["ul_arfcn"] = arfcn
                result["ul_freq_mhz"] = freq
                # For FDD bands, calculate and validate DL ARFCN
                if duplex_mode == "FDD" and dl[0] is not None and arfcn_info:
                    if arfcn_info["dl_arfcn_range"][0] is not None:
                        ul_arfcn_lo, ul_arfcn_hi = arfcn_info["ul_arfcn_range"]
                        dl_arfcn_lo, dl_arfcn_hi = arfcn_info["dl_arfcn_range"]
                        dl_arfcn = arfcn + (dl_arfcn_lo - ul_arfcn_lo)
                        dl_freq = arfcn_to_freq(dl_arfcn)
                        result["arfcn"] = dl_arfcn
                        result["freq_mhz"] = dl_freq
                        if dl_arfcn < dl_arfcn_lo or dl_arfcn > dl_arfcn_hi:
                            warnings.append(f"UL ARFCN {arfcn} maps to DL ARFCN {dl_arfcn}, which is out of DL range [{dl_arfcn_lo}, {dl_arfcn_hi}]")
                if warnings:
                    result["warning"] = "; ".join(warnings)
                return result
            
            else:
                # ARFCN is out of both DL and UL frequency range — return warning only, no calculation
                if arfcn_info:
                    dl_arfcn_lo, dl_arfcn_hi = arfcn_info.get("dl_arfcn_range", [None, None])
                    ul_arfcn_lo, ul_arfcn_hi = arfcn_info.get("ul_arfcn_range", [None, None])
                    in_dl_arfcn = dl_arfcn_lo is not None and dl_arfcn_lo <= arfcn <= dl_arfcn_hi
                    in_ul_arfcn = ul_arfcn_lo is not None and ul_arfcn_lo <= arfcn <= ul_arfcn_hi
                    if not in_dl_arfcn and not in_ul_arfcn:
                        w = f"ARFCN {arfcn} is out of range for {b}: DL ARFCN=[{dl_arfcn_lo}, {dl_arfcn_hi}], UL ARFCN=[{ul_arfcn_lo}, {ul_arfcn_hi}]"
                    else:
                        w = f"ARFCN {arfcn} (freq {freq} MHz) is out of frequency range for {b}: DL={dl[0]}–{dl[1]} MHz, UL={ul[0]}–{ul[1]} MHz"
                else:
                    w = f"ARFCN {arfcn} (freq {freq} MHz) is out of range for {b}: DL={dl[0]}–{dl[1]} MHz, UL={ul[0]}–{ul[1]} MHz"
                return {"warning": w}
        return result

    # freq_mhz → arfcn
    computed_arfcn = freq_to_arfcn(freq_mhz)
    result = {"freq_mhz": freq_mhz, "arfcn": computed_arfcn}
    if band:
        b = band.lower().strip()
        info = BAND_INFO.get(b)
        if not info:
            return {"error": f"Band '{b}' not supported"}
        
        key = f"{b}_{scs_khz}" if scs_khz and b in _MULTI_SCS_BANDS else b
        arfcn_info = BAND_ARFCN.get(key) or BAND_ARFCN.get(f"{b}_15") or BAND_ARFCN.get(f"{b}_30")
        
        dl = info["dl_freq_range"]
        ul = info["ul_freq_range"]
        in_dl = dl[0] is not None and dl[0] <= freq_mhz <= dl[1]
        in_ul = ul[0] is not None and ul[0] <= freq_mhz <= ul[1]
        
        # Check if frequency is in DL range
        if in_dl:
            warnings = []
            warn = validate_arfcn_step(computed_arfcn, b, scs_khz)
            if warn:
                warnings.append(warn)
            result["band"] = b
            result["duplex_mode"] = info["duplex_mode"]
            # For TDD bands, UL = DL
            if info["duplex_mode"] == "TDD":
                result["ul_arfcn"] = computed_arfcn
                result["ul_freq_mhz"] = freq_mhz
            # For FDD bands, calculate and validate UL ARFCN
            elif info["duplex_mode"] == "FDD" and ul[0] is not None and arfcn_info:
                if arfcn_info["ul_arfcn_range"][0] is not None:
                    ul_arfcn_lo, ul_arfcn_hi = arfcn_info["ul_arfcn_range"]
                    dl_arfcn_lo, dl_arfcn_hi = arfcn_info["dl_arfcn_range"]
                    ul_arfcn = computed_arfcn - (dl_arfcn_lo - ul_arfcn_lo)
                    ul_freq = arfcn_to_freq(ul_arfcn)
                    result["ul_arfcn"] = ul_arfcn
                    result["ul_freq_mhz"] = ul_freq
                    if ul_arfcn < ul_arfcn_lo or ul_arfcn > ul_arfcn_hi:
                        warnings.append(f"DL ARFCN {computed_arfcn} maps to UL ARFCN {ul_arfcn}, which is out of UL range [{ul_arfcn_lo}, {ul_arfcn_hi}]")
            if warnings:
                result["warning"] = "; ".join(warnings)
            return result
        
        # Check if frequency is in UL range
        elif in_ul:
            warnings = []
            duplex_mode = info["duplex_mode"]
            ul_arfcn = computed_arfcn
            # For SUL bands, discard the initial DL keys and return UL only
            if duplex_mode == "SUL":
                return {"band": b, "duplex_mode": duplex_mode,
                        "ul_arfcn": ul_arfcn, "ul_freq_mhz": freq_mhz}
            result["band"] = b
            result["duplex_mode"] = duplex_mode
            result["note"] = "Input interpreted as UL frequency"
            result["ul_arfcn"] = ul_arfcn
            result["ul_freq_mhz"] = freq_mhz
            # For FDD bands, calculate and validate DL ARFCN
            if duplex_mode == "FDD" and dl[0] is not None and arfcn_info:
                if arfcn_info["dl_arfcn_range"][0] is not None:
                    ul_arfcn_lo, ul_arfcn_hi = arfcn_info["ul_arfcn_range"]
                    dl_arfcn_lo, dl_arfcn_hi = arfcn_info["dl_arfcn_range"]
                    dl_arfcn = computed_arfcn + (dl_arfcn_lo - ul_arfcn_lo)
                    dl_freq = arfcn_to_freq(dl_arfcn)
                    result["arfcn"] = dl_arfcn
                    result["freq_mhz"] = dl_freq
                    if dl_arfcn < dl_arfcn_lo or dl_arfcn > dl_arfcn_hi:
                        warnings.append(f"UL ARFCN {computed_arfcn} maps to DL ARFCN {dl_arfcn}, which is out of DL range [{dl_arfcn_lo}, {dl_arfcn_hi}]")
            if warnings:
                result["warning"] = "; ".join(warnings)
            return result
        
        else:
            # Frequency is out of both DL and UL range — return warning only, no calculation
            if arfcn_info:
                dl_arfcn_lo, dl_arfcn_hi = arfcn_info.get("dl_arfcn_range", [None, None])
                ul_arfcn_lo, ul_arfcn_hi = arfcn_info.get("ul_arfcn_range", [None, None])
                in_dl_arfcn = dl_arfcn_lo is not None and dl_arfcn_lo <= computed_arfcn <= dl_arfcn_hi
                in_ul_arfcn = ul_arfcn_lo is not None and ul_arfcn_lo <= computed_arfcn <= ul_arfcn_hi
                if not in_dl_arfcn and not in_ul_arfcn:
                    w = f"Frequency {freq_mhz} MHz (ARFCN {computed_arfcn}) is out of range for {b}: DL ARFCN=[{dl_arfcn_lo}, {dl_arfcn_hi}], UL ARFCN=[{ul_arfcn_lo}, {ul_arfcn_hi}]"
                else:
                    w = f"Frequency {freq_mhz} MHz is out of frequency range for {b}: DL={dl[0]}–{dl[1]} MHz, UL={ul[0]}–{ul[1]} MHz"
            else:
                w = f"Frequency {freq_mhz} MHz is out of range for {b}: DL={dl[0]}–{dl[1]} MHz, UL={ul[0]}–{ul[1]} MHz"
            return {"warning": w}
    return result


def lte_earfcn_to_freq(earfcn: int, band: int = None) -> dict:
    if band is not None:
        if band not in LTE_BAND_INFO:
            return {"error": f"LTE Band {band} not supported"}
        info = LTE_BAND_INFO[band]
        lo, hi = info["NDL_range"]
        ulo, uhi = info["NUL_range"]
        in_dl = lo is not None and lo <= earfcn <= hi
        in_ul = ulo is not None and ulo <= earfcn <= uhi
        if not in_dl and not in_ul:
            ndl = f"{lo}–{hi}" if lo is not None else "N/A"
            nul = f"{ulo}–{uhi}" if ulo is not None else "N/A"
            return {"warning": f"EARFCN {earfcn} out of range for B{band} (DL: {ndl}, UL: {nul})"}
        candidates = {band: info}
    else:
        candidates = LTE_BAND_INFO
    for b, info in candidates.items():
        lo, hi = info["NDL_range"]
        if lo is not None and lo <= earfcn <= hi:
            dl_freq = round(info["FDL_low"] + 0.1 * (earfcn - info["NDL_offset"]), 4)
            result = {"band": f"B{b}", "duplex_mode": info["duplex_mode"], "dl_earfcn": earfcn, "dl_freq_mhz": dl_freq}
            if info["duplex_mode"] != "SDL" and info["FUL_low"] is not None:
                ul_earfcn = info["NUL_offset"] + (earfcn - info["NDL_offset"])
                ul_freq = round(info["FUL_low"] + 0.1 * (earfcn - info["NDL_offset"]), 4)
                # Validate UL EARFCN range
                ulo, uhi = info["NUL_range"]
                if ulo is not None and (ul_earfcn < ulo or ul_earfcn > uhi):
                    result["warning"] = f"DL EARFCN {earfcn} maps to UL EARFCN {ul_earfcn}, which is out of UL range [{ulo}, {uhi}]"
                result["ul_earfcn"] = ul_earfcn
                result["ul_freq_mhz"] = ul_freq
            return result
        ulo, uhi = info["NUL_range"]
        if ulo is not None and ulo <= earfcn <= uhi:
            ul_freq = round(info["FUL_low"] + 0.1 * (earfcn - info["NUL_offset"]), 4)
            dl_earfcn = info["NDL_offset"] + (earfcn - info["NUL_offset"])
            dl_freq = round(info["FDL_low"] + 0.1 * (earfcn - info["NUL_offset"]), 4)
            # Validate DL EARFCN range
            lo, hi = info["NDL_range"]
            warning = None
            if lo is not None and (dl_earfcn < lo or dl_earfcn > hi):
                warning = f"UL EARFCN {earfcn} maps to DL EARFCN {dl_earfcn}, which is out of DL range [{lo}, {hi}]"
            result = {
                "band": f"B{b}", "duplex_mode": info["duplex_mode"],
                "dl_earfcn": dl_earfcn, "dl_freq_mhz": dl_freq,
                "ul_earfcn": earfcn, "ul_freq_mhz": ul_freq,
                "note": "Input interpreted as UL EARFCN; DL derived",
            }
            if warning:
                result["warning"] = warning
            return result
    return {"error": f"EARFCN {earfcn} not found in any LTE band"}


def lte_freq_to_earfcn(freq_mhz: float, band: int = None) -> dict:
    if band is not None and band not in LTE_BAND_INFO:
        return {"error": f"LTE Band {band} not supported"}
    if band is not None:
        info = LTE_BAND_INFO[band]
        dl_lo = info["FDL_low"]
        dl_hi = round(dl_lo + 0.1 * (info["NDL_range"][1] - info["NDL_offset"]), 4)
        ul_lo = info["FUL_low"]
        ul_hi = round(ul_lo + 0.1 * (info["NUL_range"][1] - info["NUL_offset"]), 4) if ul_lo is not None else None
        in_dl = dl_lo <= freq_mhz <= dl_hi
        in_ul = ul_lo is not None and ul_lo <= freq_mhz <= ul_hi
        if not in_dl and not in_ul:
            dl_r = f"{dl_lo}–{dl_hi}"
            ul_r = f"{ul_lo}–{ul_hi}" if ul_lo is not None else "N/A"
            return {"warning": f"Frequency {freq_mhz} MHz out of range for B{band} (DL: {dl_r}, UL: {ul_r})"}
    candidates = {band: LTE_BAND_INFO[band]} if band else LTE_BAND_INFO
    for b, info in candidates.items():
        dl_lo = info["FDL_low"]
        dl_hi = round(dl_lo + 0.1 * (info["NDL_range"][1] - info["NDL_offset"]), 4)
        if dl_lo <= freq_mhz <= dl_hi:
            earfcn = info["NDL_offset"] + round((freq_mhz - dl_lo) / 0.1)
            dl_freq_actual = round(info["FDL_low"] + 0.1 * (earfcn - info["NDL_offset"]), 4)
            result = {"band": f"B{b}", "duplex_mode": info["duplex_mode"],
                      "dl_earfcn": earfcn, "dl_freq_mhz": dl_freq_actual}
            if info["duplex_mode"] != "SDL" and info["FUL_low"] is not None:
                ul_earfcn = info["NUL_offset"] + (earfcn - info["NDL_offset"])
                ul_freq = round(info["FUL_low"] + 0.1 * (earfcn - info["NDL_offset"]), 4)
                # Validate UL EARFCN range
                ulo, uhi = info["NUL_range"]
                if ulo is not None and (ul_earfcn < ulo or ul_earfcn > uhi):
                    result["warning"] = f"DL EARFCN {earfcn} maps to UL EARFCN {ul_earfcn}, which is out of UL range [{ulo}, {uhi}]"
                result["ul_earfcn"] = ul_earfcn
                result["ul_freq_mhz"] = ul_freq
            if abs(dl_freq_actual - freq_mhz) > 0.001:
                result["freq_actual_mhz"] = dl_freq_actual
            return result
        if info["FUL_low"] is not None:
            ul_lo = info["FUL_low"]
            ul_hi = round(ul_lo + 0.1 * (info["NUL_range"][1] - info["NUL_offset"]), 4)
            if ul_lo <= freq_mhz <= ul_hi:
                ul_earfcn = info["NUL_offset"] + round((freq_mhz - ul_lo) / 0.1)
                dl_earfcn = info["NDL_offset"] + (ul_earfcn - info["NUL_offset"])
                dl_freq = round(info["FDL_low"] + 0.1 * (ul_earfcn - info["NUL_offset"]), 4)
                ul_freq_actual = round(info["FUL_low"] + 0.1 * (ul_earfcn - info["NUL_offset"]), 4)
                # Validate DL EARFCN range
                lo, hi = info["NDL_range"]
                warning = None
                if lo is not None and (dl_earfcn < lo or dl_earfcn > hi):
                    warning = f"UL EARFCN {ul_earfcn} maps to DL EARFCN {dl_earfcn}, which is out of DL range [{lo}, {hi}]"
                result = {
                    "band": f"B{b}", "duplex_mode": info["duplex_mode"],
                    "dl_earfcn": dl_earfcn, "dl_freq_mhz": dl_freq,
                    "ul_earfcn": ul_earfcn, "ul_freq_mhz": ul_freq_actual,
                    "note": "Input interpreted as UL frequency; DL derived",
                }
                if warning:
                    result["warning"] = warning
                return result
    return {"error": f"Frequency {freq_mhz} MHz not found in any LTE band"}


def lte_get_band_info(band: int) -> dict:
    info = LTE_BAND_INFO.get(band)
    if not info:
        return {"error": f"LTE Band {band} not supported"}
    dl_lo = info["FDL_low"]
    dl_hi = round(dl_lo + 0.1 * (info["NDL_range"][1] - info["NDL_offset"]), 4)
    ul_lo = info["FUL_low"]
    ul_hi = round(ul_lo + 0.1 * (info["NUL_range"][1] - info["NUL_offset"]), 4) if ul_lo is not None else None
    duplex_spacing = round(dl_lo - ul_lo, 3) if ul_lo is not None else None
    freq_info = LTE_BAND_FREQ_INFO.get(f"B{band}", {})
    return {
        "band": f"B{band}",
        "duplex_mode": info["duplex_mode"],
        "dl_freq_range": [dl_lo, dl_hi],
        "ul_freq_range": [ul_lo, ul_hi],
        "duplex_spacing_mhz": duplex_spacing,
        "dl_earfcn_range": info["NDL_range"],
        "ul_earfcn_range": info["NUL_range"],
        "supported_bw": LTE_BAND_BW_TABLE.get(band, []),
        "dl_freq_range_chart": freq_info.get("dl_freq_range"),
        "ul_freq_range_chart": freq_info.get("ul_freq_range"),
    }


def lte_list_bands() -> list:
    return [f"B{b}" for b in sorted(LTE_BAND_INFO.keys())]


def lte_convert(earfcn: int = None, freq_mhz: float = None, band: int = None) -> dict:
    if earfcn is None and freq_mhz is None:
        return {"error": "Provide either earfcn or freq_mhz"}
    if earfcn is not None:
        return lte_earfcn_to_freq(earfcn, band)
    return lte_freq_to_earfcn(freq_mhz, band)
