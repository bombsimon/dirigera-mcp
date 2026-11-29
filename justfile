spec_url := "https://raw.githubusercontent.com/bombsimon/dirigera-openapi/refs/heads/main/openapi.yaml"

_default:
    @just --list

# Download the latest published spec
update-spec:
    curl --fail --silent --show-error --location {{ spec_url }} --output openapi.yaml

# Regenerate the client from the vendored spec
generate:
    uv run openapi-python-client generate --path openapi.yaml --meta none \
        --output-path src/dirigera_mcp/client --overwrite

# Run the server over stdio, such as `just run --config config.toml`
[positional-arguments]
run *arguments:
    @uv run dirigera-mcp "$@"

# Format the code and fix lint errors that can be fixed automatically
format:
    uv run ruff format .
    uv run ruff check --fix .

# Check formatting, lint, types and tests without changing any files
check:
    uv run ruff format --check .
    uv run ruff check .
    uv run ty check .
    uv run pytest
