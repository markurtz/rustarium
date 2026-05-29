"""
Configuration schemas for the rustarium package.
"""

from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, Field

__all__ = [
    "ConcurrentConfig",
    "ConstantRateConfig",
    "JobConfig",
    "PoissonConfig",
    "SecurityProfile",
    "ViolationPolicy",
    "Workload",
]


SecurityProfile = Literal["SECURE_ISOLATED", "HIGH_PERFORMANCE_TRUSTED"]
ViolationPolicy = Literal["GRACEFUL", "SIGKILL"]


class JobConfig(BaseModel):
    """
    Configuration policy for a submitted batch of workloads.
    """

    min_workers: Annotated[
        int,
        Field(default=1, description="Minimum number of worker processes."),
    ]
    max_workers: Annotated[
        int,
        Field(default=1, description="Maximum number of worker processes."),
    ]
    allow_process_reuse: Annotated[
        bool,
        Field(
            default=False,
            description="If True, idle workers can be cached and reused.",
        ),
    ]

    # Environment
    env_vars: Annotated[
        dict[str, str],
        Field(
            default_factory=dict,
            description="Environment variables exposed to the sandbox.",
        ),
    ]
    mask_patterns: Annotated[
        list[str],
        Field(
            default_factory=list,
            description="Regex patterns to scrub from stdout/stderr.",
        ),
    ]

    # Access
    filesystem_access: Annotated[
        bool | list[str],
        Field(
            default=False,
            description="Allowed filesystem paths or a boolean for complete access.",
        ),
    ]
    network_access: Annotated[
        bool | list[str],
        Field(
            default=False,
            description="Allowed network routes or a boolean for complete access.",
        ),
    ]

    # Security
    security_profile: Annotated[
        SecurityProfile,
        Field(
            default="SECURE_ISOLATED",
            description="The isolation tier and capability matrix to enforce.",
        ),
    ]

    # Limits
    cpu_time_limit_ms: Annotated[
        int | None,
        Field(default=None, description="Maximum allowed CPU time in milliseconds."),
    ]
    wall_time_limit_ms: Annotated[
        int | None,
        Field(default=None, description="Max elapsed real-world time in milliseconds."),
    ]
    max_memory_bytes: Annotated[
        int | None,
        Field(default=None, description="Maximum memory consumption ceiling in bytes."),
    ]
    max_errors: Annotated[
        int | None,
        Field(default=None, description="Allowed failures before abort."),
    ]
    max_error_rate: Annotated[
        float | None,
        Field(default=None, description="Ratio of allowed failures before abortion."),
    ]
    violation_policy: Annotated[
        ViolationPolicy,
        Field(
            default="SIGKILL",
            description="The enforcement policy for limit breaches.",
        ),
    ]


class Workload(BaseModel):
    """
    Represents a single unit of execution.
    """

    payload: Annotated[Any, Field(description="The arbitrary Python object or data.")]
    override_config: Annotated[
        JobConfig | None,
        Field(
            default=None,
            description="Workload-specific overrides for the overarching JobConfig.",
        ),
    ]


class ConcurrentConfig(BaseModel):
    """
    Strategy for executing workloads concurrently.
    """

    target_workloads: Annotated[
        int,
        Field(
            default=1,
            description="The active number of workloads that should run concurrently.",
        ),
    ]


class ConstantRateConfig(BaseModel):
    """
    Strategy for executing workloads at a constant rate over time.
    """

    tasks_per_second: Annotated[
        float,
        Field(description="Target rate of workload execution per second."),
    ]


class PoissonConfig(BaseModel):
    """
    Strategy for executing workloads following a Poisson distribution.
    """

    arrival_rate_lambda: Annotated[
        float,
        Field(description="The average rate of incoming tasks (lambda)."),
    ]
