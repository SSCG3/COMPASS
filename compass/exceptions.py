"""Exception classes for COMPASS framework."""


class CompassException(Exception):
    """Base exception for all COMPASS errors."""
    pass


class TaskAnalysisError(CompassException):
    """Raised when task analysis fails."""
    pass


class CollaborationError(CompassException):
    """Raised when collaboration process encounters an error."""
    pass


class AgentError(CompassException):
    """Raised when an agent encounters an error."""
    pass


class QualityError(CompassException):
    """Raised when quality thresholds are not met."""
    pass


class ConfigurationError(CompassException):
    """Raised when configuration is invalid."""
    pass