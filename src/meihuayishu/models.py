"""
梅花易数数据模型
使用 dataclass 定义结构化数据，提供类型安全和更好的开发体验
"""

from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any


# ============================================
# 1. 基础数据类：单卦信息
# ============================================

@dataclass
class Gua:
    """
    单卦数据模型
    
    Attributes:
        num: 卦数（1-8）
        name: 卦名（如 "乾"）
        symbol: 卦符（如 "☰"）
        wu_xing: 五行（如 "金"）
        nature: 卦性（如 "健"），可选
    """
    num: int
    name: str
    symbol: str
    wu_xing: str
    nature: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Gua":
        """
        从 core.py 返回的字典创建 Gua 对象
        
        Args:
            data: 包含 num, name, symbol, wuXing, nature 的字典
            
        Example:
            >>> gua = Gua.from_dict({"num": 1, "name": "乾", "symbol": "☰", "wuXing": "金"})
        """
        return cls(
            num=data.get("num", 0),
            name=data.get("name", "未知"),
            symbol=data.get("symbol", ""),
            wu_xing=data.get("wuXing", "未知"),
            nature=data.get("nature", None)
        )
    
    def __str__(self) -> str:
        """友好显示"""
        return f"{self.symbol} {self.name}（{self.wu_xing}）"


# ============================================
# 2. 组合数据类：上下卦组合（本卦/互卦/变卦）
# ============================================

@dataclass
class GuaPair:
    """
    上下卦组合数据模型（用于本卦、互卦、变卦）
    
    Attributes:
        upper: 上卦 (Gua 对象)
        lower: 下卦 (Gua 对象)
        name: 组合卦名（如 "天泽履"）
        symbol: 组合卦符（如 "☰☱"）
        display: 分行显示（如 "☰\n☱"）
    """
    upper: Gua
    lower: Gua
    name: str
    symbol: str
    display: str
    
    @classmethod
    def from_core_dict(
        cls, 
        upper_dict: Dict[str, Any], 
        lower_dict: Dict[str, Any],
        name: str,
        symbol: str,
        display: str
    ) -> "GuaPair":
        """
        从 core.py 的上下卦字典创建 GuaPair 对象
        """
        return cls(
            upper=Gua.from_dict(upper_dict),
            lower=Gua.from_dict(lower_dict),
            name=name,
            symbol=symbol,
            display=display
        )
    
    def __str__(self) -> str:
        return f"{self.name} {self.symbol}"


# ============================================
# 3. 完整结果数据类：占卜总结果
# ============================================

