import os
import ssl
import tomllib
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Self

import httpx2

from .client import AuthenticatedClient, Client


class ConfigurationError(Exception):
    pass


@dataclass(frozen=True)
class HubConnection:
    host: str
    certificate_path: str | None = None
    transport: httpx2.AsyncBaseTransport | None = None

    @property
    def base_url(self) -> str:
        return f"https://{self.host}:8443/v1"

    def anonymous_client(self) -> Client:
        return Client(
            base_url=self.base_url,
            timeout=httpx2.Timeout(10),
            verify_ssl=self._verification(),
            httpx_args=self._http_arguments(),
        )

    def authenticated_client(self, token: str) -> AuthenticatedClient:
        return AuthenticatedClient(
            base_url=self.base_url,
            token=token,
            timeout=httpx2.Timeout(10),
            verify_ssl=self._verification(),
            httpx_args=self._http_arguments(),
        )

    def _verification(self) -> ssl.SSLContext | bool:
        # No system trusts IKEA's private CA, so verifying needs a supplied certificate.
        if self.certificate_path is None:
            return False

        try:
            context = ssl.create_default_context(cafile=self.certificate_path)
        except (OSError, ssl.SSLError) as error:
            raise ConfigurationError(
                f"Can't load the certificate {self.certificate_path}: {error}"
            ) from error

        # The hub is addressed by IP, which its certificate doesn't name.
        context.check_hostname = False
        context.verify_flags &= ~ssl.VERIFY_X509_STRICT

        return context

    def _http_arguments(self) -> dict[str, Any]:
        # Ignoring the environment keeps hub traffic and its token away from proxies.
        arguments: dict[str, Any] = {"trust_env": False}

        if self.transport is not None:
            arguments["transport"] = self.transport

        return arguments


@dataclass(frozen=True)
class Settings:
    connection: HubConnection
    token: str = field(repr=False)

    @classmethod
    def from_environment(cls, environment: Mapping[str, str] = os.environ) -> Self:
        required = ("DIRIGERA_HOST", "DIRIGERA_TOKEN")
        missing = [name for name in required if not environment.get(name)]

        if missing:
            raise ConfigurationError(
                f"Missing environment variables: {', '.join(missing)}. "
                "Set them or use --config with an existing configuration file."
            )

        return cls._create(
            environment["DIRIGERA_HOST"], environment["DIRIGERA_TOKEN"], environment
        )

    @classmethod
    def from_file(cls, path: Path, environment: Mapping[str, str] = os.environ) -> Self:
        try:
            values = tomllib.loads(path.expanduser().read_text(encoding="utf-8"))
        except (OSError, RuntimeError, ValueError) as error:
            # A parse error can quote the file, so only its kind is safe to show.
            raise ConfigurationError(
                f"Can't read {path}: {type(error).__name__}"
            ) from error

        # Existing DIRIGERA tools disagree on what to call the address.
        host = values.get("ip-address", values.get("host"))
        token = values.get("token")

        if not (isinstance(host, str) and host and isinstance(token, str) and token):
            raise ConfigurationError(
                f"{path} must have the strings ip-address (or host) and token"
            )

        return cls._create(host, token, environment)

    @classmethod
    def _create(cls, host: str, token: str, environment: Mapping[str, str]) -> Self:
        connection = HubConnection(
            host=host, certificate_path=environment.get("DIRIGERA_CA_CERT") or None
        )

        return cls(connection=connection, token=token)
