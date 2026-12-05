# Testing, security and quality

## Automated checks
Script: evidence/run_tests.py (Playwright, Chromium, local server). First run on 2026-12-05 by the AI assistant: 13 checks passed, 1 failed (TODO placeholders still in the content). After the content was filled in, the same day: all 14 passed. Results: tests.csv. These runs do not cover the hosted site.
Script: evidence/run_tests.py (Playwright, Chromium, local server). First run on 2026-12-05 by the AI assistant: 13 checks passed, 1 failed (TODO placeholders still in the content). After the content was filled in, the same day: all 14 passed. Results: tests.csv. These runs do not cover the hosted site.

## Manual user testing

## Defects and corrections

## HTTPS, input validation, secrets, authentication, failure handling, backup
- HTTPS: external links use https; the certificate on the hosted site is still to be checked.
- Input validation: the site has no inputs or forms. An unknown saved language falls back to English.
- Secrets: none are needed by the code.
- Authentication: not used.
- Failure handling: works when localStorage is blocked (guarded in code, not tested); without JavaScript the English text and all links remain.
- Backup: Git history in the public repository.
- HTTPS: external links use https; the certificate on the hosted site is still to be checked.
- Input validation: the site has no inputs or forms. An unknown saved language falls back to English.
- Secrets: none are needed by the code.
- Authentication: not used.
- Failure handling: works when localStorage is blocked (guarded in code, not tested); without JavaScript the English text and all links remain.
- Backup: Git history in the public repository.

