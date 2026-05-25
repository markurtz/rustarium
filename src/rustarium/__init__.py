"""
Core initialization module for the rustarium package.

This module serves as the primary entry point for the library, exposing the public
API components such as logging settings, application configuration, and version
metadata for convenient access by downstream consumers.
"""

from __future__ import annotations

from .client import AsyncRustariumClient, RustariumClient
from .exceptions import (
    ConfigurationError,
    OrchestrationError,
    RustariumError,
    SecurityError,
    WorkerError,
)
from .logging import LoggingSettings, configure_logger, logger
from .schemas import (
    ConcurrentConfig,
    ConstantRateConfig,
    JobConfig,
    JobContext,
    Metrics,
    PoissonConfig,
    RustariumContext,
    SecurityProfile,
    UpdatePayload,
    ViolationPolicy,
    Workload,
    WorkloadStatus,
)
from .settings import Settings
from .version import __version__

try:
    from ._rust import sum_as_string
except ImportError:

    def sum_as_string(a: int, b: int) -> str:
        """Fallback sum function when compiled extension is not available."""
        return str(a + b)


__all__ = [
    "AsyncRustariumClient",
    "ConcurrentConfig",
    "ConfigurationError",
    "ConstantRateConfig",
    "JobConfig",
    "JobContext",
    "LoggingSettings",
    "Metrics",
    "OrchestrationError",
    "PoissonConfig",
    "RustariumClient",
    "RustariumContext",
    "RustariumError",
    "SecurityError",
    "SecurityProfile",
    "Settings",
    "UpdatePayload",
    "ViolationPolicy",
    "WorkerError",
    "Workload",
    "WorkloadStatus",
    "__version__",
    "configure_logger",
    "logger",
    "sum_as_string",
]
