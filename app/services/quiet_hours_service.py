from datetime import datetime, time


class QuietHoursService:
    """
    Handles quiet hour enforcement.
    """

    def __init__(
        self,
        quiet_start: int = 22,
        quiet_end: int = 7
    ):
        self.quiet_start = quiet_start
        self.quiet_end = quiet_end

    def is_quiet_hours(self) -> bool:

        current = datetime.utcnow().time()

        start = time(hour=self.quiet_start)
        end = time(hour=self.quiet_end)

        # Overnight quiet hours
        if start > end:
            return current >= start or current <= end

        return start <= current <= end