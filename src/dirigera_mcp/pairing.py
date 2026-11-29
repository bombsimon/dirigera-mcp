import asyncio
import base64
import hashlib
import secrets
import socket

import httpx2

from .client import Client
from .client.api.authentication import authorize, create_token
from .client.models.authorization_code import AuthorizationCode
from .client.models.error import Error
from .client.models.token import Token
from .client.models.token_request import TokenRequest
from .client.models.token_request_grant_type import TokenRequestGrantType


class PairingError(Exception):
    pass


class Pairing:
    """OAuth 2 authorization code flow with PKCE, approved with the hub's button."""

    _button_not_pressed = "Button not pressed"

    def __init__(
        self, client: Client, attempts: int = 60, delay_seconds: float = 1
    ) -> None:
        self._client = client
        self._attempts = attempts
        self._delay_seconds = delay_seconds
        self._verifier = secrets.token_urlsafe(96)

    async def start(self) -> str:
        digest = hashlib.sha256(self._verifier.encode()).digest()
        challenge = base64.urlsafe_b64encode(digest).rstrip(b"=").decode()

        try:
            response = await authorize.asyncio(
                client=self._client,
                audience="homesmart.local",
                response_type="code",
                code_challenge=challenge,
                code_challenge_method="S256",
            )
        except (httpx2.HTTPError, KeyError, ValueError) as error:
            raise PairingError(f"Can't start pairing: {error!r}") from error

        if not isinstance(response, AuthorizationCode):
            raise PairingError(self._describe(response))

        return response.code

    async def finish(self, code: str) -> str:
        body = TokenRequest(
            grant_type=TokenRequestGrantType.AUTHORIZATION_CODE,
            code=code,
            code_verifier=self._verifier,
            name=socket.gethostname(),
        )

        for _ in range(self._attempts):
            try:
                response = await create_token.asyncio(client=self._client, body=body)
            except (httpx2.HTTPError, KeyError, ValueError) as error:
                raise PairingError(f"Can't finish pairing: {error!r}") from error

            if isinstance(response, Token):
                return response.access_token

            reason = self._describe(response)

            if not reason.startswith(self._button_not_pressed):
                raise PairingError(reason)

            await asyncio.sleep(self._delay_seconds)

        raise PairingError("The button wasn't pressed in time")

    @staticmethod
    def _describe(response: Error | None) -> str:
        if response is None:
            return "The hub gave no answer"

        return response.message or response.error
