import base64
import tempfile
from io import BytesIO
from PIL import Image
import httpx
from fastapi import UploadFile


async def process_image_input(
    image_url: str = None,
    image_file: UploadFile = None,
    image_base64: str = None
) -> str:
    """统一处理三种输入源，返回本地文件路径"""
    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
        if image_url:
            async with httpx.AsyncClient() as client:
                resp = await client.get(image_url)
                tmp.write(resp.content)
        elif image_file:
            tmp.write(await image_file.read())
        elif image_base64:
            img_data = base64.b64decode(
                image_base64.split(",")[1])  # 处理 data URL
            Image.open(BytesIO(img_data)).save(tmp.name, "JPEG")
        return tmp.name
