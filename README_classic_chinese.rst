=========================
梅花易數 · 梅易靈機
=========================

.. role:: red
.. role:: bold

夫梅花易數，邵子之遺風，以數契象，以象明理。今作此庫，欲以寸木片瓦，承古聖之絕學，開今人之智識。

凡例：
    庫中注釋，悉以中文書之，不復他譯。庶幾存其本真，免失其意。

|PyPI version| |Python versions| |License|

.. |PyPI version| image:: https://img.shields.io/pypi/v/meihuayishu.svg
    :alt: PyPI version
    :target: https://pypi.org/project/meihuayishu/

.. |Python versions| image:: https://img.shields.io/pypi/pyversions/meihuayishu.svg
    :alt: Python versions
    :target: https://pypi.org/project/meihuayishu/

.. |License| image:: https://img.shields.io/github/license/2301_76282700/MeihuaYishu.svg
    :alt: License
    :target: https://gitcode.com/2301_76282700/MeihuaYishu

----

📜 序
======

**梅易靈機**者，Python 之占卜器也。以數起卦，以卦觀象，皆在方寸之間。

凡欲於 AI 應用、即時通訊、網頁服務中，加占卜之趣者，得此庫如探囊取物。不勞通曉《易》理，但知函數之名，即可隨手起卦。

🎯 旨要
========

- **起卦多方**：時、數、音、隨機，四法皆備。
- **卦名正統**：六十四卦之名，悉依古本，無有闕漏。
- **三卦俱全**：本卦、互卦、變卦，一卦之中，盡顯變化之機。
- **陰陽五行**：卦之五行、爻之動靜，無不昭然。
- **時曆轉換**：公曆入，農曆出，不煩推求。
- **淨核無依**：核心算法，不假外物，純粹自足。
- **型類分明**：以 dataclass 為骨，IDE 補全，如臂使指。
- **一器統攝**：Diviner 一門，眾法歸宗，行雲流水。

📦 安設
========

.. code-block:: bash

    pip install meihuayishu

若欲用時辰起卦（需陰曆轉換）：

.. code-block:: bash

    pip install meihuayishu[calendar]

從源碼安設（開發之用）：

.. code-block:: bash

    git clone https://gitcode.com/2301_76282700/MeihuaYishu.git
    cd MeihuaYishu
    pip install -e ".[calendar,dev]"

🚀 速用
========

**即時起卦**——不拘時辰，當下即占：

.. code-block:: python

    from meihuayishu import Diviner

    result = Diviner.now()

    print(f"本卦：{result['benGuaName']} {result['benGuaSymbol']}")
    print(f"互卦：{result['huGuaName']} {result['huGuaSymbol']}")
    print(f"變卦：{result['bianGuaName']} {result['bianGuaSymbol']}")
    print(f"動爻：第{result['movingYao']}爻")

所出之象，譬如：

.. code-block:: text

    本卦：山風蠱 ☶☴
    互卦：雷澤歸妹 ☳☱
    變卦：巽為風 ☴☴
    動爻：第5爻

📖 用法
========

時辰起卦
--------

以公曆之年月日時為憑，庫自化為陰曆，起卦如神：

.. code-block:: python

    from meihuayishu import castByTime

    # 以公元 2026 年 7 月 20 日 10 時起卦
    result = castByTime(2026, 7, 20, 10)

    print(result["benGuaName"])   # 本卦之名
    print(result["movingYao"])    # 動爻之位

若不傳時辰，則默取當下之時：

.. code-block:: python

    result = castByTime(2026, 7, 20)  # 取此時之辰

數字起卦
--------

以數報卦，隨意取數，庫自分上下：

.. code-block:: python

    from meihuayishu import castByNumbers

    result = castByNumbers([3, 6, 9])

    # 或用 Diviner
    from meihuayishu import Diviner
    result = Diviner.byNumbers(3, 6, 9)

    print(result["benGuaName"])  # 水火未濟

隨機起卦
--------

不假外緣，隨機得象：

.. code-block:: python

    from meihuayishu import castRandom

    result = castRandom()
    print(result["benGuaName"])

