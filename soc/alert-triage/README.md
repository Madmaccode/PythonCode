# SOC Alert Triage Helper

## Goal

Build a Python utility that turns structured alert data into a consistent triage worksheet for a human analyst.

## Planned Features

- Validate required alert fields.
- Normalize timestamps, hostnames, accounts and indicators.
- Summarize the alert and related observations.
- Record analyst questions, evidence and confidence.
- Generate a Markdown triage note.

## Guardrails

The tool must not automatically declare an endpoint compromised or trigger containment. Severity and response actions require analyst review and corroborating evidence.

**Status:** Planned. No alert triage engine is implemented yet.
