# Acceptance Checklist

## Before Handoff

- [ ] `docker compose up -d` starts without errors
- [ ] `GET /health` returns `{"status": "ok"}`
- [ ] All specified endpoints work as described
- [ ] `.env.example` contains all required variables
- [ ] No hardcoded secrets in code
- [ ] Tests pass: `pytest tests/ -v`
- [ ] Lint passes: `ruff check src/ tests/`
- [ ] README describes how to run and test
- [ ] Seed data available for demo

## What's Included

- [ ] _List implemented features here_

## What's NOT Included

- [ ] _List excluded features / known limitations here_

## Demo Scenarios

1. _Describe step-by-step demo scenario_
