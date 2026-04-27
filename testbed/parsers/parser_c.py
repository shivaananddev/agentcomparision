from datetime import datetime

def parse_date(date_str: str) -> str:
    """
    Expected format: DD-MM-YYYY
    Return ISO: YYYY-MM-DD
    """
    try:
        dt = datetime.strptime(date_str, "%d-%m-%Y")
    except Exception as e:
        raise ValueError(f"Invalid date for parser_c: {date_str}") from e
    return dt.strftime("%Y-%m-%d")