@dataclass
class DivinationResult:
    """
    完整占卜结果数据模型
    
    Attributes:
        ben_gua: 本卦 (GuaPair)
        hu_gua: 互卦 (GuaPair)
        bian_gua: 变卦 (GuaPair)
        moving_yao: 动爻位置（1-6）
        method: 起卦方法（"time" / "numbers" / "random" / "sound"）
        
        # 元数据（可选，由不同起卦方法决定）
        solar_date: 公历日期（时间起卦）
        lunar_year: 农历年（时间起卦）
        lunar_month: 农历月（时间起卦）
        lunar_day: 农历日（时间起卦）
        dizhi_name: 地支名称（时间/声音起卦）
        input_numbers: 输入数字（数字起卦）
        sound_count: 声音次数（声音起卦）
    """
    ben_gua: GuaPair
    hu_gua: GuaPair
    bian_gua: GuaPair
    moving_yao: int
    method: str
    
    # 元数据（可选）
    solar_date: Optional[str] = None
    lunar_year: Optional[int] = None
    lunar_month: Optional[int] = None
    lunar_day: Optional[int] = None
    dizhi_name: Optional[str] = None
    dizhi_number: Optional[int] = None
    is_leap_month: Optional[bool] = None
    input_numbers: Optional[List[int]] = field(default_factory=list)
    sound_count: Optional[int] = None
    hour: Optional[int] = None
    
    @classmethod
    def from_core_dict(cls, data: Dict[str, Any]) -> "DivinationResult":
        """
        从 core.py 返回的字典创建 DivinationResult 对象
        
        Args:
            data: core.py 中起卦函数返回的字典
            
        Example:
            >>> result_dict = castByTime(2026, 7, 20, 10)
            >>> result = DivinationResult.from_core_dict(result_dict)
            >>> print(result.ben_gua.name)  # 输出本卦名称
        """
        # 创建本卦
        ben_gua = GuaPair.from_core_dict(
            upper_dict=data.get("upperGua", {}),
            lower_dict=data.get("lowerGua", {}),
            name=data.get("benGuaName", "未知"),
            symbol=data.get("benGuaSymbol", ""),
            display=data.get("benGuaDisplay", "")
        )
        
        # 创建互卦
        hu_gua = GuaPair.from_core_dict(
            upper_dict=data.get("huUpperGua", {}),
            lower_dict=data.get("huLowerGua", {}),
            name=data.get("huGuaName", "未知"),
            symbol=data.get("huGuaSymbol", ""),
            display=data.get("huGuaDisplay", "")
        )
        
        # 创建变卦
        bian_gua = GuaPair.from_core_dict(
            upper_dict=data.get("bianUpperGua", {}),
            lower_dict=data.get("bianLowerGua", {}),
            name=data.get("bianGuaName", "未知"),
            symbol=data.get("bianGuaSymbol", ""),
            display=data.get("bianGuaDisplay", "")
        )
        
        return cls(
            ben_gua=ben_gua,
            hu_gua=hu_gua,
            bian_gua=bian_gua,
            moving_yao=data.get("movingYao", 1),
            method=data.get("method", "unknown"),
            solar_date=data.get("solarDate", None),
            lunar_year=data.get("lunarYear", None),
            lunar_month=data.get("lunarMonth", None),
            lunar_day=data.get("lunarDay", None),
            dizhi_name=data.get("dizhiName", None),
            dizhi_number=data.get("dizhiNumber", None),
            is_leap_month=data.get("isLeapMonth", None),
            input_numbers=data.get("inputNumbers", []),
            sound_count=data.get("soundCount", None),
            hour=data.get("hour", None)
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """
        将模型转换回字典（兼容旧版本）
        
        Returns:
            core.py 原始格式的字典
        """
        return {
            "benGuaName": self.ben_gua.name,
            "benGuaSymbol": self.ben_gua.symbol,
            "benGuaDisplay": self.ben_gua.display,
            "upperGua": self.ben_gua.upper.__dict__,
            "lowerGua": self.ben_gua.lower.__dict__,
            "huGuaName": self.hu_gua.name,
            "huGuaSymbol": self.hu_gua.symbol,
            "huGuaDisplay": self.hu_gua.display,
            "huUpperGua": self.hu_gua.upper.__dict__,
            "huLowerGua": self.hu_gua.lower.__dict__,
            "bianGuaName": self.bian_gua.name,
            "bianGuaSymbol": self.bian_gua.symbol,
            "bianGuaDisplay": self.bian_gua.display,
            "bianUpperGua": self.bian_gua.upper.__dict__,
            "bianLowerGua": self.bian_gua.lower.__dict__,
            "movingYao": self.moving_yao,
            "method": self.method,
            "solarDate": self.solar_date,
            "lunarYear": self.lunar_year,
            "lunarMonth": self.lunar_month,
            "lunarDay": self.lunar_day,
            "dizhiName": self.dizhi_name,
            "dizhiNumber": self.dizhi_number,
            "isLeapMonth": self.is_leap_month,
            "inputNumbers": self.input_numbers,
            "soundCount": self.sound_count,
            "hour": self.hour,
        }
    
    def __str__(self) -> str:
        """友好显示"""
        lines = [
            "=" * 40,
            f"本卦：{self.ben_gua}",
            f"互卦：{self.hu_gua}",
            f"变卦：{self.bian_gua}",
            f"动爻：第 {self.moving_yao} 爻",
            f"方式：{self.method}",
        ]
        if self.solar_date:
            lines.append(f"日期：{self.solar_date} {self.dizhi_name or ''}时")
        if self.input_numbers:
            lines.append(f"数字：{self.input_numbers}")
        lines.append("=" * 40)
        return "\n".join(lines)