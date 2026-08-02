===================================
MeihuaYishu - Plum Blossom Divination
===================================

.. important::
   **Language Notice**
   All code comments in this library are written in **Chinese (Simplified)**.
   We apologize for any inconvenience this may cause to non-Chinese readers.
   We welcome contributions for multilingual support in future releases.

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

📖 Introduction
================

**MeihuaYishu** is a lightweight Python library that encapsulates the divination logic of *Plum Blossom Numerology* (梅花易数) into simple, easy-to-use APIs.

Whether you want to integrate divination into AI applications, develop mini-programs, or simply explore this ancient Chinese art with Python, this library lets you get started in seconds.

✨ Features
===========

- **Multiple divination methods**: Time-based, number-based, random, and sound-based casting.
- **Authentic hexagram names**: Built‑in full 64‑hexagram naming (e.g., "天泽履" instead of "乾兑").
- **Complete hexagram structure**: Returns the original, mutual, and changing hexagrams, moving line, and five‑phase (Wu Xing) info.
- **Solar/Lunar conversion**: Automatic conversion for time-based casting – just input the Gregorian date.
- **Zero‑dependency core**: The core algorithm has no third‑party dependencies (lunar conversion is optional).
- **Type safety**: Provides dataclass models for better IDE support and type checking.
- **Unified entry point**: The `Diviner` class offers a clean, chainable interface.

📦 Installation
================

.. code-block:: bash

    pip install meihuayishu

To enable lunar calendar conversion (required for time‑based casting):

.. code-block:: bash

    pip install meihuayishu[calendar]

For development installation from source:

.. code-block:: bash

    git clone https://gitcode.com/2301_76282700/MeihuaYishu.git
    cd MeihuaYishu
    pip install -e ".[calendar,dev]"

🚀 Quick Start
===============

The simplest example – cast using the current time:

.. code-block:: python

    from meihuayishu import Diviner

    result = Diviner.now()

    print(f"Original Hexagram：{result['benGuaName']} {result['benGuaSymbol']}")
    print(f"Mutual Hexagram：{result['huGuaName']} {result['huGuaSymbol']}")
    print(f"Changing Hexagram：{result['bianGuaName']} {result['bianGuaSymbol']}")
    print(f"Moving Line：{result['movingYao']}")

Sample output:

.. code-block:: text

    Original Hexagram：山风蛊 ☶☴
    Mutual Hexagram：雷泽归妹 ☳☱
    Changing Hexagram：巽为风 ☴☴
    Moving Line：5

📖 Usage Guide
===============

Time‑based casting
-------------------

The most common method – automatically converts Gregorian date to lunar:

.. code-block:: python

    from meihuayishu import castByTime

    # Cast for 2026-07-20 10:00
    result = castByTime(2026, 7, 20, 10)

    print(result["benGuaName"])   # Original hexagram name
    print(result["movingYao"])    # Moving line position

Omit the hour to use the current time:

.. code-block:: python

    result = castByTime(2026, 7, 20)  # uses current hour

Number‑based casting
--------------------

Provide a list of numbers; the library automatically groups them:

.. code-block:: python

    from meihuayishu import castByNumbers

    result = castByNumbers([3, 6, 9])

    # Or using the Diviner class
    from meihuayishu import Diviner
    result = Diviner.byNumbers(3, 6, 9)

    print(result["benGuaName"])  # 火水未济

Random casting
--------------

No input needed – generates a completely random hexagram:

.. code-block:: python

    from meihuayishu import castRandom

    result = castRandom()
    print(result["benGuaName"])

Sound‑based casting
-------------------

Cast based on the number of sounds heard and the hour:

.. code-block:: python

    from meihuayishu import castBySound

    # Heard 3 sounds during the Si hour (9–11 AM)
    result = castBySound(3, 10)
    print(result["benGuaName"])

📊 Response Structure
======================

The divination result is a dictionary with the following fields:

