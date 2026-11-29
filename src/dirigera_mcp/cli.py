import argparse
import asyncio
import os
import sys
from pathlib import Path

from .banner import Banner
from .config import ConfigurationError, HubConnection, Settings
from .pairing import Pairing, PairingError
from .server import DirigeraServer


class CommandLine:
    def run(self) -> None:
        parser = argparse.ArgumentParser(
            prog="dirigera-mcp", description="MCP server for the IKEA DIRIGERA hub."
        )
        parser.add_argument(
            "--config",
            type=Path,
            help="TOML file with an existing token, used instead of the environment",
        )
        commands = parser.add_subparsers(dest="command")
        pair = commands.add_parser("pair", help="get an access token from the hub")
        pair.add_argument("host", help="IP address or hostname of the hub")
        arguments = parser.parse_args()

        try:
            if arguments.command == "pair":
                asyncio.run(self._pair(arguments.host))
            else:
                self._serve(arguments.config)
        except (ConfigurationError, PairingError) as error:
            sys.exit(f"dirigera-mcp: {error}")

    @staticmethod
    def _serve(config_path: Path | None) -> None:
        if config_path is None:
            settings = Settings.from_environment()
        else:
            settings = Settings.from_file(config_path)

        client = settings.connection.authenticated_client(settings.token)
        server = DirigeraServer(client).build()
        banner = Banner(settings, config_path)
        print(banner.status(), file=sys.stderr)

        if sys.stdin.isatty():
            print(banner.connect_hint(), file=sys.stderr)

        server.run()

    @staticmethod
    async def _pair(host: str) -> None:
        connection = HubConnection(host, os.environ.get("DIRIGERA_CA_CERT") or None)

        async with connection.anonymous_client() as client:
            pairing = Pairing(client)
            code = await pairing.start()
            print(
                "Press the action button on the bottom of the hub within 60 seconds.",
                file=sys.stderr,
            )
            print(await pairing.finish(code))


def main() -> None:
    CommandLine().run()
