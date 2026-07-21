"""
pytest 配置和共享 fixture

conftest.py 的作用：
    1. 提供共享的测试夹具 (fixtures)
    2. 配置 pytest 行为
    3. 可以在多个测试文件中共享
"""

import pytest
from typing import Dict, Any


# ============================================
# 共享 Fixture：固定的测试数据
# ============================================

@pytest.fixture
def sample_time_data() -> Dict[str, Any]:
    """
    提供一组固定的时间起卦测试数据
    确保测试结果可预期、可重现
    """
    return {
        "year": 2026,
        "month": 7,
        "day": 20,
        "hour": 10,
        "expected": {
            "benGuaName": "山风蛊",
            "benGuaSymbol": "☶☴",
            "huGuaName": "雷泽归妹",
            "huGuaSymbol": "☳☱",
            "bianGuaName": "巽为风",
            "bianGuaSymbol": "☴☴",
            "movingYao": 5,
            "upperWuXing": "土",
            "lowerWuXing": "木",
        }
    }


@pytest.fixture
def sample_numbers_data() -> Dict[str, Any]:
    """
    提供一组固定的数字起卦测试数据
    """
    return {
        "numbers": [3, 6, 9],
        "expected": {
            "benGuaName": "火水未济",
            "benGuaSymbol": "☲☵",
            "movingYao": 6,
        }
    }


@pytest.fixture
def sample_sound_data() -> Dict[str, Any]:
    """
    提供一组固定的声音起卦测试数据
    """
    return {
        "count": 3,
        "hour": 10,
        "expected": {
            "benGuaName": "离为火",
            "benGuaSymbol": "☲☲",
            "movingYao": 2,
        }
    }