音聲起卦
--------

聞聲而占，以數配辰：

.. code-block:: python

    from meihuayishu import castBySound

    # 聞三聲，時在巳（9–11 時）
    result = castBySound(3, 10)
    print(result["benGuaName"])

📊 卦象之體
============

起卦所得，其結構如下：

.. code-block:: python

    {
        # ---------- 本卦 ----------
        "benGuaName": "山風蠱",               # 卦名
        "benGuaSymbol": "☶☴",                # 卦符（橫排）
        "benGuaDisplay": "☶\n☴",             # 卦符（豎排）
        "upperGua": {"name": "艮", ...},      # 上卦之詳
        "lowerGua": {"name": "巽", ...},      # 下卦之詳
        "upperWuXing": "土",                  # 上卦五行
        "lowerWuXing": "木",                  # 下卦五行
        "movingYao": 5,                       # 動爻之位

        # ---------- 互卦 ----------
        "huGuaName": "雷澤歸妹",
        "huGuaSymbol": "☳☱",
        "huGuaDisplay": "☳\n☱",
        "huUpperGua": {"name": "震", ...},
        "huLowerGua": {"name": "兌", ...},

        # ---------- 變卦 ----------
        "bianGuaName": "巽為風",
        "bianGuaSymbol": "☴☴",
        "bianGuaDisplay": "☴\n☴",
        "bianUpperGua": {"name": "巽", ...},
        "bianLowerGua": {"name": "巽", ...},
    }

📋 字段詳解
------------

.. list-table:: 返還字段一覽
    :header-rows: 1
    :widths: 15 10 20 25

    * - 字段名
      - 類
      - 釋義
      - 示例
    * - **本卦**
      - 
      - 
      - 
    * - ``benGuaName``
      - str
      - 六十四卦之正名
      - ``"風水渙"``
    * - ``benGuaSymbol``
      - str
      - 卦符（橫排）
      - ``"☴☵"``
    * - ``benGuaDisplay``
      - str
      - 卦符（豎排）
      - ``"☴\\n☵"``
    * - ``upperGua``
      - dict
      - 上卦之詳（名/符/五行/性）
      - ``{"name":"巽","symbol":"☴",...}``
    * - ``lowerGua``
      - dict
      - 下卦之詳
      - ``{"name":"坎","symbol":"☵",...}``
    * - ``upperWuXing``
      - str
      - 上卦五行
      - ``"木"``
    * - ``lowerWuXing``
      - str
      - 下卦五行
      - ``"水"``
    * - ``benYaoLines``
      - List[int]
      - 六爻結構（1陽0陰，自下而上）
      - ``[0, 1, 0, 0, 1, 1]``
    * - ``movingYao``
      - int
      - 動爻之位（1初爻 ~ 6上爻）
      - ``5``
    * - **互卦**
      - 
      - 
      - 
    * - ``huGuaName``
      - str
      - 互卦之名
      - ``"山雷頤"``
    * - ``huGuaSymbol``
      - str
      - 互卦卦符（橫排）
      - ``"☶☳"``
    * - ``huGuaDisplay``
      - str
      - 互卦卦符（豎排）
      - ``"☶\\n☳"``
    * - ``huUpperGua``
      - dict
      - 互卦上卦之詳
      - ``{"name":"艮","symbol":"☶",...}``
    * - ``huLowerGua``
      - dict
      - 互卦下卦之詳
      - ``{"name":"震","symbol":"☳",...}``
    * - ``huUpperWuXing``
      - str
      - 互卦上卦五行
      - ``"土"``
    * - ``huLowerWuXing``
      - str
      - 互卦下卦五行
      - ``"木"``
    * - **變卦**
      - 
      - 
      - 
    * - ``bianGuaName``
      - str
      - 變卦之名
      - ``"山水蒙"``
    * - ``bianGuaSymbol``
      - str
      - 變卦卦符（橫排）
      - ``"☶☵"``
    * - ``bianGuaDisplay``
      - str
      - 變卦卦符（豎排）
      - ``"☶\\n☵"``
    * - ``bianUpperGua``
      - dict
      - 變卦上卦之詳
      - ``{"name":"艮","symbol":"☶",...}``
    * - ``bianLowerGua``
      - dict
      - 變卦下卦之詳
      - ``{"name":"坎","symbol":"☵",...}``
    * - ``bianUpperWuXing``
      - str
      - 變卦上卦五行
      - ``"土"``
    * - ``bianLowerWuXing``
      - str
      - 變卦下卦五行
      - ``"水"``
    * - ``bianYaoLines``
      - List[int]
      - 變卦六爻結構
      - ``[0, 1, 0, 0, 0, 1]``
    * - **元數據**
      - 
      - 
      - 
    * - ``method``
      - str
      - 起卦之法（time/numbers/random/sound）
      - ``"numbers"``
    * - ``inputNumbers``
      - List[int]
      - 所報之數（數字起卦時有）
      - ``[5, 6]``
    * - ``solarDate``
      - str
      - 公曆之日（時辰起卦時有）
      - ``"2026-07-20"``
    * - ``lunarYear``
      - int
      - 農曆之年（時辰起卦時有）
      - ``2026``
    * - ``lunarMonth``
      - int
      - 農曆之月（時辰起卦時有）
      - ``6``
    * - ``lunarDay``
      - int
      - 農曆之日（時辰起卦時有）
      - ``7``
    * - ``dizhiName``
      - str
      - 時辰地支之名（時辰/音聲起卦時有）
      - ``"巳"``
    * - ``dizhiNumber``
      - int
      - 時辰地支之序（時辰/音聲起卦時有）
      - ``6``
    * - ``isLeapMonth``
      - bool
      - 是否閏月（時辰起卦時有）
      - ``False``
    * - ``soundCount``
      - int
      - 音聲之數（音聲起卦時有）
      - ``3``
    * - ``hour``
      - int
      - 時辰（音聲起卦時有）
      - ``10``

