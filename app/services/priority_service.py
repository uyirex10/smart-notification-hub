class PriorityService:
    """
    Calculates priority score for events.
    """

    PRIORITY_SCORES = {
        "low": 1,
        "medium": 2,
        "high": 3,
        "critical": 4
    }

    def score(
        self,
        severity: str,
        ai_priority: str | None = None
    ) -> int:

        severity = severity.lower()

        base_score = self.PRIORITY_SCORES.get(
            severity,
            1
        )

        if ai_priority:
            ai_score = self.PRIORITY_SCORES.get(
                ai_priority.lower(),
                1
            )

            return max(base_score, ai_score)

        return base_score