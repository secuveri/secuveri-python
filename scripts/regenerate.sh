#!/usr/bin/env bash
# Regenerates src/secuveri/openapi from the secuveri OpenAPI description.
#
#   scripts/regenerate.sh            download the current spec, then generate
#   scripts/regenerate.sh --offline  generate from the openapi.json in the repo
#
# Needs uv (https://docs.astral.sh/uv/). The generator and formatter versions
# are pinned so the output only changes when the spec does.
set -euo pipefail
cd "$(dirname "$0")/.."

SPEC_URL="${SECUVERI_OPENAPI_URL:-https://app.secuveri.com/openapi.json}"
GENERATOR="openapi-python-client==0.26.2"
RUFF="ruff==0.8.6"

if [[ "${1:-}" != "--offline" ]]; then
  curl -fsSL "$SPEC_URL" -o openapi.json
fi

rm -rf src/secuveri/openapi
uvx --from "$GENERATOR" openapi-python-client generate \
  --path openapi.json \
  --meta none \
  --output-path src/secuveri/openapi \
  --config openapi-python-client.yaml

# openapi-python-client 0.26 writes "Trueand" for properties with "const": true.
python3 - <<'PY'
import pathlib, re
for path in pathlib.Path("src/secuveri/openapi").rglob("*.py"):
    text = path.read_text()
    fixed = re.sub(r"\b(True|False|None)(and|or) ", r"\1 \2 ", text)
    if fixed != text:
        path.write_text(fixed)
PY

uvx "$RUFF" format --quiet --target-version py39 src/secuveri/openapi
echo "Generated src/secuveri/openapi from $(python3 -c 'import json; print(json.load(open("openapi.json"))["info"]["title"])')"
