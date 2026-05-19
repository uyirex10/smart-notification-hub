from collections import defaultdict
from datetime import datetime, timedelta


class RateLimiter:
    """
    Simple in-memory rate limiter.

    Limits notification frequency per key.
    """

    def __init__(
        self,
        max_calls: int,
        period_seconds: int
    ):
        self.max_calls = max_calls
        self.period = timedelta(
            seconds=period_seconds
        )

        self.calls = defaultdict(list)

    def allow(
        self,
        key: str
    ) -> bool:

        now = datetime.utcnow()

        # Remove expired timestamps
        self.calls[key] = [
            timestamp
            for timestamp in self.calls[key]
            if now - timestamp < self.period
        ]

        if len(self.calls[key]) >= self.max_calls:
            return False

        self.calls[key].append(now)

        return True