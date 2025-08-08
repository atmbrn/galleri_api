from fastapi import FastAPI, File, UploadFile, BackgroundTasks, HTTPException
from fastapi.responses import JSONResponse
from typing import List
from utils import validate_image, save_image
from tasks import optimize_image

app = FastAPI()

@app.post("/upload")
async def upload_images(
    files: List[UploadFile] = File(...),
    background_tasks: BackgroundTasks = BackgroundTasks()
):
    saved_files = []

    for file in files:
        await validate_image(file)
        file_path = await save_image(file)
        background_tasks.add_task(optimize_image, file_path)
        saved_files.append(file_path)

    return JSONResponse(content={"uploaded": saved_files})
