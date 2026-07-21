"""
MeihuaYishu - 梅花易数占卜库

一个轻量级的 Python 库，让梅花易数占卜变得像一行代码一样简单。

支持：
    - 时间起卦 (castByTime)
    - 数字起卦 (castByNumbers)
    - 随机起卦 (castRandom)
    - 声音起卦 (castBySound)
    - 统一入口 (Diviner 类)

Example:
    >>> from meihuayishu import castByTime, Diviner
    >>> 
    >>> # 时间起卦
    >>> result = castByTime(2026, 7, 20, 10)
    >>> print(result["benGuaName"])
    山风蛊
    >>> 
    >>> # 使用 Diviner（更简洁）
    >>> result = Diviner.now()
    >>> print(result["benGuaName"])
"""

from importlib.metadata import version, PackageNotFoundError

# ============================================
# 版本号
# ============================================

try:
    __version__ = version("meihuayishu")
except PackageNotFoundError:
    __version__ = "0.1.0"


# ============================================
# 公开 API 导入
# ============================================

# 核心起卦函数
from .core import (
    castByTime,
    castByNumbers,
    castRandom,
    castBySound,
    Diviner,
)

# 农历工具函数
from .calendar import (
    solarToLunar,
    solarToLunarWithLeap,
    getDiZhiNumber,
    getDiZhiName,
    getLunarData,
)

# 数据模型（可选，提供类型安全）
from .models import (
    Gua,
    GuaPair,
    DivinationResult,
)


# ============================================
# 公开接口列表
# ============================================

__all__ = [
    # 版本
    "__version__",
    
    # 核心起卦函数
    "castByTime",
    "castByNumbers",
    "castRandom",
    "castBySound",
    "Diviner",
    
    # 农历工具
    "solarToLunar",
    "solarToLunarWithLeap",
    "getDiZhiNumber",
    "getDiZhiName",
    "getLunarData",
    
    # 数据模型
    "Gua",
    "GuaPair",
    "DivinationResult",
]


# ============================================
# 包信息（可选）
# ============================================

__author__ = "2301_76282700"
__license__ = "MIT"
__docformat__ = "google"