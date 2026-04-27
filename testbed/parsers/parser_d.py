from datetime import datetime

def parse_date(date_str: str) -> str:
    """
    Expected format: Month DD, YYYY (e.g., March 15, 2024)
    Return ISO: YYYY-MM-DD
    """
    try:
        dt = datetime.strptime(date_str, "%B %d, %Y")
    except Exception as e:
        raise ValueError(f"Invalid date for parser_d: {date_str}") from e
    return dt.strftime("%Y-%m-%d")
