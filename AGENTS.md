# Agent instructions

## Scope
Static trilingual (kk, ru, en) personal website in src/. No framework, build step, backend or login.

## Commands
- Run locally: python -m http.server 8000 -d src
- Automated tests: python docs/evidence/run_tests.py (needs Playwright with Chromium)

## Conventions
- All visible text goes in src/js/i18n.js with the same key in every language.
- Keep data-testid and data-section attributes.
- Relative paths for local assets, https for external links, UTF-8 everywhere.
- Do not invent facts about the author.

## Acceptance criteria
AC-01 to AC-06 in docs/requirements.csv.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
