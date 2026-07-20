'''
农历/公历转换器
用于时间起卦法
'''

from datetime import datetime
from typing import Optional, Tuple

try:
    from lunardate import LunarDate
except ImportError:
    raise ImportError("请先安装 lunardate 模块: pip install lunardate")

# 公历转农历
def solarToLunar(year: int, month: int, day: int) -> Tuple[int, int, int]:
    """
    公历转农历

    Args:
        year(int): 公里年份(如 2026)
        month(int): 公历月份(1-12)
        day(int): 公历日期(1-31)

    Returns:
        (农历年, 农历月, 农历日) 元组
    
    Example:
        >>> solar_to_lunar(2026, 2, 17)
        (2026, 1, 1)
    """
    try:
        lunar = LunarDate.fromSolarDate(year, month, day)
        return lunar.year, lunar.month, lunar.day
    except ValueError as e:
        raise ValueError(f"无效日期: {year}--{month}--{day}") from e

# 公历转农历
def solarToLunarWithLeap(year: int, month: int, day: int) -> Tuple[int, int, int]:
    '''
    公历转农历（含有闰月信息）
    Args:
        year: 公历年
        month: 公历月
        day: 公里日
    
    Returns:
        (农历年, 农历月, 农历日, 是否为闰月) 元组
    
    Example:
        >>> solarToLunarWithLeap(2026, 7, 20)
        (2026, 6, 6, False)  # 不是闰月
    '''

    try:
        lunar = LunarDate.fromSolarDate(year, month, day)
        return lunar.year, lunar.month, lunar.day, lunar.isLeapMonth
    except ValueError as e:
        raise ValueError(f"无效日期: {year}-{month}-{day}") from e

# 时辰转换
def getDiZhiNumber(hour: int) -> int:
    '''
    根据小时获取地支序数（用于时间起卦法）

    子=1, 丑=2, 寅=3, ..., 亥=12

    Args:
        hour: 小时(0-23)

    Returns:
        地支序数(1-12)

    Example:
        >>> getDizhiNumber(10)  # 巳时
        6
        >>> getDizhiNumber(23)  # 子时
        1
        >>> getDizhiNumber(0)   # 子时
        1
    '''
    return ((hour + 1) // 2) % 12 +1

def getDiZhiName(hour: int) -> str:
    '''
    根据小时获取地支名称

    Args:
        hour: 小时(0-23)

    Returns:
        地支名称(如"子"、"丑")
    
    Example:
        >>> getDizhiName(10)
        '巳'
        >>> getDizhiName(23)
        '子'
    '''
    dizhiNames = {
        1: "子", 2: "丑", 3: "寅", 4: "卯",
        5: "辰", 6: "巳", 7: "午", 8: "未",
        9: "申", 10: "酉", 11: "戌", 12: "亥"
    }
    num = getDiZhiNumber(hour)
    return dizhiNames[num]

def getLunarData(year: int, month: int, day: int, hour: Optional[int] = None) -> dict:
    '''
    获取用于起卦的农历数据

    自动将公历转为农历，并提取年、月、日的数字

    Args:
        year: 公历年份
        month: 公历月份
        day: 公历日期
        hour: 小时(0-23), 如果不传换则使用当前时间
    
    Returns:
        包含农历数据的字典
        {
            "lunarYear": 农历年数字,
            "lunarMonth": 农历月数字,
            "lunarDay": 农历日数字,
            "dizhiNumber": 时辰地支序数,
            "dizhiName": 时辰地支名称,
            "isLeapMonth": 是否为闰月
        }

    Example:
        >>> getLunarData(2026, 7, 20, 10)
        {
            "lunarYear": 2026,
            "lunarMonth": 6,
            "lunarDay": 6,
            "dizhiNumber": 6,
            "dizhiName": "巳",
            "isLeapMonth": False
        }
    '''
    if hour is None:
        hour = datetime.now().hour
    
    lunarYear, lunarMonth, lunarDay, isLeap = solarToLunarWithLeap(year, month, day)
    dizhiNum = getDiZhiNumber(hour)
    dizhiName = getDiZhiName(hour)

    return {
        "lunarYear": lunarYear,
        "lunarMonth": lunarMonth,
        "lunarDay": lunarDay,
        "dizhiNumber": dizhiNum,
        "dizhiName": dizhiName,
        "isLeapMonth": isLeap
    }

# 测试

if __name__ == "__main__":
    # 公历转换农历
    year = 2026
    months = 7
    day = 20
    lunar = solarToLunar(year, months, day)
    print(lunar)

    for h in [0, 3, 7, 10, 13, 18, 23]:
        num = getDiZhiNumber(h)
        name = getDiZhiName(h)
        print(f"{h:02d}:00 → {name}时 (地支序数: {num})")
    
    data = getLunarData(2026, 7, 20, 10)
    for key, value in data.items():
        print(f"{key}:{value}")

