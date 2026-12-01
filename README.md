# PythonCode | Python Automation and SOC Tooling

A portfolio repository for Python development, practical automation and defensive security tooling.

The repository starts with a legacy Selenium web-automation script and will grow into a collection of small, documented Python projects that support SOC Analyst workflows.

## Repository Structure

```text
PythonCode/
├── README.md
├── .gitignore
├── automation/
│   └── web-automation/
│       └── usps-address-lookup/
│           ├── automation.py
│           └── README.md
├── soc/
│   ├── log-analysis/
│   │   └── README.md
│   ├── windows-event-analysis/
│   │   └── README.md
│   ├── threat-intelligence/
│   │   └── README.md
│   ├── ioc-enrichment/
│   │   └── README.md
│   ├── alert-triage/
│   │   └── README.md
│   └── incident-reporting/
│       └── README.md
└── tests/
    └── README.md
```

## Projects

### Existing Python automation

**USPS Address Lookup Automation**

The original `automation.py` script reads address records from a local CSV file and uses Selenium to interact with the USPS ZIP Code Lookup page.

- Category: Web automation
- Main library: Selenium
- Input: Local CSV with `Company`, `Street`, `City`, `St` and `ZIPCode` columns
- Status: Legacy code preserved; Selenium API modernization and current website-selector validation are still required.

Do not commit real customer, employee or business address files. A local `Quiz.csv` file is excluded through `.gitignore`.

## Planned SOC Python Projects

| Project area | Planned capability | Status |
|---|---|---|
| Log analysis | Parse and summarize security log exports | Planned |
| Windows event analysis | Filter and correlate Windows event records | Planned |
| Threat intelligence | Normalize and validate indicators | Planned |
| IOC enrichment | Enrich IPs, domains and file hashes using approved sources | Planned |
| Alert triage | Structure alert context and investigation notes | Planned |
| Incident reporting | Generate consistent Markdown investigation reports | Planned |

These are roadmap areas, not completed tools. Each will be marked complete only after code, tests, example output and documentation are added.

## Development Standards

- Use Python 3 and descriptive `snake_case` names.
- Keep each project self-contained with its own README.
- Store dependencies in a project-specific requirements file when needed.
- Add unit tests for parsing, validation and analysis logic.
- Use environment variables for API keys and machine-specific settings.
- Never commit passwords, API keys, private logs, real address lists or other sensitive data.
- Label simulated data and example scenarios clearly.
- Treat automated security findings as leads for human validation, not proof of compromise.

## Getting Started

Start with the README inside the project you want to run. Each project will document its Python version, dependencies, input format, setup steps and limitations.

## Career Focus

This repository supports my 90-Day SOC Analyst learning journey by turning Python skills into practical defensive automation and investigation tools.
