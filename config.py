"""项目路径与业务常量配置。"""

from pathlib import Path

# 目录路径（基于当前文件定位项目根目录，不依赖 Jupyter 启动目录）
PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
INTERIM_DIR = DATA_DIR / "interim"
PROCESSED_DIR = DATA_DIR / "processed"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"
TABLES_DIR = OUTPUTS_DIR / "tables"

# 学历编码语义顺序（答卷表 2-2：博士 -> 不限学历）
EDUCATION_LABELS: dict[str, str] = {
    "Gh": "博士",
    "Go": "硕士",
    "GP": "本科",
    "GI": "大专",
    "Gy": "高中",
    "Gx": "中专",
    "GZ": "初中",
    "Gz": "不限学历",
}
EDUCATION_ORDER = list(EDUCATION_LABELS)
HIGH_EDUCATION = ["Gh", "Go", "GP", "GI"]  # 高等教育及以上
MID_EDUCATION = ["Gy", "Gx"]  # 中等教育
LOW_EDUCATION = ["GZ", "Gz"]  # 中等教育以下

# 经验编码语义顺序（答卷表 2-3：10 年及以上 -> 无需经验）
EXPERIENCE_LABELS: dict[str, str] = {
    "ESu": "10年及以上",
    "Eby": "8-9年",
    "EzN": "5-7年",
    "EaZ": "5年及以上",
    "EdD": "3-4年",
    "Eqh": "2年",
    "Eas": "1年",
    "EKk": "无需经验",
}
EXPERIENCE_ORDER = list(EXPERIENCE_LABELS)
HIGH_EXPERIENCE = ["ESu", "Eby", "EzN", "EaZ"]  # 5 年及以上
LOW_EXPERIENCE = ["EdD", "Eqh", "Eas", "EKk"]  # 5 年以下

# 薪资折算与清洗阈值（人社部年平均工作时间折算标准 & 最低年薪标准）
FIXED_ANNUAL_MONTHS = 12
FLEX_ANNUAL_FACTORS: dict[str, int] = {
    "D": 250,  # 日薪 -> 年薪（250 个工作日/年）
    "H": 2000,  # 时薪 -> 年薪（2000 小时/年）
    "W": 50,  # 周薪 -> 年薪（50 周/年）
}
FLEX_MIN_ANNUAL_SALARY = 12_500  # 全国最低工资标准折算年薪下限（元/年）
