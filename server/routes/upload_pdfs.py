from typing import List
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from modules.pdf_handlers import save_uploaded_files
from modules.load_vector_store import process_and_store_pdfs
from logger import logger

router = APIRouter()


@router.post("/upload_pdfs")
async def upload_pdfs(files: List[UploadFile] = File(...)):
    try:
        logger.info(f"Received HTTP upload request for {len(files)} file(s).")
        saved_paths = save_uploaded_files(files)
        vector_count = process_and_store_pdfs(saved_paths)
        return JSONResponse(
            status_code=200,
            content={
                "message": "Files processed and vector embeddings stored successfully.",
                "files_count": len(files),
                "vectors_upserted": vector_count
            }
        )
    except Exception as e:
        logger.exception("Error occurred in /upload_pdfs endpoint.")
        raise HTTPException(status_code=500, detail=str(e))
