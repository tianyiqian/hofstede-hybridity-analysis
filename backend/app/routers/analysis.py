"""
API 路由：分析 & 预测接口。
"""
from fastapi import APIRouter, HTTPException
from typing import List

from ..schemas.schemas import (
    CountryDataResponse,
    PredictRequest,
    PredictResponse,
    ModelInfo,
    ArchitectureCase,
)
from ..models.decision_tree import HybridityPredictor, FEATURE_NAMES
from ..data.seed import RAW_DATA, CASES

router = APIRouter(prefix="/api", tags=["分析"])

# 全局单例模型
_predictor = None


def get_predictor() -> HybridityPredictor:
    global _predictor
    if _predictor is None:
        _predictor = HybridityPredictor(max_depth=4)
        _predictor.train()
    return _predictor


@router.get("/countries", response_model=List[CountryDataResponse])
async def list_countries():
    """获取所有国家的文化维度数据及预测杂糅指数。"""
    predictor = get_predictor()
    results = []
    for record in RAW_DATA:
        features = [record[f] for f in FEATURE_NAMES]
        pred = predictor.predict(features)
        results.append(
            CountryDataResponse(
                **record,
                predicted_hybridity=round(pred, 2),
            )
        )
    return results


@router.post("/predict", response_model=PredictResponse)
async def predict_hybridity(req: PredictRequest):
    """用文化维度预测建筑杂糅性指数。"""
    predictor = get_predictor()
    features = [req.pdi, req.idv, req.mas, req.uai, req.lto, req.ivr]
    result = predictor.predict_proba_depth(features)

    # 特征重要性
    info = predictor.get_model_info()
    importance = sorted(
        info["feature_importance"],
        key=lambda x: x["importance"],
        reverse=True,
    )

    return PredictResponse(
        predicted_hybridity=round(result["predicted_hybridity"], 2),
        feature_importance=importance,
        path=result["path"],
    )


@router.get("/model-info", response_model=ModelInfo)
async def get_model_info():
    """获取当前训练好的模型信息。"""
    predictor = get_predictor()
    return ModelInfo(**predictor.get_model_info())


@router.get("/cases", response_model=List[ArchitectureCase])
async def list_cases():
    """获取中国建筑杂糅案例。"""
    return [ArchitectureCase(**c) for c in CASES]


@router.post("/model/retrain")
async def retrain_model():
    """强制重新训练模型（当数据更新时调用）。"""
    predictor = get_predictor()
    predictor.train(force_retrain=True)
    return {"message": "模型重新训练完成", "r2_score": predictor.get_r2_score()}
