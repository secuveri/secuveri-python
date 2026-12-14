# secuveri for Python

The Python SDK for [secuveri](https://secuveri.com), identity and age verification from Zug, Switzerland. API docs: https://app.secuveri.com/docs

It creates verification sessions, reads signed results and checks them against the published keys, and verifies webhook signatures. Every other endpoint of the API is available too, with typed models generated from the [OpenAPI description](https://app.secuveri.com/openapi.json).

Python 3.9 or later.

## Install

```sh
pip install secuveri
```

## Authentication

Create an API key in the secuveri dashboard under Settings, API keys. `sk_test_` keys run in the sandbox, `sk_live_` keys in production. The base URL is the same for both. Keep the key on your server, never in a browser or app.

```python
import os
from secuveri import Secuveri

client = Secuveri(
    api_key=os.environ["SECUVERI_API_KEY"],                  # sk_test_... or sk_live_...
    organization_id=os.environ.get("SECUVERI_ORGANIZATION_ID"),  # checks that results were issued to you
    # base_url="http://localhost:3011",                      # default https://api-verify.secuveri.com
)
```

The key goes in the `x-api-key` header of every request.

## Create a session

```python
session = client.create_session(
    workflow_id="<published workflow id>",
    vendor_data="customer-1042",
    language="de",
    idempotency_key="signup-1042",  # a retry returns the same session without a second charge
)
print(session["url"])  # send the person here, or show it with @secuveri/web
```

Any field of `POST /v1/sessions` can be passed as a keyword argument: `workflow_id`, `vendor_data`, `metadata`, `callback_url`, `language`, `contact`, `send_link`, `expected_details`, `sandbox_scenario`, `type`, `reusable`.

With an `sk_test_` key, `sandbox_scenario="approved"` (or `review_liveness`, `declined_tampered`, ...) finishes the session at once with that outcome. It sends the usual webhook and signed result and costs nothing.

## Read the signed result

```python
from secuveri import SecuveriApiError

try:
    result = client.get_result(session["verification_id"])  # or the session id
except SecuveriApiError as error:
    if error.status == 409:
        ...  # still running: wait for the webhook
    raise

verification = result["verification"]
if verification["status"] == "COMPLETE" and verification["verdict"] == "APPROVED":
    ...  # go ahead
save_evidence(result["jws"])  # the signed result itself
```

`get_result` fetches `GET /v1/verifications/{id}/result` and verifies the ES256 signature with the key from `/.well-known/jwks.json` whose `kid` matches. Keys are cached for 5 minutes and fetched again once if the `kid` is unknown. With `organization_id` set, it also checks `aud`. The signed result holds no personal data.

## Check a webhook

Pass the raw body, exactly as received, and the `secuveri-signature` header. Flask example:

```python
import os
from flask import Flask, request
from secuveri import SecuveriSignatureError, verify_webhook

app = Flask(__name__)

@app.post("/webhooks/secuveri")
def secuveri_webhook():
    try:
        event = verify_webhook(
            request.get_data(),
            request.headers.get("secuveri-signature"),
            os.environ["SECUVERI_WEBHOOK_SECRET"],  # whsec_...
        )
    except SecuveriSignatureError as error:
        return error.code, 400
    # event["id"] is stable across retries: drop duplicates. Then read the signed result.
    return "", 204
```

The header is `t=<unix seconds>,v1=<hex>`, an HMAC-SHA256 of `<t>.<raw body>` with the endpoint's signing secret. `verify_webhook` compares in constant time, accepts any of several `v1` values (during a secret change) and refuses timestamps more than 300 seconds away (`tolerance_seconds` changes this). `client.verify_webhook(body, signature, secret, jws=...)` also checks the `secuveri-jws` header when result signing is on.

## AML screening

```python
screening = client.screen_person(
    name="Anna Muster",
    date_of_birth="1980-04-12",
    nationality="CHE",
    idempotency_key="onboarding-1042-aml",  # charged per call: reuse the key on retries
)
print(screening["state"])  # CLEAR or POSSIBLE_MATCH
for hit in screening.get("hits", []):
    print(hit["list"], hit["matched_name"], hit["score"])
```

## Other endpoints

`client.get_verification(id)`, `client.list_verifications(status=..., limit=...)` and `client.add_list_entry(kind=..., type=..., value=...)` cover common calls. For anything else, use `client.request(method, path, json_body=..., params=...)`, or the generated, typed functions in `secuveri.openapi.api.default` with `client.api`:

```python
from secuveri.openapi.api.default import list_workflows

workflows = list_workflows.sync(client=client.api)
```

Each generated module has `sync`, `sync_detailed`, `asyncio` and `asyncio_detailed`. Models live in `secuveri.openapi.models`.

## Development

```sh
pip install -e ".[test]"
pytest
```

`src/secuveri/openapi` is generated by [openapi-python-client](https://github.com/openapi-generators/openapi-python-client). Don't edit it by hand. To update it from the current API description (needs [uv](https://docs.astral.sh/uv/)):

```sh
scripts/regenerate.sh            # downloads https://app.secuveri.com/openapi.json
scripts/regenerate.sh --offline  # uses the openapi.json in this repo
```

Releases are published to PyPI by GitHub Actions (`.github/workflows/publish.yml`) with trusted publishing when a release is published or a `v*` tag is pushed. The tag must match the version in `src/secuveri/_version.py`.

## Links

- Website: https://secuveri.com
- API docs: https://app.secuveri.com/docs
- Node.js SDK: [`@secuveri/node`](https://www.npmjs.com/package/@secuveri/node)
- Examples: https://github.com/secuveri/examples
- Contact: hello@secuveri.cloud

## Licence

MIT, see [LICENSE](LICENSE).
