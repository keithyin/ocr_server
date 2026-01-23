

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from fastapi.responses import HTMLResponse

# 导入路由
from app.api.v1.endpoints import router as ocr_router

# 可选：导入配置（如果使用了 config.py）
# from app.core.config import settings


# 生命周期管理（可选）：用于初始化/清理全局资源
@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时执行（例如：预热 OCR 模型、连接数据库等）
    print("🚀 Starting PaddleOCR service...")
    # 如果需要提前加载模型以避免首次请求延迟，可在这里触发一次 dummy inference
    # 但通常 PaddleOCR 在第一次调用时自动加载，也可接受
    yield
    # 关闭时执行（例如：释放 GPU 内存、关闭连接等）
    print("🛑 Shutting down PaddleOCR service...")


# 创建 FastAPI 应用
app = FastAPI(
    title="PaddleOCR FastAPI Service",
    description="A high-performance OCR service powered by PaddleOCR and FastAPI",
    version="1.0.0",
    lifespan=lifespan,  # 使用生命周期管理
)

# 配置 CORS（根据需要调整）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应限制为具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载 API 路由
app.include_router(ocr_router, prefix="/api/v1")

# 健康检查根路径（可选）


@app.get("/")
async def root():
    with open("/root/projects/ocr_server/app/html/index.html", encoding="utf8") as f:
        content = "".join(f.readlines())
    return HTMLResponse(content)

# 健康检查端点（可选，已在 endpoints 中定义也可）


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