🔄 型類之體（Type‑Safe）
========================

若欲得 IDE 之助，可藉 `models` 模塊：

.. code-block:: python

    from meihuayishu import castByTime, DivinationResult

    result_dict = castByTime(2026, 7, 20, 10)
    result = DivinationResult.from_core_dict(result_dict)

    print(result.ben_gua.name)               # 本卦之名
    print(result.ben_gua.upper.wu_xing)      # 上卦五行
    print(result.moving_yao)                 # 動爻

    # 美觀之文本輸出
    print(result)

所出：

.. code-block:: text

    ========================================
    本卦：山風蠱 ☶☴
    互卦：雷澤歸妹 ☳☱
    變卦：巽為風 ☴☴
    動爻：第 5 爻
    方式：time
    日期：2026-07-20 巳時
    ========================================

🛠️ 曆法之器
=============

庫中自帶陰陽轉換之具：

.. code-block:: python

    from meihuayishu import solarToLunar, getDiZhiName

    lunar = solarToLunar(2026, 7, 20)
    print(lunar)  # (2026, 6, 6)  → 農曆丙午年六月初六

    print(getDiZhiName(10))  # 巳

📋 命令行（可選）
=================

若設 `skeleton.py` 為入口，則可於終端用之：

.. code-block:: bash

    meihuayishu --help

（此為示例，用者可自增刪之。）

📄 許可
========

此庫以 MIT 許可釋出。詳見 `LICENSE`_。

.. _LICENSE: https://gitcode.com/2301_76282700/MeihuaYishu/blob/main/LICENSE.txt

🤝 來者
========

凡有疑、有志者，皆可賜教。

- 首頁：https://gitcode.com/2301_76282700/MeihuaYishu
- 議題：https://gitcode.com/2301_76282700/MeihuaYishu/issues

📚 參見
========

- `GitCode 倉庫 <https://gitcode.com/2301_76282700/MeihuaYishu>`_
- `PyPI 頁面 <https://pypi.org/project/meihuayishu/>`_

---

.. note::

    此庫以 PyScaffold 4.6 為骨架而生。
    詳見 https://pyscaffold.org/。