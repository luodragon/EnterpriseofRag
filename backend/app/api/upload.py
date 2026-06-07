from fastapi import APIRouter
from fastapi import UploadFile
from app.rag.parser import parse_file
from app.rag.splitter import split_text
from app.rag.vector_store import (
    add_documents
)

import shutil

router = APIRouter()

@router.post("/upload")
async def upload_file(
    file: UploadFile
):

    save_path = (
        f"uploads/{file.filename}"
    )

    with open(
        save_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )
    text = parse_file(save_path)

    chunks = split_text(text)

    add_documents(chunks)

    return {

        "msg":"上传成功",
        "chunk_count": len(chunks)
    }

