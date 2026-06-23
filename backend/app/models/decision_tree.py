"""
scikit-learn 决策树模型：用霍夫斯泰德文化维度预测建筑杂糅性指数。
"""
import os
import joblib
import numpy as np
from typing import List, Optional
from sklearn.tree import DecisionTreeRegressor, export_text
from sklearn.model_selection import cross_val_score
from sklearn.metrics import r2_score, mean_squared_error

from ..data.seed import RAW_DATA, COUNTRY_FIELDS

# 特征列（不含 country 和 hybridity）
FEATURE_NAMES = ["pdi", "idv", "mas", "uai", "lto", "ivr"]
TARGET_NAME = "hybridity"

MODEL_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "models")
MODEL_PATH = os.path.join(MODEL_DIR, "decision_tree.joblib")


class HybridityPredictor:
    """建筑杂糅性指数预测器。"""

    def __init__(self, max_depth: int = 4, random_state: int = 42):
        self.max_depth = max_depth
        self.random_state = random_state
        self.model: Optional[DecisionTreeRegressor] = None
        self._X: Optional[np.ndarray] = None
        self._y: Optional[np.ndarray] = None
        self._country_labels: List[str] = []

    def prepare_data(self) -> tuple:
        """从 seed 数据中提取特征矩阵和标签。"""
        records = RAW_DATA
        X = np.array([[r[f] for f in FEATURE_NAMES] for r in records], dtype=float)
        y = np.array([r[TARGET_NAME] for r in records], dtype=float)
        self._country_labels = [r["country"] for r in records]
        self._X = X
        self._y = y
        return X, y

    def train(self, force_retrain: bool = False):
        """训练决策树模型。如果已有缓存且不强制重训，则加载缓存。"""
        if not force_retrain and os.path.exists(MODEL_PATH):
            self.model = joblib.load(MODEL_PATH)
            return self

        os.makedirs(MODEL_DIR, exist_ok=True)
        X, y = self.prepare_data()

        self.model = DecisionTreeRegressor(
            max_depth=self.max_depth,
            min_samples_leaf=1,
            random_state=self.random_state,
        )
        self.model.fit(X, y)
        joblib.dump(self.model, MODEL_PATH)
        return self

    def predict(self, features: List[float]) -> float:
        """对一组特征做预测。"""
        if self.model is None:
            self.train()
        X = np.array([features], dtype=float)
        return float(self.model.predict(X)[0])

    def predict_proba_depth(self, features: List[float]) -> dict:
        """预测并返回决策路径信息。"""
        if self.model is None:
            self.train()
        X = np.array([features], dtype=float)
        pred = float(self.model.predict(X)[0])

        # 获取决策路径（叶子节点索引）
        leaf_id = self.model.apply(X)[0]
        tree = self.model.tree_

        # 构建路径描述
        path_str = self._get_decision_path(features)

        return {
            "predicted_hybridity": pred,
            "leaf_id": int(leaf_id),
            "path": path_str,
        }

    def _get_decision_path(self, features: List[float]) -> List[str]:
        """生成人类可读的决策路径。"""
        if self.model is None:
            self.train()

        tree = self.model.tree_
        node = 0
        path = []

        feature_labels = {
            "pdi": "权力距离 (PDI)",
            "idv": "个人主义 (IDV)",
            "mas": "男性气质 (MAS)",
            "uai": "不确定性规避 (UAI)",
            "lto": "长期导向 (LTO)",
            "ivr": "放纵倾向 (IVR)",
        }

        while tree.feature[node] != -2:  # -2 表示叶子节点
            feat_idx = tree.feature[node]
            threshold = tree.threshold[node]
            feat_name = FEATURE_NAMES[feat_idx]
            feat_label = feature_labels.get(feat_name, feat_name)
            feat_val = features[feat_idx]

            if feat_val <= threshold:
                direction = "≤"
                node = tree.children_left[node]
            else:
                direction = ">"
                node = tree.children_right[node]

            path.append(f"{feat_label} {direction} {threshold:.1f}")

        # 叶子节点的预测值
        pred_val = tree.value[node][0][0]
        path.append(f"→ 预测杂糅性指数: {pred_val:.1f}")
        return path

    def get_model_info(self) -> dict:
        """获取模型元信息。"""
        if self.model is None:
            self.train()
        X, y = self.prepare_data()
        y_pred = self.model.predict(X)

        return {
            "trained": True,
            "n_samples": len(y),
            "n_features": len(FEATURE_NAMES),
            "feature_names": FEATURE_NAMES,
            "max_depth": self.model.get_depth(),
            "n_leaves": self.model.get_n_leaves(),
            "r2_score": float(r2_score(y, y_pred)),
            "mse": float(mean_squared_error(y, y_pred)),
            "feature_importance": [
                {"feature": FEATURE_NAMES[i], "importance": round(v, 4)}
                for i, v in enumerate(self.model.feature_importances_)
            ],
            "tree_text": export_text(self.model, feature_names=FEATURE_NAMES),
        }

    def get_r2_score(self) -> float:
        info = self.get_model_info()
        return info["r2_score"]
