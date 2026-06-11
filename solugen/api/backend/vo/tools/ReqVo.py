from pydantic import BaseModel
from typing import Optional, List


class ArfcnReq(BaseModel):
    bandwidths: Optional[List[float]] = None
    bands: Optional[List[str]] = None
    adjacent_flags: Optional[List[Optional[bool]]] = None
    cells: Optional[List[dict]] = None
    per_cell_raster: Optional[List[Optional[int]]] = None
    per_cell_scs: Optional[List[Optional[int]]] = None


class ArfcnConvertReq(BaseModel):
    arfcn: Optional[int] = None
    freq_mhz: Optional[float] = None
    band: Optional[str] = None
    scs_khz: Optional[int] = None


class LteConvertReq(BaseModel):
    earfcn: Optional[int] = None
    freq_mhz: Optional[float] = None
    band: Optional[str] = None


class PimCellReq(BaseModel):
    cells: List[dict]
    orders: Optional[List[int]] = None
    scs_khz: Optional[int] = None
    max_attempts: Optional[int] = 100000


class PimCheckReq(BaseModel):
    cells: List[dict]          # each: {dl_freq_mhz|dl_arfcn, bw, name?, ul_freq_mhz?}
    orders: Optional[List[int]] = None


class PimInterferenceReq(BaseModel):
    cells: List[dict]
    scs_khz: Optional[int] = None
    pim_mode: Optional[str] = "order3_5"  # "order3_5" | "order3_only"
    max_attempts: Optional[int] = 100000
