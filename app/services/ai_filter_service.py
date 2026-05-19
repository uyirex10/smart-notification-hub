from app.ai.ollama_provider import OllamaProvider

from app.core.logger import logger

from app.db.models.event import Event


class AIFilterService:

    def __init__(
        self,
        ai_provider: OllamaProvider
    ):
        self.ai_provider = ai_provider

    def classify(
        self,
        event: Event
    ) -> dict:

        logger.info(
            f"Running AI classification for event "
            f"{event.id}"
        )

        return self.ai_provider.classify_event(
            event.payload
        )