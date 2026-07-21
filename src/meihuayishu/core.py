'''
梅花易数的核心算法
支持时间起卦、数字起卦、随机起卦等方式
'''

from typing import List, Optional, Dict, Any
from datetime import datetime
import random

from .constants import BAGUA_MAP, GUA_LINES, GUA_64_MAP, BAGUA_TO_WUXING
from .calendar import getLunarData, getDiZhiNumber

# 辅助函数
def _normalize_gua_number(num: int) -> int:
    '''
    余数规范为卦数(1-8)
    余数0取8
    '''
    return 8 if num == 0 else num

def _normalize_yao_number(num: int) -> int:
    '''
    余数规范为爻数(1-6)
    余数0取6
    '''
    return 6 if num == 0 else num

def _get_gua_by_num(num: int) -> Dict[str, Any]:
    '''
    根据卦数获取卦象
    '''
    return BAGUA_MAP[num]

def _lines_to_num(lines: list) -> int:
    '''将三爻列表[下,中,上]转换为对应的卦数（1-8）'''
    for num, l in GUA_LINES.items():
        if l == lines:
            return num
    return 1 # fallback

def _get_gua_lines(num: int) -> list:
    '''根据卦数获取三爻结构'''
    return GUA_LINES.get(num, [0,0,0])

def _get_gua_name(upper_num: int, lower_num: int) -> str:
    '''
    根据上下卦获取卦名

    Args:
        upper_num: 上卦数字（1-8）
        lower_num: 下卦数字（1-8）

    Returns:
        卦名，如"天泽履"
    '''
    key = (upper_num, lower_num)
    return GUA_64_MAP.get(key, f"未知卦（上{upper_num}下{lower_num}）")

def get_wu_xing_by_num(gua_num: int) -> str:
    """根据卦数（1-8）获取五行"""
    return BAGUA_TO_WUXING.get(gua_num, "未知")

