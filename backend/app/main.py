"""
FastAPI 入口: 霍夫斯泰德文化维度 × 建筑杂糅性分析 API
"""
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers.analysis import router as analysis_router

app = FastAPI(
    title="Hofstede Hybridity Analysis API",
    description="霍夫斯泰德文化维度与建筑杂糅性指数关联分析 & 决策树预测",
    version="1.0.0",
)

# CORS — 允许前端跨域访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(analysis_router)


@app.get("/")
async def root():
    return {
        "service": "Hofstede Hybridity Analysis",
        "version": "1.0.0",
        "docs": "/docs",
    }


if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
