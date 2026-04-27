from datetime import datetime

def parse_date(date_str: str) -> str:
    """
    Expected format: YYYY-MM-DD
    Return ISO: YYYY-MM-DD
    """
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
    except Exception as e:
        raise ValueError(f"Invalid date for parser_a: {date_str}") from e
    return dt.strftime("%Y-%m-%d")
