from pydantic import BaseModel, Field
from typing import List, Optional


class CountryData(BaseModel):
    """单个国家的文化维度与杂糅指数。"""
    country: str
    pdi: float = Field(..., ge=0, le=120, description="权力距离")
    idv: float = Field(..., ge=0, le=120, description="个人主义")
    mas: float = Field(..., ge=0, le=120, description="男性气质")
    uai: float = Field(..., ge=0, le=120, description="不确定性规避")
    lto: float = Field(..., ge=0, le=120, description="长期导向")
    ivr: float = Field(..., ge=0, le=120, description="放纵倾向")
    hybridity: float = Field(..., ge=0, le=100, description="建筑杂糅性指数")


class CountryDataResponse(CountryData):
    """带预测信息的国家数据响应。"""
    predicted_hybridity: Optional[float] = None


class PredictRequest(BaseModel):
    """预测杂糅性指数的请求。"""
    country: Optional[str] = None
    pdi: float = Field(..., ge=0, le=120)
    idv: float = Field(..., ge=0, le=120)
    mas: float = Field(..., ge=0, le=120)
    uai: float = Field(..., ge=0, le=120)
    lto: float = Field(..., ge=0, le=120)
    ivr: float = Field(..., ge=0, le=120)


class PredictResponse(BaseModel):
    """预测结果响应。"""
    predicted_hybridity: float
    feature_importance: List[dict]
    path: Optional[List[str]] = None


class ModelInfo(BaseModel):
    """训练后的模型信息。"""
    trained: bool
    n_samples: int
    n_features: int
    feature_names: List[str]
    max_depth: int
    r2_score: Optional[float] = None
    mse: Optional[float] = None


class ArchitectureCase(BaseModel):
    """中国建筑杂糅案例。"""
    name: str
    description: str
    hybridity_score: float
    influences: List[str]
