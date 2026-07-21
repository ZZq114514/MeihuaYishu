"""
梅花易数核心算法单元测试

测试覆盖：
    - 时间起卦 (castByTime)
    - 数字起卦 (castByNumbers)
    - 随机起卦 (castRandom)
    - 声音起卦 (castBySound)
    - 辅助函数
    - 错误处理
"""

import pytest
from meihuayishu.core import (
    castByTime,
    castByNumbers,
    castRandom,
    castBySound,
    _normalize_gua_number,
    _normalize_yao_number,
    _get_gua_name,
    get_wu_xing_by_num,
)
from meihuayishu.models import DivinationResult


# ============================================
# 1. 测试辅助函数
# ============================================

def test_normalize_gua_number():
    """测试卦数规范化"""
    assert _normalize_gua_number(0) == 8
    assert _normalize_gua_number(1) == 1
    assert _normalize_gua_number(5) == 5
    assert _normalize_gua_number(8) == 8
    assert _normalize_gua_number(15) == 15  # 正常情况不会出现 >8


def test_normalize_yao_number():
    """测试爻数规范化"""
    assert _normalize_yao_number(0) == 6
    assert _normalize_yao_number(1) == 1
    assert _normalize_yao_number(3) == 3
    assert _normalize_yao_number(6) == 6


def test_get_gua_name():
    """测试卦名查询"""
    # 乾宫
    assert _get_gua_name(1, 1) == "乾为天"
    assert _get_gua_name(1, 2) == "天泽履"
    assert _get_gua_name(1, 8) == "天地否"
    
    # 坤宫
    assert _get_gua_name(8, 1) == "地天泰"
    assert _get_gua_name(8, 8) == "坤为地"
    
    # 未知组合
    assert "未知卦" in _get_gua_name(9, 9)


def test_get_wu_xing_by_num():
    """测试五行查询"""
    assert get_wu_xing_by_num(1) == "金"  # 乾
    assert get_wu_xing_by_num(2) == "金"  # 兑
    assert get_wu_xing_by_num(3) == "火"  # 离
    assert get_wu_xing_by_num(4) == "木"  # 震
    assert get_wu_xing_by_num(5) == "木"  # 巽
    assert get_wu_xing_by_num(6) == "水"  # 坎
    assert get_wu_xing_by_num(7) == "土"  # 艮
    assert get_wu_xing_by_num(8) == "土"  # 坤
    assert get_wu_xing_by_num(9) == "未知"


# ============================================
# 2. 测试时间起卦
# ============================================

def test_cast_by_time(sample_time_data):
    """测试时间起卦的准确性"""
    data = sample_time_data
    result = castByTime(data["year"], data["month"], data["day"], data["hour"])
    
    expected = data["expected"]
    
    # 验证卦名
    assert result["benGuaName"] == expected["benGuaName"]
    assert result["benGuaSymbol"] == expected["benGuaSymbol"]
    assert result["huGuaName"] == expected["huGuaName"]
    assert result["huGuaSymbol"] == expected["huGuaSymbol"]
    assert result["bianGuaName"] == expected["bianGuaName"]
    assert result["bianGuaSymbol"] == expected["bianGuaSymbol"]
    
    # 验证动爻
    assert result["movingYao"] == expected["movingYao"]
    
    # 验证五行
    assert result["upperWuXing"] == expected["upperWuXing"]
    assert result["lowerWuXing"] == expected["lowerWuXing"]
    
    # 验证元数据
    assert result["method"] == "time"
    assert result["solarDate"] == "2026-07-20"
    assert result["dizhiName"] == "巳"


def test_cast_by_time_without_hour():
    """测试时间起卦（不传小时，应自动使用当前时间）"""
    result = castByTime(2026, 7, 20)
    
    # 应该返回结果，且包含 method 字段
    assert result["method"] == "time"
    assert "benGuaName" in result
    assert "movingYao" in result


# ============================================
# 3. 测试数字起卦
# ============================================

def test_cast_by_numbers(sample_numbers_data):
    """测试数字起卦的准确性"""
    data = sample_numbers_data
    result = castByNumbers(data["numbers"])
    
    expected = data["expected"]
    
    assert result["benGuaName"] == expected["benGuaName"]
    assert result["benGuaSymbol"] == expected["benGuaSymbol"]
    assert result["movingYao"] == expected["movingYao"]
    assert result["method"] == "numbers"
    assert result["inputNumbers"] == data["numbers"]


def test_cast_by_numbers_minimum():
    """测试数字起卦：最少2个数字"""
    result = castByNumbers([7, 3])
    assert "benGuaName" in result
    assert result["method"] == "numbers"


def test_cast_by_numbers_error():
    """测试数字起卦：不足2个数字应抛出异常"""
    with pytest.raises(ValueError, match="至少需要两个数字才能起卦"):
        castByNumbers([5])
    
    with pytest.raises(ValueError):
        castByNumbers([])


def test_cast_by_numbers_multiple():
    """测试数字起卦：多个数字"""
    result = castByNumbers([5, 2, 8, 1, 4])
    assert "benGuaName" in result
    assert result["method"] == "numbers"


def test_cast_by_numbers_large():
    """测试数字起卦：大数字"""
    result = castByNumbers([123, 456, 789])
    assert "benGuaName" in result
    assert result["movingYao"] in range(1, 7)