# 卦象生成器
def _build_full_gua(upperNum: int, lowerNum: int, movingYao: int) -> dict:
    '''
    根据上下卦数字和动爻，构建完整卦象

    Args:
        upperNum: 上卦数字（1-8）
        lowerNum: 下卦数字（1-8）
        movingYao: 动爻位置（1-6）
    
    Returns:
        包含本卦、互卦、变卦的完整结果
    '''
    if not (1 <= movingYao <= 6):
        raise ValueError("动爻必须在1-6之间")
    
    # 获取上下卦详情
    upperGua = BAGUA_MAP[upperNum]
    lowerGua = BAGUA_MAP[lowerNum]

    # 组装本卦六爻
    lower_lines = _get_gua_lines(lowerNum)
    upper_lines = _get_gua_lines(upperNum)
    ben_yao_lines = lower_lines + upper_lines

    # --- 互卦 ---
    hu_lower_lines = [ben_yao_lines[1], ben_yao_lines[2], ben_yao_lines[3]]
    hu_upper_lines = [ben_yao_lines[2], ben_yao_lines[3], ben_yao_lines[4]]
    hu_lower_num = _lines_to_num(hu_lower_lines)
    hu_upper_num = _lines_to_num(hu_upper_lines)
    hu_upper_gua = BAGUA_MAP[hu_upper_num]
    hu_lower_gua = BAGUA_MAP[hu_lower_num]

    # --- 变卦 ---
    bian_yao_lines = ben_yao_lines.copy()
    idx = movingYao - 1
    bian_yao_lines[idx] = 1 - bian_yao_lines[idx]  # 取反

    bian_lower_lines = bian_yao_lines[0:3]
    bian_upper_lines = bian_yao_lines[3:6]
    bian_lower_num = _lines_to_num(bian_lower_lines)
    bian_upper_num = _lines_to_num(bian_upper_lines)
    bian_upper_gua = BAGUA_MAP[bian_upper_num]
    bian_lower_gua = BAGUA_MAP[bian_lower_num]

    # --- 获取五行 ---
    upperWuXing = get_wu_xing_by_num(upperNum)
    lowerWuXing = get_wu_xing_by_num(lowerNum)
    huUpperWuXing = get_wu_xing_by_num(hu_upper_num)
    huLowerWuXing = get_wu_xing_by_num(hu_lower_num)
    bianUpperWuXing = get_wu_xing_by_num(bian_upper_num)
    bianLowerWuXing = get_wu_xing_by_num(bian_lower_num)

    # --- 返回完整结果 ---
    return {
        # ========== 本卦 ==========
        "benGuaName": _get_gua_name(upperNum, lowerNum),
        "benGuaSymbol": f"{upperGua['symbol']}{lowerGua['symbol']}",
        "benGuaDisplay": f"{upperGua['symbol']}\n{lowerGua['symbol']}",
        "upperGua": upperGua,
        "lowerGua": lowerGua,
        "upperWuXing": upperWuXing,
        "lowerWuXing": lowerWuXing,
        "benYaoLines": ben_yao_lines,
        "movingYao": movingYao,

        # ========== 互卦 ==========
        "huGuaName": _get_gua_name(hu_upper_num, hu_lower_num),
        "huGuaSymbol": f"{hu_upper_gua['symbol']}{hu_lower_gua['symbol']}",
        "huGuaDisplay": f"{hu_upper_gua['symbol']}\n{hu_lower_gua['symbol']}",
        "huUpperGua": hu_upper_gua,
        "huLowerGua": hu_lower_gua,
        "huUpperWuXing": huUpperWuXing,
        "huLowerWuXing": huLowerWuXing,

        # ========== 变卦 ==========
        "bianGuaName": _get_gua_name(bian_upper_num, bian_lower_num),
        "bianGuaSymbol": f"{bian_upper_gua['symbol']}{bian_lower_gua['symbol']}",
        "bianGuaDisplay": f"{bian_upper_gua['symbol']}\n{bian_lower_gua['symbol']}",
        "bianUpperGua": bian_upper_gua,
        "bianLowerGua": bian_lower_gua,
        "bianUpperWuXing": bianUpperWuXing,
        "bianLowerWuXing": bianLowerWuXing,
        "bianYaoLines": bian_yao_lines,
    }





# 起卦
def castByTime(year: int, month: int, day: int, hour: Optional[int] = None) -> Dict[str, Any]:
    '''
    时间起卦法（梅花易数最常用的方法）
    
    根据公历时间自动转换为农历，然后起卦
    
    Args:
        year: 公历年份
        month: 公历月份（1-12）
        day: 公历日期（1-31）
        hour: 小时（0-23），不传则使用当前时间
    
    Returns:
        卦象结果字典，包含上下卦、动爻、本卦等信息
        
    Example:
        >>> result = castByTime(2026, 7, 20, 10)
        >>> print(result["benGua"])  # 本卦名称
    '''
    # 获取农历数据
    lunar = getLunarData(year, month, day, hour)

    lunarYear = lunar["lunarYear"]
    lunarMonth = lunar["lunarMonth"]
    lunarDay = lunar["lunarDay"]
    dizhiNum = lunar["dizhiNumber"]

    # 上卦
    upperNum = _normalize_gua_number((lunarYear + lunarMonth + lunarDay) % 8)

    # 下卦
    total = lunarYear + lunarMonth + lunarDay + dizhiNum
    lowerNum = _normalize_gua_number(total % 8)

    # 动爻
    movingYao = _normalize_yao_number(total % 6)


     # 生成本卦、互卦、变卦
    result = _build_full_gua(upperNum, lowerNum, movingYao)

    # 补充元数据
    result.update({
        "method": "time",
        "lunarYear": lunarYear,
        "lunarMonth": lunarMonth,
        "lunarDay": lunarDay,
        "dizhiNumber": dizhiNum,
        "dizhiName": lunar["dizhiName"],
        "isLeapMonth": lunar["isLeapMonth"],
        "solarDate": f"{year}-{month:02d}-{day:02d}",
    })

    return result