.. code-block:: python

    {
        # ---------- Original Hexagram ----------
        "benGuaName": "山风蛊",              # Name
        "benGuaSymbol": "☶☴",               # Symbol (inline)
        "benGuaDisplay": "☶\n☴",            # Symbol (two‑line display)
        "upperGua": {"name": "艮", ...},     # Upper trigram details
        "lowerGua": {"name": "巽", ...},     # Lower trigram details
        "upperWuXing": "土",                 # Upper trigram's Wu Xing
        "lowerWuXing": "木",                 # Lower trigram's Wu Xing
        "movingYao": 5,                      # Moving line (1–6)

        # ---------- Mutual Hexagram ----------
        "huGuaName": "雷泽归妹",
        "huGuaSymbol": "☳☱",
        "huGuaDisplay": "☳\n☱",
        "huUpperGua": {"name": "震", ...},
        "huLowerGua": {"name": "兑", ...},

        # ---------- Changing Hexagram ----------
        "bianGuaName": "巽为风",
        "bianGuaSymbol": "☴☴",
        "bianGuaDisplay": "☴\n☴",
        "bianUpperGua": {"name": "巽", ...},
        "bianLowerGua": {"name": "巽", ...},
    }

📋 Field Reference
------------------

.. list-table:: Response Dictionary Fields
    :header-rows: 1
    :widths: 15 10 20 25

    * - Field Name
      - Type
      - Description
      - Example
    * - **Original Hexagram**
      - 
      - 
      - 
    * - ``benGuaName``
      - str
      - Full 64‑hexagram name
      - ``"Feng Shui Huan"``
    * - ``benGuaSymbol``
      - str
      - Trigram symbols (inline)
      - ``"☴☵"``
    * - ``benGuaDisplay``
      - str
      - Trigram symbols (two‑line)
      - ``"☴\\n☵"``
    * - ``upperGua``
      - dict
      - Upper trigram details (name/symbol/wuXing/nature)
      - ``{"name":"Xun","symbol":"☴",...}``
    * - ``lowerGua``
      - dict
      - Lower trigram details
      - ``{"name":"Kan","symbol":"☵",...}``
    * - ``upperWuXing``
      - str
      - Upper trigram's Wu Xing
      - ``"Wood"``
    * - ``lowerWuXing``
      - str
      - Lower trigram's Wu Xing
      - ``"Water"``
    * - ``benYaoLines``
      - List[int]
      - 6‑line structure (1=yang, 0=yin, bottom to top)
      - ``[0, 1, 0, 0, 1, 1]``
    * - ``movingYao``
      - int
      - Moving line position (1=bottom ~ 6=top)
      - ``5``
    * - **Mutual Hexagram**
      - 
      - 
      - 
    * - ``huGuaName``
      - str
      - Mutual hexagram name
      - ``"Shan Lei Yi"``
    * - ``huGuaSymbol``
      - str
      - Mutual hexagram symbol (inline)
      - ``"☶☳"``
    * - ``huGuaDisplay``
      - str
      - Mutual hexagram symbol (two‑line)
      - ``"☶\\n☳"``
    * - ``huUpperGua``
      - dict
      - Mutual upper trigram details
      - ``{"name":"Gen","symbol":"☶",...}``
    * - ``huLowerGua``
      - dict
      - Mutual lower trigram details
      - ``{"name":"Zhen","symbol":"☳",...}``
    * - ``huUpperWuXing``
      - str
      - Mutual upper trigram's Wu Xing
      - ``"Earth"``
    * - ``huLowerWuXing``
      - str
      - Mutual lower trigram's Wu Xing
      - ``"Wood"``
    * - **Changing Hexagram**
      - 
      - 
      - 
    * - ``bianGuaName``
      - str
      - Changing hexagram name
      - ``"Shan Shui Meng"``
    * - ``bianGuaSymbol``
      - str
      - Changing hexagram symbol (inline)
      - ``"☶☵"``
    * - ``bianGuaDisplay``
      - str
      - Changing hexagram symbol (two‑line)
      - ``"☶\\n☵"``
    * - ``bianUpperGua``
      - dict
      - Changing upper trigram details
      - ``{"name":"Gen","symbol":"☶",...}``
    * - ``bianLowerGua``
      - dict
      - Changing lower trigram details
      - ``{"name":"Kan","symbol":"☵",...}``
    * - ``bianUpperWuXing``
      - str
      - Changing upper trigram's Wu Xing
      - ``"Earth"``
    * - ``bianLowerWuXing``
      - str
      - Changing lower trigram's Wu Xing
      - ``"Water"``
    * - ``bianYaoLines``
      - List[int]
      - Changing hexagram 6‑line structure
      - ``[0, 1, 0, 0, 0, 1]``
    * - **Metadata**
      - 
      - 
      - 
    * - ``method``
      - str
      - Casting method (time/numbers/random/sound)
      - ``"numbers"``
    * - ``inputNumbers``
      - List[int]
      - User input numbers (number casting only)
      - ``[5, 6]``
    * - ``solarDate``
      - str
      - Gregorian date (time casting only)
      - ``"2026-07-20"``
    * - ``lunarYear``
      - int
      - Lunar year (time casting only)
      - ``2026``
    * - ``lunarMonth``
      - int
      - Lunar month (time casting only)
      - ``6``
    * - ``lunarDay``
      - int
      - Lunar day (time casting only)
      - ``7``
    * - ``dizhiName``
      - str
      - Earthly Branch name (time/sound casting only)
      - ``"Si"``
    * - ``dizhiNumber``
      - int
      - Earthly Branch number (time/sound casting only)
      - ``6``
    * - ``isLeapMonth``
      - bool
      - Whether it's a leap month (time casting only)
      - ``False``
    * - ``soundCount``
      - int
      - Number of sounds (sound casting only)
      - ``3``
    * - ``hour``
      - int
      - Hour (sound casting only)
      - ``10``

