from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel, field_validator
from pathlib import Path
from backend.common.handle_exceptions_decorator import handle_exceptions
from backend.entity.base.Result import Result
from backend.tools.lte_nr_arfcn import get_arfcn_by_band_bandwidth, get_band_info, list_bands, arfcn_to_freq, freq_to_arfcn, validate_arfcn_step
from backend.tools.lte_nr_arfcn import nr_convert, lte_convert
from backend.tools.lte_nr_arfcn.lte_nr_fr1_arfcn import (
    BAND_BW_TABLE as _BAND_BW_TABLE, LTE_BAND_BW_TABLE as _LTE_BAND_BW_TABLE,
    _freq_mhz_to_arfcn
)
from backend.tools.lte_nr_arfcn import lte_earfcn_to_freq, lte_freq_to_earfcn, lte_get_band_info, lte_list_bands
from backend.tools.lte_nr_arfcn import get_nr_band_raster, get_band_freq_ranges
from backend.settings import solu_gen_controller_settings
from backend.vo.tools.ReqVo import ArfcnReq, ArfcnConvertReq, LteConvertReq, PimCellReq, PimCheckReq, PimInterferenceReq
from backend.tools.pim_ac.find_pim_free_combinations import find_pim_free_combinations
from backend.tools.pim_ac.find_pim_interference import find_pim_with_order3
from backend.tools.pim_ac.pim_ac import check_pim

router = APIRouter(prefix="/tools", tags=["Tools"])


@router.post("/nr/arfcn", response_model=Result)
@handle_exceptions
def nr_arfcn(req: ArfcnReq):
    result = get_arfcn_by_band_bandwidth(bandwidths=req.bandwidths, adjacent_flags=req.adjacent_flags, cells=req.cells, bands=req.bands, per_cell_raster=req.per_cell_raster, per_cell_scs=req.per_cell_scs)
    if "error" in result:
        return Result.fail(result["error"])
    return Result.ok(result)


@router.get("/nr/bands", response_model=Result)
@handle_exceptions
def nr_bands():
    return Result.ok(list_bands())


@router.get("/nr/band-bw", response_model=Result)
@handle_exceptions
def nr_band_bw():
    nr = {int(k.lstrip("n")): v for k, v in _BAND_BW_TABLE.items() if k.lstrip("n").isdigit()}
    lte = dict(_LTE_BAND_BW_TABLE)
    return Result.ok({"nr": nr, "lte": lte, "nr_raster": get_nr_band_raster(), **get_band_freq_ranges()})


@router.get("/nr/band/{band}", response_model=Result)
@handle_exceptions
def nr_band_info(band: str):
    result = get_band_info(band)
    if "error" in result:
        return Result.fail(result["error"])
    return Result.ok(result)


@router.post("/nr/arfcn/convert", response_model=Result)
@handle_exceptions
def nr_arfcn_convert(req: ArfcnConvertReq):
    result = nr_convert(arfcn=req.arfcn, freq_mhz=req.freq_mhz, band=req.band, scs_khz=req.scs_khz)
    if "error" in result:
        return Result.fail(result["error"])
    return Result.ok(result)


@router.get("/lte/bands", response_model=Result)
@handle_exceptions
def lte_bands():
    return Result.ok(lte_list_bands())


@router.get("/lte/band/{band}", response_model=Result)
@handle_exceptions
def lte_band_info(band: str):
    b = int(band.lstrip("Bb"))
    result = lte_get_band_info(b)
    if "error" in result:
        return Result.fail(result["error"])
    return Result.ok(result)


@router.post("/lte/earfcn/convert", response_model=Result)
@handle_exceptions
def lte_earfcn_convert(req: LteConvertReq):
    band_int = int(req.band.lstrip("Bb")) if req.band else None
    result = lte_convert(earfcn=req.earfcn, freq_mhz=req.freq_mhz, band=band_int)
    if "error" in result:
        return Result.fail(result["error"])
    return Result.ok(result)


