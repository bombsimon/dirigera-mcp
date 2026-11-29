from pathlib import Path

import pytest

from dirigera_mcp.config import ConfigurationError, HubConnection, Settings


class TestSettings:
    def test_reads_environment_without_exposing_the_token(self) -> None:
        settings = Settings.from_environment(
            {"DIRIGERA_HOST": "hub", "DIRIGERA_TOKEN": "secret"}
        )

        assert settings.connection.base_url == "https://hub:8443/v1"
        assert "secret" not in repr(settings)

    def test_names_missing_variables(self) -> None:
        with pytest.raises(ConfigurationError, match="DIRIGERA_TOKEN"):
            Settings.from_environment({"DIRIGERA_HOST": "hub"})

    def test_reports_unreadable_certificate(self) -> None:
        with pytest.raises(ConfigurationError, match="certificate"):
            HubConnection("hub", "/missing.pem").authenticated_client("token")

    @pytest.mark.parametrize("host_key", ["ip-address", "host"])
    def test_reads_existing_file(self, tmp_path: Path, host_key: str) -> None:
        path = tmp_path / "config.toml"
        path.write_text(f'{host_key} = "192.168.1.100"\ntoken = "secret"\n')

        settings = Settings.from_file(path, {"DIRIGERA_CA_CERT": "hub.pem"})

        assert settings.token == "secret"
        assert settings.connection == HubConnection("192.168.1.100", "hub.pem")

    @pytest.mark.parametrize(
        "content", ['token = "secret"', 'host = "hub"\ntoken = 1', "token = secret"]
    )
    def test_rejects_invalid_file_without_exposing_it(
        self, tmp_path: Path, content: str
    ) -> None:
        path = tmp_path / "config.toml"
        path.write_text(content)

        with pytest.raises(ConfigurationError) as raised:
            Settings.from_file(path, {})

        assert "secret" not in str(raised.value)

    def test_rejects_missing_file(self, tmp_path: Path) -> None:
        with pytest.raises(ConfigurationError, match="FileNotFoundError"):
            Settings.from_file(tmp_path / "missing.toml", {})
