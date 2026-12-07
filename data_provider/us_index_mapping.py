# -*- coding: utf-8 -*-
"""
===================================
美股指数与股票代码工具
===================================

提供：
1. 美股指数代码映射（如 SPX -> ^GSPC）
2. 美股股票代码识别（AAPL、TSLA 等）

美股指数在 Yahoo Finance 中需使用 ^ 前缀，与股票代码不同。
"""

import re
from typing import Optional

# 美股代码正则：1-5 个大写字母，可选 .X 后缀（如 BRK.B）
_US_STOCK_PATTERN = re.compile(r'^[A-Z]{1,5}(\.[A-Z])?$')
_US_HYPHEN_PATTERN = re.compile(r"([A-Z]{1,5})-([A-Z]{1,2})")


# 用户输入 -> (Yahoo Finance 符号, 中文名称)
US_INDEX_MAPPING = {
    # 标普 500
    'SPX': ('^GSPC', 'S&P500 지수'),
    '^GSPC': ('^GSPC', 'S&P500 지수'),
    'GSPC': ('^GSPC', 'S&P500 지수'),
    # 道琼斯工业平均指数
    'DJI': ('^DJI', '다우존스 지수'),
    '^DJI': ('^DJI', '다우존스 지수'),
    'DJIA': ('^DJI', '다우존스 지수'),
    # 나스닥 종합지수
    'IXIC': ('^IXIC', '나스닥 종합지수'),
    '^IXIC': ('^IXIC', '나스닥 종합지수'),
    'NASDAQ': ('^IXIC', '나스닥 종합지수'),
    # 纳斯达克 100
    'NDX': ('^NDX', '나스닥100 지수'),
    '^NDX': ('^NDX', '나스닥100 지수'),
    # VIX 波动率指数
    'VIX': ('^VIX', 'VIX 공포지수'),
    '^VIX': ('^VIX', 'VIX 공포지수'),
    # 罗素 2000
    'RUT': ('^RUT', '러셀2000 지수'),
    '^RUT': ('^RUT', '러셀2000 지수'),
}


def is_us_index_code(code: str) -> bool:
    """
    判断代码是否为美股指数符号。

    Args:
        code: 股票/指数代码，如 'SPX', 'DJI'

    Returns:
        True 表示是已知美股指数符号，否则 False

    Examples:
        >>> is_us_index_code('SPX')
        True
        >>> is_us_index_code('AAPL')
        False
    """
    return (code or '').strip().upper() in US_INDEX_MAPPING


def normalize_us_hyphen_symbol(code: str) -> Optional[str]:
    """Use the dotted class-share alias and preserve longer Yahoo suffixes."""
    symbol = (code or "").strip().upper()
    match = _US_HYPHEN_PATTERN.fullmatch(symbol)
    if match is None:
        return None
    base, suffix = match.groups()
    return f"{base}.{suffix}" if len(suffix) == 1 else symbol


def is_us_stock_code(code: str) -> bool:
    """
    判断代码是否为美股股票符号（排除美股指数）。

    支持 BRK.B 等点号格式和 BAC-PL 等 Yahoo 连字符格式。
    美股指数（SPX、DJI 等）明确排除。

    Args:
        code: 股票代码，如 'AAPL', 'TSLA', 'BRK.B'

    Returns:
        True 表示是美股股票符号，否则 False

    Examples:
        >>> is_us_stock_code('AAPL')
        True
        >>> is_us_stock_code('TSLA')
        True
        >>> is_us_stock_code('BRK.B')
        True
        >>> is_us_stock_code('SPX')
        False
        >>> is_us_stock_code('600519')
        False
    """
    normalized = (code or '').strip().upper()
    # 美股指数不是股票
    if normalized in US_INDEX_MAPPING:
        return False
    return bool(_US_STOCK_PATTERN.fullmatch(normalized) or normalize_us_hyphen_symbol(normalized))


def get_us_stock_yf_symbol(code: str) -> Optional[str]:
    """Convert an internal US stock code to Yahoo's symbol format."""
    if is_us_stock_code(code):
        return code.strip().upper().replace(".", "-")
    return None


def get_us_index_yf_symbol(code: str) -> tuple:
    """
    获取美股指数的 Yahoo Finance 符号与中文名称。

    Args:
        code: 用户输入，如 'SPX', '^GSPC', 'DJI'

    Returns:
        (yf_symbol, chinese_name) 元组，未找到时返回 (None, None)。

    Examples:
        >>> get_us_index_yf_symbol('SPX')
        ('^GSPC', 'S&P500 지수')
        >>> get_us_index_yf_symbol('AAPL')
        (None, None)
    """
    normalized = (code or '').strip().upper()
    return US_INDEX_MAPPING.get(normalized, (None, None))
