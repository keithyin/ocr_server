from fastapi import APIRouter, UploadFile, File, Form, BackgroundTasks, HTTPException
from app.core.ocr_engine import OCRAPI
from app.utils.image_handler import process_image_input
import os

router = APIRouter()
ocr_engine = OCRAPI(use_gpu=True)  # 全局单例

@router.post("/ocr")
async def ocr_endpoint(
    background_tasks: BackgroundTasks,
    image_url: str = Form(None),
    image_file: UploadFile = File(None),
    image_base64: str = Form(None)
):
    # 输入验证（至少提供一种）
    if not any([image_url, image_file, image_base64]):
        raise HTTPException(status_code=400, detail="Missing image input")
    
    # 处理图像
    temp_path = await process_image_input(image_url, image_file, image_base64)
    
    try:
        # 执行OCR
        result = ocr_engine.recognize(temp_path)
        return {"status": "success", "data": result}
    finally:
        # 清理临时文件（异步删除避免阻塞）
        background_tasks.add_task(os.unlink, temp_path)