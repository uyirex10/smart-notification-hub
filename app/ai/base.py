from abc import ABC, abstractmethod


class BaseAIProvider(ABC):

    @abstractmethod
    def classify_event(
        self,
        event_payload: dict
    ) -> dict:
        """
        Classify event importance.
        """