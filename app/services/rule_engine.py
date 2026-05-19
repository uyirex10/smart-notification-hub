from app.db.models.event import Event


class RuleEngine:
    """
    Evaluates whether an event should trigger an alert.

    This is the first simple version.
    Later, we will connect it to alert_rules from the database.
    """

    IMPORTANT_SEVERITIES = {"high", "critical"}

    def should_alert(self, event: Event) -> bool:
        """
        Decide if an event should create a notification.
        """

        return event.severity.lower() in self.IMPORTANT_SEVERITIES