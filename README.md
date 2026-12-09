# AI Automation Lab

[![Reference tests](https://github.com/NIKVIBEDEV/ai-automation-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/NIKVIBEDEV/ai-automation-lab/actions/workflows/tests.yml)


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

Reject malformed model outputs, constrain permitted categories, keep human review explicit and avoid exposing customer data. Provider integration and evaluation datasets are future work.


[Developer profile](https://github.com/NIKVIBEDEV) · [IncoTeam](https://incoteam.in)

## Local workflow demonstration

Run `python workflow.py` to exercise the injectable model adapter using a fixed synthetic fixture. Validated suggestions always remain in `awaiting_human_review`. No live LLM calls, credentials or autonomous external actions are implemented.
