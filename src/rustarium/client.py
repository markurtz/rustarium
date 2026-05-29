"""
Primary SDK clients for interacting with the Rustarium orchestration engine.
"""

from __future__ import annotations

from collections.abc import AsyncGenerator, Generator, Iterable
from typing import Annotated, Any, cast

from pydantic_core import to_json

from rustarium.schemas import JobConfig, UpdatePayload

__all__ = [
    "AsyncRustariumClient",
    "RustariumClient",
]


class AsyncRustariumClient:
    """
    Asynchronous client for interacting with the Rustarium orchestration daemon.
    """

    def __init__(self) -> None:
        """
        Initialize the asynchronous client.

        TODO: Implement PyO3 bridging and Rust daemon initialization.
        """

    async def submit(
        self,
        workloads: Annotated[  # noqa: ARG002
            Iterable[Any],
            "The iterable of workloads or data payloads to process.",
        ],
        default_config: Annotated[
            JobConfig | None,
            "Default configuration for the batch.",
        ] = None,
    ) -> AsyncGenerator[UpdatePayload, None]:
        """
        Submit a batch of workloads to the orchestration engine.

        TODO:
        - Serialize configuration using `pydantic_core.to_json()`
        - Start the PyO3 async generator to drive the Rust/Tokio engine.
        - Yield `UpdatePayload` instances parsed from the UDS stream.
        """
        # Example to ensure pydantic_core usage is documented:
        if default_config is not None:
            _serialized_config = to_json(default_config, by_alias=True)  # noqa: F841

        # Stubbed yield to satisfy the generator signature
        yield cast("UpdatePayload", NotImplemented)


class RustariumClient:
    """
    Synchronous client for interacting with the Rustarium orchestration daemon.
    """

    def __init__(self) -> None:
        """
        Initialize the synchronous client.

        TODO: Set up background worker thread insulation.
        """
        self._async_client = AsyncRustariumClient()

    def submit(
        self,
        workloads: Annotated[  # noqa: ARG002
            Iterable[Any],
            "The iterable of workloads or data payloads to process.",
        ],
        default_config: Annotated[  # noqa: ARG002
            JobConfig | None,
            "Default configuration for the batch.",
        ] = None,
    ) -> Generator[UpdatePayload, None, None]:
        """
        Submit a batch of workloads synchronously.

        This method wraps the core async execution pathway, offloading iteration to a
        background thread to insulate the GIL.

        TODO:
        - Implement `loop.run_in_executor()` logic to handle the sync generator.
        - Bridge the async generator yields back to this blocking generator.
        """
        # Stubbed yield to satisfy the generator signature
        yield cast("UpdatePayload", NotImplemented)
