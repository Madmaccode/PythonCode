# Threat Intelligence Utilities

## Goal

Build small Python tools that help analysts normalize and review threat intelligence indicators.

## Planned Features

- Validate and normalize IP addresses, domains and file hashes.
- Deduplicate indicators.
- Parse IOC lists from CSV and JSON.
- Add source, observation time and confidence fields.
- Prepare indicators for manual review or approved enrichment.

## Safety and Quality

- Do not treat an indicator match as proof of compromise.
- Record source and timestamp for intelligence data.
- Avoid uploading private files or sensitive telemetry to public services.
- Keep API credentials in environment variables, never in source code.

**Status:** Planned. No live threat-intelligence integration is implemented yet.
