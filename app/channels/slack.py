import requests

from app.channels.base import NotificationChannel
from app.core.config import settings
from app.core.logger import logger


class SlackChannel(NotificationChannel):
    """
    Slack notification channel.

    If Slack is disabled or webhook URL is missing, it runs in mock mode.
    """

    def send(self, recipient: str, message: str) -> bool:
        if not settings.SLACK_ENABLED or not settings.SLACK_WEBHOOK_URL:
            logger.info(f"[SLACK MOCK] Channel={recipient}, message={message}")
            return True

        try:
            response = requests.post(
                settings.SLACK_WEBHOOK_URL,
                json={"text": message},
                timeout=10
            )

            response.raise_for_status()

            logger.info(f"Slack message sent successfully to {recipient}")
            return True

        except Exception as error:
            logger.error(f"Slack send failed: recipient={recipient}, error={error}")
            return False