from abc import ABC, abstractmethod


class NotificationChannel(ABC):
    """
    Base interface for all notification channels.
    """

    @abstractmethod
    def send(self, recipient: str, message: str) -> bool:
        """
        Send notification to a recipient.
        """