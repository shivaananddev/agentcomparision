from datetime import datetime

def parse_date(date_str: str) -> str:
    """
    Expected format: MM/DD/YYYY
    Return ISO: YYYY-MM-DD
    """
    try:
        dt = datetime.strptime(date_str, "%m/%d/%Y")
    except Exception as e:
        raise ValueError(f"Invalid date for parser_b: {date_str}") from e
    return dt.strftime("%Y-%m-%d")
