class AppException(Exception):
    """Base application exception."""


class EventProcessingError(AppException):
    """Raised when event processing fails."""


class NotificationDeliveryError(AppException):
    """Raised when notification delivery fails."""


class AIServiceError(AppException):
    """Raised when AI provider fails."""