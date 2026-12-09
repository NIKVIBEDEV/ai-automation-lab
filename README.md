# AI Automation Lab

[![Reference tests](https://github.com/NIKVIBEDEV/ai-automation-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/NIKVIBEDEV/ai-automation-lab/actions/workflows/tests.yml)

[![CodeQL](https://github.com/NIKVIBEDEV/ai-automation-lab/actions/workflows/codeql.yml/badge.svg)](https://github.com/NIKVIBEDEV/ai-automation-lab/actions/workflows/codeql.yml)

> Practical experiments in structured AI workflows, input validation and human review.

This repository contains a small AI-assisted, dependency-free Python reference for validating structured support-triage outputs. It is a starter project, not a deployed AI service; no LLM provider is called and no API keys are required.

## Architecture

```mermaid
flowchart LR
 A[Model output JSON] --> B[Schema validation]
 B --> C[Routing suggestion]
 C --> D[Human review]
```

## Run

```sh
python -m unittest -v
```

## Engineering principles

Reject malformed model outputs, constrain permitted categories, keep human review explicit and avoid exposing customer data. Provider integration and real model evaluation datasets are future work. A deterministic validation fixture suite is included.


[Developer profile](https://github.com/NIKVIBEDEV) · [IncoTeam](https://incoteam.in)

## Local workflow demonstration

Run `python workflow.py` to exercise the injectable model adapter using a fixed synthetic fixture. Validated suggestions always remain in `awaiting_human_review`. No live LLM calls, credentials or autonomous external actions are implemented.

## Local HTTP API

Run `python api.py`. The reference server binds only to `127.0.0.1:8080` and uses synthetic model output.

```bash
curl http://127.0.0.1:8080/health
curl -X POST http://127.0.0.1:8080/v1/triage -H 'Content-Type: application/json' -d '{"message":"Example ticket"}'
```

| Endpoint | Purpose |
| --- | --- |
| `GET /health` | Local readiness and demo mode |
| `POST /v1/triage` | Validate a synthetic routing suggestion for human review |

Route-level tests cover valid and invalid inputs, oversized payloads and unknown endpoints. This is not a production API: authentication, live model integration, rate limiting, durable storage and deployment are outside scope.

[Security](SECURITY.md) · [Contributing](CONTRIBUTING.md)

## API contract, evaluation and container

- [OpenAPI 3.0 contract](openapi.json) — documented local endpoints and schemas.
- Run `python evaluation.py` for six deterministic validation fixtures. This tests schema enforcement, not model intelligence.
- Build and start the non-root container:

```sh
docker build -t ai-lab .
docker run --rm --name ai-lab --network none ai-lab
# In another terminal:
docker exec ai-lab python -c 'import urllib.request; print(urllib.request.urlopen("http://127.0.0.1:8080/health").read().decode())'
```

The API stays inside the container's loopback interface. The CI workflow builds the image, checks readiness, runs unit tests and validates the OpenAPI JSON syntax. Full OpenAPI semantic validation and production hardening are outside this example's scope.

## Advanced reference modules

- `knowledge.py`: lexical retrieval and grounded-prompt construction over a synthetic corpus. This is a retrieval prototype, not a deployed vector RAG service.
- `mcp_server.py`: local stdio MCP tools, read-only; install `python -m pip install -r requirements-dev.txt`, then run `python mcp_server.py` with an MCP host.
- `llm_adapter.py`: optional OpenAI Chat Completions adapter. Set ENABLE_LIVE_LLM=1, OPENAI_API_KEY and OPENAI_MODEL privately in your environment, then run `python llm_adapter.py`. This may incur provider charges; the CI uses a mocked transport only. Never submit customer data or commit keys.
- `security.py`: optional bearer token using DEMO_API_TOKEN and a bounded process-wide rate limiter (10 POST attempts per minute after auth). This is a loopback demo, not production access control.

Run `python -m pip install -r requirements-dev.txt` before the full test suite, then `python -m unittest -v`. CI generates coverage reports as artifacts.

[OpenAI API reference](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create) · [MCP Python SDK v1](https://py.sdk.modelcontextprotocol.io/v1/)
