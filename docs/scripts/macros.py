"""
Custom Zensical macros for markdown document processing.

This module defines hooks to dynamically modify documentation pages
during Zensical builds, such as conditionally embedding files and
generating links to Rust API reference documentation.
"""

from __future__ import annotations

from pathlib import Path
from typing import Annotated, Any

__all__: Annotated[
    list[str],
    "The list of public symbols exported by this module.",
] = [
    "RUST_API_SRC",
    "define_env",
]

RUST_API_SRC: Annotated[
    Path,
    "The directory path containing generated Rust API reference HTML.",
] = Path(".docs/rust_api/doc")


def define_env(env: Any) -> None:
    """
    Register custom macros in the documentation environment.

    This function hooks into Zensical's build cycle to register dynamic markdown
    macros, enabling conditional file inclusion and API documentation linking.

    Example:
        >>> class MockEnv:
        ...     def macro(self, func): return func
        >>> define_env(MockEnv())

    :param env: The documentation environment instance used to register macros.
    :return: None
    """

    @env.macro
    def include_file_or_placeholder(file_path: str, placeholder: str) -> str:
        target_path = Path(file_path)
        if target_path.exists():
            return target_path.read_text(encoding="utf-8")
        return placeholder

    @env.macro
    def include_rust_api_reference() -> str:
        if RUST_API_SRC.exists():
            return (
                "The Rust API documentation has been successfully generated.\n\n"
                "* **[Open Rust API Reference (rustarium_core)]"
                "(rust_api/rustarium_core/index.html)**\n"
            )
        return (
            "The Rust API documentation is not included in this build.\n\n"
            "To generate the Rust API documentation, run:\n"
            "```bash\n"
            "hatch run rust:docs\n"
            "```\n"
        )
