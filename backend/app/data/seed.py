"""
国家文化维度与建筑杂糅性数据
Hofstede's cultural dimensions + estimated hybridity index.
"""
from typing import List, Dict

# 霍夫斯泰德六维度: PDI=权力距离, IDV=个人主义, MAS=男性气质,
# UAI=不确定性规避, LTO=长期导向, IVR=放纵倾向
COUNTRY_FIELDS = ["country", "pdi", "idv", "mas", "uai", "lto", "ivr", "hybridity"]

RAW_DATA: List[Dict] = [
    {"country": "中国",   "pdi": 80, "idv": 20, "mas": 66, "uai": 30, "lto": 87, "ivr": 24, "hybridity": 78},
    {"country": "美国",   "pdi": 40, "idv": 91, "mas": 62, "uai": 46, "lto": 26, "ivr": 68, "hybridity": 92},
    {"country": "日本",   "pdi": 54, "idv": 46, "mas": 95, "uai": 92, "lto": 88, "ivr": 42, "hybridity": 68},
    {"country": "法国",   "pdi": 68, "idv": 71, "mas": 43, "uai": 86, "lto": 63, "ivr": 48, "hybridity": 85},
    {"country": "巴西",   "pdi": 69, "idv": 38, "mas": 49, "uai": 76, "lto": 44, "ivr": 59, "hybridity": 88},
    {"country": "印度",   "pdi": 77, "idv": 48, "mas": 56, "uai": 40, "lto": 51, "ivr": 26, "hybridity": 82},
    {"country": "德国",   "pdi": 35, "idv": 67, "mas": 66, "uai": 65, "lto": 83, "ivr": 40, "hybridity": 75},
    {"country": "英国",   "pdi": 35, "idv": 89, "mas": 66, "uai": 35, "lto": 51, "ivr": 69, "hybridity": 88},
    {"country": "韩国",   "pdi": 60, "idv": 18, "mas": 39, "uai": 85, "lto": 100,"ivr": 29, "hybridity": 72},
    {"country": "意大利", "pdi": 50, "idv": 76, "mas": 70, "uai": 75, "lto": 61, "ivr": 30, "hybridity": 82},
    {"country": "墨西哥", "pdi": 81, "idv": 30, "mas": 69, "uai": 82, "lto": 24, "ivr": 97, "hybridity": 85},
    {"country": "俄罗斯", "pdi": 93, "idv": 39, "mas": 36, "uai": 95, "lto": 81, "ivr": 20, "hybridity": 70},
    {"country": "土耳其", "pdi": 66, "idv": 37, "mas": 45, "uai": 85, "lto": 46, "ivr": 49, "hybridity": 76},
    {"country": "澳大利亚","pdi": 36, "idv": 90, "mas": 61, "uai": 51, "lto": 21, "ivr": 71, "hybridity": 90},
]

# 中国建筑案例（附文化维度来源）
CASES = [
    {
        "name": "上海石库门",
        "description": "西方联排住宅 + 中国传统里弄布局，殖民时期中西文化碰撞的经典杂糅代表。",
        "hybridity_score": 82,
        "influences": ["西方联排", "江南民居", "里弄巷弄"],
    },
    {
        "name": "上海新天地",
        "description": "保留石库门外观，内部改造为现代商业空间，传统与现代、东方与西方的融合。",
        "hybridity_score": 88,
        "influences": ["Art Deco", "现代商业", "石库门"],
    },
    {
        "name": "广州骑楼",
        "description": "东南亚骑楼风格 + 欧洲拱廊 + 中国传统，南方沿海城市建筑杂糅典型。",
        "hybridity_score": 80,
        "influences": ["东南亚骑楼", "欧洲拱廊", "岭南传统"],
    },
    {
        "name": "哈尔滨圣索菲亚教堂",
        "description": "拜占庭风格东正教堂位于中国东北，展示了外来宗教建筑的本地化杂糅。",
        "hybridity_score": 75,
        "influences": ["拜占庭", "俄罗斯", "东正教"],
    },
    {
        "name": "北京国家大剧院",
        "description": "法国建筑师保罗·安德鲁设计，现代主义巨蛋与天安门广场传统建筑群的强烈对比。",
        "hybridity_score": 86,
        "influences": ["现代主义", "参数化设计", "中国园林"],
    },
]


def get_dimension_labels() -> Dict[str, str]:
    """获取维度中文标签。"""
    return {
        "pdi": "权力距离 (PDI)",
        "idv": "个人主义 (IDV)",
        "mas": "男性气质 (MAS)",
        "uai": "不确定性规避 (UAI)",
        "lto": "长期导向 (LTO)",
        "ivr": "放纵倾向 (IVR)",
    }
