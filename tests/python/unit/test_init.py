"""Unit tests for the __init__ module."""

from __future__ import annotations

import pytest

import rustarium


@pytest.mark.smoke
def test___all__() -> None:
    """Verify that the root __init__.py correctly exposes expected API."""
    expected_exports = [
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
    assert rustarium.__all__ == expected_exports
    for export_name in expected_exports:
        assert hasattr(rustarium, export_name)
