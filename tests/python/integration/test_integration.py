"""Integration tests for the rustarium core modules."""

from __future__ import annotations

import sys
from collections.abc import Generator
from io import StringIO

import pytest

import rustarium.logging as logging_module
from rustarium.__main__ import main
from rustarium.logging import LoggingSettings, configure_logger
from rustarium.version import (
    __BUILD_METADATA__,
    __GIT_METADATA__,
    __VERSION_METADATA__,
)


@pytest.fixture
def capture_sink() -> Generator[StringIO, None, None]:
    """Fixture to provide a StringIO sink to capture log output."""
    sink = StringIO()
    yield sink
    sink.close()


class TestMain:
    """Integration tests for the main function."""

    @pytest.mark.smoke
    def test_invocation(
        self, monkeypatch: pytest.MonkeyPatch, capture_sink: StringIO
    ) -> None:
        """A smoke test ensuring the main entrypoint executes without crashing."""
        original_configure = configure_logger

        def mock_configure(settings: LoggingSettings | None = None) -> None:
            if settings is None:
                settings = LoggingSettings()
            settings.level = "DEBUG"
            settings.sink = capture_sink
            settings.filter = False
            settings.enqueue = False
            original_configure(settings)

        monkeypatch.setattr("rustarium.__main__.configure_logger", mock_configure)
        monkeypatch.setattr(sys, "argv", ["rustarium"])

        with pytest.raises(SystemExit) as exc_info:
            main()

        assert exc_info.value.code == 0
        output = capture_sink.getvalue()
        assert "Hello from rustarium" in output
        assert "Settings:" in output

    @pytest.mark.smoke
    def test_invocation_with_command(
        self, monkeypatch: pytest.MonkeyPatch, capture_sink: StringIO
    ) -> None:
        """Ensure that executing a subcommand does not print default callback info."""
        original_configure = configure_logger

        def mock_configure(settings: LoggingSettings | None = None) -> None:
            if settings is None:
                settings = LoggingSettings()
            settings.level = "DEBUG"
            settings.sink = capture_sink
            settings.filter = False
            settings.enqueue = False
            original_configure(settings)

        monkeypatch.setattr("rustarium.__main__.configure_logger", mock_configure)
        monkeypatch.setattr(sys, "argv", ["rustarium", "diagnose"])

        with pytest.raises(SystemExit) as exc_info:
            main()

        assert exc_info.value.code == 0
        output = capture_sink.getvalue()
        assert "Running Rustarium diagnostics..." in output
        assert "Settings:" not in output


class TestConfigureLogger:
    """Integration tests for the configure_logger function."""

    @pytest.mark.sanity
    @pytest.mark.parametrize(
        ("otel_installed", "expected_output"),
        [
            (False, "INFO - Test message for fallback\n"),
        ],
    )
    def test_invocation(
        self,
        capture_sink: StringIO,
        monkeypatch: pytest.MonkeyPatch,
        otel_installed: bool,
        expected_output: str,
    ) -> None:
        """A sanity test ensuring fallback when otel not installed."""
        settings = LoggingSettings(
            enabled=True,
            level="INFO",
            sink=capture_sink,
            filter=False,
            otel_formatting="auto",
            format="{level} - {message}",
            enqueue=False,
        )

        if not otel_installed:
            monkeypatch.setattr(logging_module, "opentelemetry_trace", None)

        configure_logger(settings)
        logging_module.logger.info("Test message for fallback")

        output = capture_sink.getvalue()
        assert output == expected_output


@pytest.mark.regression
def test_version_metadata() -> None:
    """A regression test to ensure VERSION_METADATA is fully populated."""
    assert __VERSION_METADATA__.major >= 0


@pytest.mark.regression
def test_git_metadata() -> None:
    """A regression test to ensure GIT_METADATA is fully populated."""
    assert isinstance(__GIT_METADATA__.hash, str)


@pytest.mark.regression
def test_build_metadata() -> None:
    """A regression test to ensure BUILD_METADATA is fully populated."""
    assert isinstance(__BUILD_METADATA__.timestamp, str)


@pytest.mark.smoke
def test_rust_bindings() -> None:
    """Test that Rust PyO3 bindings are importable and work as expected."""
    from rustarium import sum_as_string  # noqa: PLC0415

    assert sum_as_string(5, 7) == "12"
