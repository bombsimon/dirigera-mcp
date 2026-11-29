import shlex
from pathlib import Path

import pytest

from dirigera_mcp.banner import Banner
from dirigera_mcp.config import HubConnection, Settings


class TestBanner:
    @staticmethod
    def settings(certificate_path: str | None = None) -> Settings:
        return Settings(HubConnection("192.168.1.100", certificate_path), "secret")

    @pytest.mark.parametrize(
        ("certificate_path", "expected"),
        [(None, "certificate not verified"), ("hub.pem", "certificate verified")],
    )
    def test_status(self, certificate_path: str | None, expected: str) -> None:
        status = Banner(self.settings(certificate_path), None).status()

        assert "192.168.1.100" in status
        assert expected in status

    def test_hint_for_environment_hides_the_token(self) -> None:
        hint = Banner(self.settings(), None).connect_hint()

        assert 'DIRIGERA_TOKEN="$DIRIGERA_TOKEN"' in hint
        assert "DIRIGERA_HOST=192.168.1.100" in hint
        assert "secret" not in hint

    def test_hint_uses_absolute_quoted_paths(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        directory = tmp_path / "with space"
        directory.mkdir()
        monkeypatch.chdir(directory)
        banner = Banner(self.settings("hub.pem"), Path("config.toml"))

        arguments = shlex.split(banner.connect_hint().splitlines()[-1])

        assert arguments[-2:] == ["--config", str(directory.resolve() / "config.toml")]
        assert f"DIRIGERA_CA_CERT={directory.resolve() / 'hub.pem'}" in arguments
        assert not any("DIRIGERA_TOKEN" in argument for argument in arguments)
