# 建筑杂糅性指数与霍夫斯泰德文化维度决策树分析

用 **scikit-learn 决策树** 分析 Hofstede 文化维度与建筑杂糅性指数的关联性。  
支持实时预测、特征重要性分析、决策路径可视化。

## 项目结构

```
├── backend/                  # Python FastAPI 后端
│   ├── app/
│   │   ├── main.py           # FastAPI 入口
│   │   ├── data/seed.py      # 国家文化维度数据
│   │   ├── models/           # scikit-learn 决策树模型
│   │   ├── schemas/          # Pydantic 数据模型
│   │   └── routers/          # API 路由
│   ├── models/               # 训练后模型缓存
│   ├── requirements.txt
│   └── .env
├── frontend/                 # 前端静态页面
│   ├── index.html
│   ├── styles.css
│   └── script.js
├── notebooks/                # Jupyter 探索分析
├── README.md
├── LICENSE
└── .gitignore
```

## 快速开始

### 1. 安装后端依赖

```bash
cd backend
pip install -r requirements.txt
```

### 2. 启动 API 服务

```bash
cd backend
python -m app.main
# 或
uvicorn app.main:app --reload --port 8000
```

👉 API 文档：`http://localhost:8000/docs`

### 3. 前端

直接用浏览器打开 `frontend/index.html`，或起一个静态服务器：

```bash
cd frontend
python -m http.server 3000
```

## API 接口

| 方法   | 路径                  | 说明                     |
|--------|-----------------------|--------------------------|
| GET    | `/api/countries`      | 所有国家数据 + 预测值    |
| POST   | `/api/predict`        | 输入六维度，预测杂糅指数 |
| GET    | `/api/model-info`     | 模型训练信息 & 特征重要性 |
| GET    | `/api/cases`          | 中国建筑杂糅案例         |
| POST   | `/api/model/retrain`  | 数据更新后重新训练       |

## 样本数据（14 个国家）

中国、美国、日本、法国、巴西、印度、德国、英国、韩国、意大利、墨西哥、俄罗斯、土耳其、澳大利亚

每国包含：PDI / IDV / MAS / UAI / LTO / IVR + 杂糅性指数

## 技术栈

- **后端**: Python 3.11+, FastAPI, scikit-learn, joblib
- **前端**: 原生 HTML/CSS/JS + Chart.js
- **模型**: DecisionTreeRegressor, max_depth=4
- **可视化**: 散点图 (Chart.js)、决策树路径展示

## TODO

- [ ] 扩展数据集到 30+ 国家
- [ ] 添加随机森林 / XGBoost 对比
- [ ] 前端决策树可视化（D3.js）
- [ ] Jupyter 探索性分析 notebook
- [ ] Docker 部署
