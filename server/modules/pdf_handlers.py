import os
import shutil
from logger import logger


UPLOAD_DIR = "uploaded_docs"


def save_uploaded_files(uploaded_files):
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    saved_paths = []

    for file in uploaded_files:
        files_path = os.path.join(UPLOAD_DIR, os.path.basename(file.filename))
        with open(files_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        saved_paths.append(files_path)
        logger.info(f"Saved uploaded file to temporary path: {files_path}")

    return saved_paths
