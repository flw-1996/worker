from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
import os

router = APIRouter()

# 使用跨平台路径
if os.name == 'nt':  # Windows
    UPLOAD_DIR = Path("C:/tmp/trg/input/")
    DOWNLOAD_DIRS = [Path("C:/tmp/trg/output/"), Path("C:/tmp/remotion/output/")]
    DCGM_UPLOAD_DIR = Path("C:/tmp/dcgm/input/")
else:  # Linux/Unix
    UPLOAD_DIR = Path("/tmp/trg/input/")
    DOWNLOAD_DIRS = [Path("/tmp/trg/output/"), Path("/tmp/remotion/output/")]
    DCGM_UPLOAD_DIR = Path("/tmp/dcgm/input/")

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
DCGM_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
for _d in DOWNLOAD_DIRS:
    _d.mkdir(parents=True, exist_ok=True)


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        file_path = UPLOAD_DIR / file.filename
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        return {"filename": file.filename, "path": str(file_path)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")


@router.post("/upload_dcgm")
async def upload_dcgm(file1: UploadFile = File(...), file2: UploadFile = File(...)):
    try:
        results = []
        for f in [file1, file2]:
            file_path = DCGM_UPLOAD_DIR / f.filename
            with open(file_path, "wb") as fp:
                fp.write(await f.read())
            results.append({"filename": f.filename, "path": str(file_path)})
        return {"files": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")


@router.get("/download/{filename}")
async def download_file(filename: str):
    for d in DOWNLOAD_DIRS:
        file_path = d / filename
        if file_path.exists():
            return FileResponse(file_path, filename=filename)
    return {"error": "File not found"}
