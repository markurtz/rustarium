"""
Core exception hierarchy for the rustarium package.
"""

from __future__ import annotations

__all__ = [
    "ConfigurationError",
    "OrchestrationError",
    "RustariumError",
    "SecurityError",
    "WorkerError",
]


class RustariumError(Exception):
    """
    Base exception class for all Rustarium errors.
    """


class ConfigurationError(RustariumError):
    """
    Exception raised for invalid constraints, unparseable objects, or bad
    environment state.
    """


class OrchestrationError(RustariumError):
    """
    Exception raised for general engine failures, communication timeouts,
    or scheduling issues.
    """


class WorkerError(RustariumError):
    """
    Exception raised for process crashes, user-code exceptions, or
    application-level panics.
    """


class SecurityError(RustariumError):
    """
    Exception raised for isolation violations such as attempting a SandboxEscape,
    or breaching ceilings.
    """
