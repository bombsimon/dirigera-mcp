import asyncio
import base64
import hashlib
from urllib.parse import parse_qs

import pytest

from conftest import FakeHub
from dirigera_mcp.pairing import Pairing, PairingError


class TestPairing:
    @staticmethod
    def pair(hub: FakeHub) -> str:
        async def run() -> str:
            async with hub.connection.anonymous_client() as client:
                pairing = Pairing(client, attempts=3, delay_seconds=0)

                return await pairing.finish(await pairing.start())

        return asyncio.run(run())

    def test_waits_for_the_button(self, fake_hub: FakeHub) -> None:
        fake_hub.answer("GET", "/oauth/authorize", 200, {"code": "code"})
        fake_hub.answer(
            "POST",
            "/oauth/token",
            403,
            {"error": "Button not pressed or presence time stamp timed out."},
        )
        fake_hub.answer("POST", "/oauth/token", 200, {"access_token": "token"})

        assert self.pair(fake_hub) == "token"

        authorize, *_, exchange = fake_hub.requests
        form = parse_qs(exchange.content.decode())
        digest = hashlib.sha256(form["code_verifier"][0].encode()).digest()
        challenge = base64.urlsafe_b64encode(digest).rstrip(b"=").decode()
        assert authorize.url.params["code_challenge"] == challenge
        assert form["grant_type"] == ["authorization_code"]

    def test_stops_when_the_request_expires(self, fake_hub: FakeHub) -> None:
        fake_hub.answer("GET", "/oauth/authorize", 200, {"code": "code"})
        fake_hub.answer(
            "POST", "/oauth/token", 403, {"error": "Pairing request timed out"}
        )

        with pytest.raises(PairingError, match="timed out"):
            self.pair(fake_hub)

        assert len(fake_hub.requests) == 2