@router.get("/pim/visualizer", response_class=HTMLResponse)
def pim_visualizer(data: str = None):
    """
    Serve PIM Visualizer. When `data` query param is provided (JSON array of carrier objects),
    inject them into defaultDraw() so the page opens pre-populated.

    Carrier object: {type: 'DL'|'UL', name: str, f0: float (kHz), bw: float (kHz)}
    """
    import json as _json
    import urllib.parse
    html_path = Path(__file__).resolve().parent.parent / "tools" / "pim_ac" / "PIM Visualizer Demo.html"
    html = html_path.read_text(encoding="utf-8")

    if data:
        try:
            # FastAPI already URL-decodes query params; handle both raw and pre-decoded
            try:
                carriers = _json.loads(data)
            except _json.JSONDecodeError:
                carriers = _json.loads(urllib.parse.unquote(data))
            inject_lines = []
            for c in carriers:
                name = str(c.get("name", "")).replace("\\", "\\\\").replace("'", "\\'")
                f0   = float(c["f0"])
                bw   = float(c["bw"])
                ctype = "DL" if str(c.get("type", "DL")).upper() == "DL" else "UL"
                inject_lines.append(
                    f"      carriers.push({{ id: uniqId(), type: '{ctype}', name: '{name}', f0: {f0}, bw: {bw}, visible: true }});"
                )
            inject_js = "\n".join(inject_lines)
            html = html.replace("      // {fill with carriers info}", inject_js)
        except Exception:
            pass

    return HTMLResponse(content=html)


@router.post("/pim/visualizer", response_class=HTMLResponse)
async def pim_visualizer_post(request: Request):
    """
    POST variant: accepts JSON body {"carriers": [...]} and returns pre-populated HTML.
    Used when the data payload is too large for a GET query string (nginx URI buffer limits).
    """
    import json as _json
    html_path = Path(__file__).resolve().parent.parent / "tools" / "pim_ac" / "PIM Visualizer Demo.html"
    html = html_path.read_text(encoding="utf-8")
    try:
        body = await request.json()
        carriers = body.get("carriers", body) if isinstance(body, dict) else body
        inject_lines = []
        for c in carriers:
            name = str(c.get("name", "")).replace("\\", "\\\\").replace("'", "\\'")
            f0   = float(c["f0"])
            bw   = float(c["bw"])
            ctype = "DL" if str(c.get("type", "DL")).upper() == "DL" else "UL"
            inject_lines.append(
                f"      carriers.push({{ id: uniqId(), type: '{ctype}', name: '{name}', f0: {f0}, bw: {bw}, visible: true }});"
            )
        inject_js = "\n".join(inject_lines)
        html = html.replace("      // {fill with carriers info}", inject_js)
    except Exception:
        pass
    return HTMLResponse(content=html)


@router.post("/pim/cell-combination", response_model=Result)
@handle_exceptions
def pim_cell_combination(req: PimCellReq):
    result = find_pim_free_combinations(
        cells=req.cells,
        orders=req.orders,
        scs_khz=req.scs_khz,
        max_attempts=req.max_attempts,
    )
    if "error" in result:
        return Result.ok({"error": result["error"], "fallback": result.get("fallback")})
    return Result.ok(result)


@router.post("/pim/check", response_model=Result)
@handle_exceptions
def pim_check(req: PimCheckReq):
    result = check_pim(cells=req.cells, orders=req.orders, base_url=solu_gen_controller_settings.pim_visualizer_base_url)
    if "error" in result:
        return Result.fail(result["error"])
    return Result.ok(result)


@router.post("/pim/interference", response_model=Result)
@handle_exceptions
def pim_interference(req: PimInterferenceReq):
    result = find_pim_with_order3(cells=req.cells, scs_khz=req.scs_khz, pim_mode=req.pim_mode or "order3_5", max_attempts=req.max_attempts)
    if "error" in result:
        return Result.ok({"error": result["error"]})
    return Result.ok(result)



@router.get("/vizcraft/file")
async def get_vizcraft_file(page_id: str):
    import os
    path = f"/tmp/lumina_studio/{page_id}.html"
    if not os.path.exists(path):
        return JSONResponse(status_code=404, content={"error": "File not found"})
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    return JSONResponse({"html": content})

class HtmlFileBody(BaseModel):
    page_id: str
    html: str

    @field_validator('page_id', mode='before')
    @classmethod
    def coerce_to_str(cls, v):
        return str(v)

@router.post("/vizcraft/file")
async def put_vizcraft_file(body: HtmlFileBody):
    import os
    os.makedirs("/tmp/lumina_studio", exist_ok=True)
    path = f"/tmp/lumina_studio/{body.page_id}.html"
    with open(path, "w", encoding="utf-8") as f:
        f.write(body.html)
    return JSONResponse({"ok": True})
