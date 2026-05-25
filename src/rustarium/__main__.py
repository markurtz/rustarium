"""
Main entrypoint for the rustarium package.

This module provides the executable routine when the package is run directly
via the command line (e.g., ``python -m rustarium``). It uses Typer to define
the CLI application and commands.
"""

from __future__ import annotations

from typing import Annotated

import typer

from rustarium.logging import LoggingSettings, configure_logger, logger
from rustarium.settings import Settings
from rustarium.version import __version__

__all__ = ["main"]

app = typer.Typer(
    help="Rustarium: High-performance process orchestrator and sandbox.",
    context_settings={"help_option_names": ["-h", "--help"]},
)


def _version_callback(value: bool) -> None:
    """Callback to display the current version."""
    if value:
        typer.echo(f"rustarium v{__version__}")
        raise typer.Exit


@app.callback(invoke_without_command=True)
def _main_callback(
    ctx: typer.Context,
    version: Annotated[  # noqa: ARG001
        bool | None,
        typer.Option(
            "--version",
            callback=_version_callback,
            is_eager=True,
            help="Show the application version and exit.",
        ),
    ] = None,
) -> None:
    """
    Global setup for the CLI application.
    Initializes application settings and logging.
    """
    configure_logger(
        LoggingSettings(
            enabled=True,
            level="INFO",
            clear_loggers=True,
            filter=("rustarium", "__main__"),
        )
    )
    settings = Settings()

    if ctx.invoked_subcommand is None:
        logger.info("Hello from rustarium v{}!", __version__)
        logger.info("Settings: {}", settings)


@app.command()
def diagnose() -> None:
    """
    Diagnose the system environment requirements.

    Automated checks for OS support, cgroups v2 availability, Docker socket permissions,
    and Python virtual environment state.

    TODO: Implement diagnostic checks.
    """
    logger.info("Running Rustarium diagnostics...")
    typer.echo("Diagnostic logic not yet implemented. (TODO)")


@app.command()
def setup() -> None:
    """
    Guide the user through configuring the local environment.

    TODO: Implement setup wizard.
    """
    logger.info("Running Rustarium setup...")
    typer.echo("Setup logic not yet implemented. (TODO)")


def main() -> None:
    """
    Execute the main routine via Typer.
    """
    app()


if __name__ == "__main__":
    main()
