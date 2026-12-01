# Windows Event Analysis

## Goal

Create Python helpers for reviewing authorized Windows Event Log exports.

## Planned Event Types

- 4624: Successful logon.
- 4625: Failed logon.
- 4672: Special privileges assigned.
- 4688: Process creation.
- 4104: PowerShell script block logging, when enabled.

## Planned Features

- Parse exported CSV or XML records.
- Normalize event fields and timestamps.
- Group authentication events by account and source.
- Identify repeated failures for analyst review.
- Correlate event sequences without automatically declaring compromise.

**Status:** Planned. Event parsing, test fixtures and sample output are not yet implemented.
