# Copyright 2026 markurtz
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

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

configure_logger()
