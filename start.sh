#/usr/bin/env bash
# Quickstart: 安装依赖 + 启动后端 + 提示前端
echo "=== 建筑杂糅性分析 — 快速启动 ==="

echo ""
echo "[1/2] 安装后端依赖..."
cd backend
pip install -r requirements.txt

echo ""
echo "[2/2] 启动 API 服务..."
echo "   API 文档 → http://localhost:8000/docs"
echo "   前端 → 用浏览器打开 frontend/index.html"
echo ""
python -m app.main
