# IOC Enrichment

## Goal

Create an extensible Python workflow to enrich IP addresses, domains, URLs and file hashes using approved threat-intelligence sources.

## Planned Workflow

1. Validate and normalize the indicator.
2. Identify its type.
3. Query an approved source when configured.
4. Record the source, lookup time and returned context.
5. Apply rate limits and handle errors.
6. Produce a reviewable JSON or CSV result.

## Requirements

- API keys are supplied through environment variables.
- Never commit secrets or private investigation data.
- Cache results where appropriate and respect service terms and quotas.
- Treat enrichment as supporting context, not a standalone verdict.

**Status:** Planned. No API client or enrichment results are implemented yet.