def castByNumbers(numbers: List[int]) -> Dict[str, Any]:
    '''
    数字起卦法
    
    用户提供一组数字，自动分组计算上下卦和动爻
    
    Args:
        numbers: 数字列表，至少包含2个数字
        
    Returns:
        卦象结果字典
        
    Example:
        >>> result = castByNumbers([3, 6, 9])
        
    Raises:
        ValueError: 如果数字列表长度小于2
    '''
    if len(numbers) < 2:
        raise ValueError("至少需要两个数字才能起卦")
    
    mid = len(numbers) // 2
    upperSum = sum(numbers[:mid])
    lowerSum = sum(numbers[mid:])
    totalSum = sum(numbers)

    upperNum = _normalize_gua_number(upperSum % 8)
    lowerNum = _normalize_gua_number(lowerSum % 8)
    movingYao = _normalize_yao_number(totalSum % 6)

    result = _build_full_gua(upperNum, lowerNum, movingYao)
    result.update({
        "method": "numbers",
        "inputNumbers": numbers,
    })

    return result

if __name__ == "__main__":
    # ========== 1. 测试时间起卦 ==========
    result = castByTime(2026, 7, 20, 10)

    # 打印结果
    print(f"本卦：{result['benGuaName']} {result['benGuaSymbol']}")
    print(f"互卦：{result['huGuaName']} {result['huGuaSymbol']}")
    print(f"变卦：{result['bianGuaName']} {result['bianGuaSymbol']}")
    print(f"动爻：第{result['movingYao']}爻")
    print(f"上卦五行：{result['upperWuXing']}，下卦五行：{result['lowerWuXing']}")
    print(f"起卦时间：{result['solarDate']} {result['dizhiName']}时")

     # ========== 2. 测试数字起卦（标准列表调用） ==========
    print("\n【2. 数字起卦测试（列表传参）】")
    numbers = [3, 6, 9]
    result = castByNumbers(numbers)
    print(f"  输入数字：{numbers}")
    print(f"  本卦：{result['benGuaName']} {result['benGuaSymbol']}")
    print(f"  互卦：{result['huGuaName']} {result['huGuaSymbol']}")
    print(f"  变卦：{result['bianGuaName']} {result['bianGuaSymbol']}")
    print(f"  动爻：第{result['movingYao']}爻")
    print(f"  上卦五行：{result['upperWuXing']}，下卦五行：{result['lowerWuXing']}")

    # ========== 3. 测试数字起卦（多个不同数字） ==========
    print("\n【3. 数字起卦测试（多数字）】")
    numbers = [5, 2, 8, 1, 4]
    result = castByNumbers(numbers)
    print(f"  输入数字：{numbers}")
    print(f"  本卦：{result['benGuaName']} {result['benGuaSymbol']}")
    print(f"  互卦：{result['huGuaName']} {result['huGuaSymbol']}")
    print(f"  变卦：{result['bianGuaName']} {result['bianGuaSymbol']}")
    print(f"  动爻：第{result['movingYao']}爻")

    # ========== 4. 测试数字起卦（大数字） ==========
    print("\n【4. 数字起卦测试（大数字）】")
    numbers = [123, 456, 789]
    result = castByNumbers(numbers)
    print(f"  输入数字：{numbers}")
    print(f"  本卦：{result['benGuaName']} {result['benGuaSymbol']}")
    print(f"  动爻：第{result['movingYao']}爻")

    # ========== 5. 测试边界：最少2个数字 ==========
    print("\n【5. 数字起卦测试（最少2个数字）】")
    numbers = [7, 3]
    result = castByNumbers(numbers)
    print(f"  输入数字：{numbers}")
    print(f"  本卦：{result['benGuaName']} {result['benGuaSymbol']}")

    # ========== 6. 测试错误处理（1个数字） ==========
    print("\n【6. 数字起卦测试（错误：只有1个数字）】")
    try:
        castByNumbers([5])
    except ValueError as e:
        print(f"  ✅ 正确捕获异常：{e}")

    print("\n" + "=" * 50)
    print("测试完成！")