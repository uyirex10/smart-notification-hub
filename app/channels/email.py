import smtplib
from email.mime.text import MIMEText

from app.channels.base import NotificationChannel
from app.core.config import settings
from app.core.logger import logger


class EmailChannel(NotificationChannel):
    """
    Email notification channel.

    If credentials are missing, it runs in mock mode.
    """

    def send(self, recipient: str, message: str) -> bool:
        if not settings.EMAIL_ENABLED:
            logger.info(f"[EMAIL MOCK] To={recipient}, message={message}")
            return True

        if not all([
            settings.SMTP_HOST,
            settings.SMTP_USERNAME,
            settings.SMTP_PASSWORD,
            settings.EMAIL_FROM
        ]):
            logger.warning("Email enabled but SMTP settings are incomplete")
            return False

        msg = MIMEText(message)
        msg["Subject"] = "Smart Notification Hub Alert"
        msg["From"] = settings.EMAIL_FROM
        msg["To"] = recipient

        try:
            with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT, timeout=15) as server:
                server.starttls()
                server.login(settings.SMTP_USERNAME, settings.SMTP_PASSWORD)
                server.send_message(msg)

            logger.info(f"Email sent successfully to {recipient}")
            return True

        except Exception as error:
            logger.error(f"Email send failed: recipient={recipient}, error={error}")
            return False