from datetime import datetime, timedelta


def calculate_next_retry(
    retry_count: int
) -> datetime:
    """
    Exponential backoff retry scheduling.

    Retry pattern:
    1 -> 2 min
    2 -> 4 min
    3 -> 8 min
    """

    delay_minutes = 2 ** retry_count

    return (
        datetime.utcnow()
        + timedelta(minutes=delay_minutes)
    )