# ============================================
# 4. 测试随机起卦
# ============================================

def test_cast_random():
    """测试随机起卦"""
    result = castRandom()
    
    # 应该返回完整卦象
    assert "benGuaName" in result
    assert "benGuaSymbol" in result
    assert "huGuaName" in result
    assert "bianGuaName" in result
    assert "movingYao" in result
    assert 1 <= result["movingYao"] <= 6
    assert result["method"] == "random"


def test_cast_random_multiple():
    """测试随机起卦多次应返回不同结果（概率上）"""
    results = [castRandom()["benGuaName"] for _ in range(20)]
    # 二十次随机中至少有一次不同（概率上几乎必然）
    assert len(set(results)) > 1


# ============================================
# 5. 测试声音起卦
# ============================================

def test_cast_by_sound(sample_sound_data):
    """测试声音起卦的准确性"""
    data = sample_sound_data
    result = castBySound(data["count"], data["hour"])
    
    expected = data["expected"]
    
    assert result["benGuaName"] == expected["benGuaName"]
    assert result["benGuaSymbol"] == expected["benGuaSymbol"]
    assert result["movingYao"] == expected["movingYao"]
    assert result["method"] == "sound"
    assert result["soundCount"] == data["count"]
    assert result["hour"] == data["hour"]


def test_cast_by_sound_edge():
    """测试声音起卦：边界值"""
    result = castBySound(1, 23)  # 子时
    assert "benGuaName" in result
    assert result["method"] == "sound"


# ============================================
# 6. 测试 Diviner 类
# ============================================

def test_diviner_static_methods():
    """测试 Diviner 静态方法"""
    from meihuayishu.core import Diviner
    
    # 时间起卦
    result = Diviner.byTime(2026, 7, 20, 10)
    assert result["method"] == "time"
    
    # 数字起卦
    result = Diviner.byNumbers(3, 6, 9)
    assert result["method"] == "numbers"
    
    # 随机起卦
    result = Diviner.random()
    assert result["method"] == "random"
    
    # 声音起卦
    result = Diviner.bySound(3, 10)
    assert result["method"] == "sound"
    
    # 当前时间起卦
    result = Diviner.now()
    assert result["method"] == "time"


def test_diviner_instance_methods():
    """测试 Diviner 实例方法（链式调用）"""
    from meihuayishu.core import Diviner
    
    diviner = Diviner()
    
    result = diviner.withTime(2026, 7, 20, 10)
    assert result["method"] == "time"
    
    result = diviner.withNumbers(3, 6, 9)
    assert result["method"] == "numbers"
    
    result = diviner.withRandom()
    assert result["method"] == "random"
    
    result = diviner.withSound(3, 10)
    assert result["method"] == "sound"
    
    result = diviner.withNow()
    assert result["method"] == "time"


# ============================================
# 7. 测试数据模型（Models）
# ============================================

def test_divination_result_from_dict(sample_time_data):
    """测试从字典创建 DivinationResult 对象"""
    data = sample_time_data
    result_dict = castByTime(data["year"], data["month"], data["day"], data["hour"])
    
    result = DivinationResult.from_core_dict(result_dict)
    
    # 验证类型
    assert isinstance(result.ben_gua.name, str)
    assert isinstance(result.hu_gua.name, str)
    assert isinstance(result.bian_gua.name, str)
    assert isinstance(result.moving_yao, int)
    
    # 验证内容
    expected = data["expected"]
    assert result.ben_gua.name == expected["benGuaName"]
    assert result.hu_gua.name == expected["huGuaName"]
    assert result.bian_gua.name == expected["bianGuaName"]
    assert result.moving_yao == expected["movingYao"]
    
    # 验证字符串显示
    assert "本卦" in str(result)
    assert result.solar_date == "2026-07-20"


def test_divination_result_to_dict():
    """测试 DivinationResult 转回字典"""
    result_dict = castByTime(2026, 7, 20, 10)
    result = DivinationResult.from_core_dict(result_dict)
    back_to_dict = result.to_dict()
    
    # 验证关键字段一致
    assert back_to_dict["benGuaName"] == result_dict["benGuaName"]
    assert back_to_dict["movingYao"] == result_dict["movingYao"]
    assert back_to_dict["method"] == result_dict["method"]


# ============================================
# 8. 测试边界情况
# ============================================

def test_edge_cases():
    """测试边界情况"""
    # 闰年
    result = castByTime(2024, 2, 29, 10)
    assert "benGuaName" in result
    
    # 年初
    result = castByTime(2026, 1, 1, 0)
    assert "benGuaName" in result
    
    # 年末
    result = castByTime(2026, 12, 31, 23)
    assert "benGuaName" in result


def test_invalid_date():
    """测试无效日期应抛出异常"""
    with pytest.raises(ValueError):
        castByTime(2026, 2, 30, 10)  # 2月没有30日


def test_invalid_moving_yao():
    """测试动爻超出范围应抛出异常"""
    from meihuayishu.core import _build_full_gua
    
    with pytest.raises(ValueError, match="动爻必须在1-6之间"):
        _build_full_gua(1, 1, 0)
    
    with pytest.raises(ValueError, match="动爻必须在1-6之间"):
        _build_full_gua(1, 1, 7)