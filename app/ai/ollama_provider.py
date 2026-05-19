import ollama

from app.ai.base import BaseAIProvider
from app.core.config import settings
from app.core.logger import logger


class OllamaProvider(BaseAIProvider):

    def classify_event(
        self,
        event_payload: dict
    ) -> dict:

        try:

            prompt = f"""
            Analyze this system event.

            Return ONLY JSON:
            {{
                "important": true/false,
                "priority": "low|medium|high|critical",
                "reason": "short explanation"
            }}

            Event:
            {event_payload}
            """

            response = ollama.chat(
                model=settings.OLLAMA_MODEL,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            content = response["message"]["content"]

            logger.info(
                f"AI classification response: {content}"
            )

            # VERY simplified parsing for now
            content_lower = content.lower()

            important = "true" in content_lower

            if "critical" in content_lower:
                priority = "critical"

            elif "high" in content_lower:
                priority = "high"

            elif "medium" in content_lower:
                priority = "medium"

            else:
                priority = "low"

            return {
                "important": important,
                "priority": priority,
                "raw_response": content
            }

        except Exception as error:

            logger.error(
                f"AI classification failed: {error}"
            )

            return {
                "important": False,
                "priority": "low",
                "raw_response": str(error)
            }