🔄 Using Data Models (Type‑Safe)
=================================

If you prefer a structured object with IDE autocompletion, use the `models` module:

.. code-block:: python

    from meihuayishu import castByTime, DivinationResult

    result_dict = castByTime(2026, 7, 20, 10)
    result = DivinationResult.from_core_dict(result_dict)

    # Enjoy autocompletion
    print(result.ben_gua.name)               # Original hexagram name
    print(result.ben_gua.upper.wu_xing)      # Upper trigram's Wu Xing
    print(result.moving_yao)                 # Moving line

    # Pretty string representation
    print(result)

Output:

.. code-block:: text

    ========================================
    本卦：山风蛊 ☶☴
    互卦：雷泽归妹 ☳☱
    变卦：巽为风 ☴☴
    动爻：第 5 爻
    方式：time
    日期：2026-07-20 巳时
    ========================================

🛠️ Lunar Calendar Utilities
=============================

The library also provides standalone lunar conversion tools:

.. code-block:: python

    from meihuayishu import solarToLunar, getDiZhiName

    # Gregorian → Lunar
    lunar = solarToLunar(2026, 7, 20)
    print(lunar)  # (2026, 6, 6)  -> 6th day of 6th lunar month

    # Get Earthly Branch name for an hour
    print(getDiZhiName(10))  # 巳

📋 Command‑Line Interface (Optional)
=====================================

If the `skeleton.py` module is configured as a console script, you can use it from the terminal:

.. code-block:: bash

    meihuayishu --help

(This feature is provided as an example; you may adapt it for your own CLI needs.)

📄 License
===========

This project is licensed under the MIT License. See the `LICENSE`_ file for details.

.. _LICENSE: https://gitcode.com/2301_76282700/MeihuaYishu/blob/main/LICENSE.txt

🤝 Contributing
================

Issues and Pull Requests are welcome!

- Project Homepage: https://gitcode.com/2301_76282700/MeihuaYishu
- Bug Reports: https://gitcode.com/2301_76282700/MeihuaYishu/issues

📚 Related Links
=================

- `GitCode Repository <https://gitcode.com/2301_76282700/MeihuaYishu>`_
- `PyPI Page <https://pypi.org/project/meihuayishu/>`_

---

.. note::

    This project was initially scaffolded with PyScaffold 4.6.
    See https://pyscaffold.org/ for details.