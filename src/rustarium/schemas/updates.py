"""
Update payload schemas for the rustarium package.
"""

from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, Field

__all__ = [
    "JobContext",
    "Metrics",
    "RustariumContext",
    "UpdatePayload",
    "WorkloadStatus",
]


class JobContext(BaseModel):
    """
    Overall job-level metadata and aggregated metrics.
    """

    job_id: Annotated[str, Field(description="Unique identifier for the job.")]
    total_workloads: Annotated[
        int, Field(description="Total number of workloads processed so far.")
    ]
    total_failures: Annotated[
        int, Field(description="Total number of failed workloads so far.")
    ]
    status: Annotated[
        Literal["Submitted", "Running", "Draining", "Completed", "Aborted"],
        Field(description="Current state of the job."),
    ]


class RustariumContext(BaseModel):
    """
    System-level orchestration health and state.
    """

    active_workers: Annotated[
        int, Field(description="Number of currently active worker processes.")
    ]
    orchestrator_cpu_usage: Annotated[
        float, Field(description="CPU usage percentage of the orchestrator daemon.")
    ]
    orchestrator_memory_bytes: Annotated[
        int, Field(description="Memory consumption of the daemon in bytes.")
    ]


class WorkloadStatus(BaseModel):
    """
    Status transitions for a specific workload.
    """

    workload_id: Annotated[str, Field(description="Unique ID for the workload.")]
    worker_id: Annotated[
        str | None,
        Field(
            default=None,
            description="Identifier of the worker processing this workload.",
        ),
    ]
    state: Annotated[
        Literal["Pending", "Ready", "Executing", "Throttled", "Terminated", "Failed"],
        Field(description="Current execution state of the workload/worker."),
    ]


class Metrics(BaseModel):
    """
    Telemetry, latency, and resource statistics tied to a workload's execution.
    """

    execution_latency_ms: Annotated[
        float | None, Field(default=None, description="Latency of workload execution.")
    ]
    peak_memory_bytes: Annotated[
        int | None, Field(default=None, description="Peak memory used in execution.")
    ]
    custom_metrics: Annotated[
        dict[str, float],
        Field(default_factory=dict, description="Custom metrics reported by workload."),
    ]


class UpdatePayload(BaseModel):
    """
    Unified payload yielded during the update stream of a job submission.
    """

    job_context: Annotated[JobContext, Field(description="Overall job-level metadata.")]
    rustarium_context: Annotated[
        RustariumContext, Field(description="System-level orchestration health.")
    ]
    workload_status: Annotated[
        WorkloadStatus, Field(description="Status transitions for this workload.")
    ]
    metrics: Annotated[Metrics, Field(description="Telemetry and resource statistics.")]
    result: Annotated[
        Any | None,
        Field(default=None, description="The actual execution output (if completed)."),
    ]
