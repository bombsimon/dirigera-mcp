import shlex
from importlib.metadata import version
from pathlib import Path

from .config import Settings


class Banner:
    """Startup text. Must never be written to stdout, which carries the protocol."""

    _checkout = Path(__file__).resolve().parents[2]

    def __init__(self, settings: Settings, config_path: Path | None) -> None:
        self._connection = settings.connection
        self._config_path = config_path

    def status(self) -> str:
        verification = (
            "not verified" if self._connection.certificate_path is None else "verified"
        )

        return (
            f"dirigera-mcp {version('dirigera-mcp')}, hub {self._connection.host}, "
            f"certificate {verification}"
        )

    def connect_hint(self) -> str:
        return (
            "Waiting for an MCP client on stdin. Clients start their own server, so "
            "stop this one\nwith Ctrl+C. To add it to Claude Code, run:\n"
            f"  {self._connect_command()}"
        )

    def _connect_command(self) -> str:
        parts = ["claude mcp add dirigera"]

        if self._config_path is None:
            parts.append(
                f"--env {shlex.quote(f'DIRIGERA_HOST={self._connection.host}')}"
            )
            # Left for the shell to expand, so the token isn't shown.
            parts.append('--env DIRIGERA_TOKEN="$DIRIGERA_TOKEN"')

        if self._connection.certificate_path is not None:
            certificate = Path(self._connection.certificate_path).resolve()
            parts.append(f"--env {shlex.quote(f'DIRIGERA_CA_CERT={certificate}')}")

        parts.append("--")

        if (self._checkout / "pyproject.toml").is_file():
            parts.append(f"uv run --directory {shlex.quote(str(self._checkout))}")

        parts.append("dirigera-mcp")

        # The client starts the server from another directory.
        if self._config_path is not None:
            absolute_path = self._config_path.expanduser().resolve()
            parts.append(f"--config {shlex.quote(str(absolute_path))}")

        return " ".join(parts)
