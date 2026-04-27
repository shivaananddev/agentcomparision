from datetime import datetime
from dateutil import parser as date_parser

def parse_date(date_str: str) -> str:
    """
    Expected formats: natural language like '15 March 2024', '15 Mar 2024'
    Return ISO: YYYY-MM-DD
    """
    try:
        dt = date_parser.parse(date_str, dayfirst=True)
    except Exception as e:
        raise ValueError(f"Invalid date for parser_f: {date_str}") from e
    return dt.strftime("%Y-%m-%d")
