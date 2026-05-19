from app.db.models.event import Event


class EscalationService:
    """
    Determines escalation behavior.
    """

    CRITICAL_PRIORITIES = {
        4
    }

    def should_bypass_quiet_hours(
        self,
        event: Event
    ) -> bool:

        return (
            event.priority_score
            in self.CRITICAL_PRIORITIES
        )

    def escalation_channel(
        self,
        event: Event
    ) -> str:

        if event.priority_score >= 4:
            return "slack"

        return "email"