# USPS Address Lookup Automation

## Overview

This project preserves the original Selenium script that reads address rows from a local CSV file and enters them into the USPS ZIP Code Lookup page.

**Status:** Legacy script preserved. It has not been verified against the current USPS website and needs a Selenium API update before being treated as a ready-to-run tool.

## Input Format

The local CSV file is named `Quiz.csv` by the original script. It expects these column headers:

| Column | Purpose |
|---|---|
| `Company` | Company or organization |
| `Street` | Street address |
| `City` | City |
| `St` | State abbreviation |
| `ZIPCode` | ZIP code, if known |

Keep actual address records on your own machine. Do not upload real customer, employee or business address data to this public repository. The repository's `.gitignore` excludes `Quiz.csv`.

## Dependencies and Environment

The script uses Python's built-in `csv` and `time` modules and the external Selenium package. The original file also imported `requests`, although it did not use it.

The original script uses Selenium 3-style element lookup methods such as `find_element_by_xpath`. Those methods are not supported by Selenium 4. Before running it with a current Selenium installation, migrate to `selenium.webdriver.common.by.By` and explicit waits.

The ChromeDriver path must be configured for the local machine. Do not hard-code a personal Windows user-directory path in committed code. The current script uses the generic `chromedriver.exe` placeholder; configure the driver locally before execution.

## Current Limitations

- The XPath selectors may no longer match the live USPS page.
- Fixed sleep delays should be replaced with explicit waits.
- Input validation and useful error handling are not yet implemented.
- The script does not currently save a structured result file.
- Automated submissions must respect the website's terms, rate limits and permitted use.

## Planned Improvements

1. Migrate to Selenium 4 APIs.
2. Read rows as validated dictionaries rather than maintaining parallel lists.
3. Configure ChromeDriver without a machine-specific path.
4. Replace fixed sleeps with explicit waits.
5. Add safe error handling and browser cleanup.
6. Record results in a separate output CSV.
7. Add tests for CSV validation without making live website requests.

**Safety note:** Use only address data you are authorized to process. Do not commit real address lists, browser profiles, credentials or other personal information.
