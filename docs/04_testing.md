# Testing, security and quality

## Automated checks
Script: evidence/run_tests.py (Playwright, Chromium, local server). First run on 2026-12-05 by the AI assistant: 13 checks passed, 1 failed (TODO placeholders still in the content). After the content was filled in, the same day: all 14 passed. Later on 2026-12-05 the script was extended with cases not covered before (external resources, metadata, fallbacks, no JavaScript, keyboard, 320 px): all 28 checks passed locally. No defects found by these checks. Results: tests.csv. These runs do not cover the hosted site.

## Manual user testing

## Defects and corrections
- Hosted site showed old content (TODO): see ai/exchange-04.md.
- Review findings R-01, R-02, R-03, R-05 and R-07 were fixed (R-04 in the test script); see 05_ai_review.md. After the fixes all 33 local checks passed.

## HTTPS, input validation, secrets, authentication, failure handling, backup
- HTTPS: external links use https; the certificate on the hosted site is still to be checked.
- Input validation: the site has no inputs or forms. An unknown saved language falls back to English.
- Secrets: none are needed by the code.
- Authentication: not used.
- Failure handling: works when localStorage is blocked (tested locally); without JavaScript the English text and all links remain.
- Backup: Git history in the public repository.

