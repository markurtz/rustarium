# Reference

The Reference section contains the complete technical documentation for `rustarium` — API classes, configuration options, CLI reference, and test coverage reports.

## In This Section

<div class="grid cards" markdown>

-   **[:material-console: CLI](cli.md)**

    Command-line usage and subcommands.

-   **[:material-api: Python API](python_api/index.md)**

    Complete public Python API documentation.

-   **[:material-api: Rust API](rust_api.md)**

    Rust crates and core API references.

-   **[:material-shield-check: Python Tests](python_coverage.md)**

    Python coverage reports for unit, integration, functional, and E2E tests.

-   **[:material-shield-check: Rust Tests](rust_coverage.md)**

    Rust coverage reports for unit, integration, and functional tests.

</div>

## Python API Usage

`rustarium` can also be used programmatically in your own Python scripts:

```python
from rustarium import Settings, configure_logger, logger
from rustarium.logging import LoggingSettings

# Initialize the global logger
configure_logger(LoggingSettings(enabled=True, level="INFO"))

# Load application settings
settings = Settings(environment="production")

# Log the current configuration
logger.info("Application initialized with settings: {}", settings)
```
