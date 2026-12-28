# Travel Planner — Testing Portfolio

This folder contains defect reports, test cases, and the screenshots available for the Travel Planner project.

## Files

- `BUG_REPORTS.md` — defect descriptions, reproduction steps, expected/actual results, severity, and verification limitations.
- `TEST_CASES.md` — original test cases and initial-run outcomes, plus the additional T-13 case for the missing one-day-trip error message.
- `BUG-02_login_404.png` — login redirect 404 evidence.
- `BUG-03_stats_error.png` — statistics page `NoReverseMatch` evidence.
- `BUG-04_one_day.png` — one-day trip form state.
- `BUG-07_duplicate_email.png` — uppercase email OTP screen.

## Important verification note

The original execution notes attribute the first test run and subsequent headless Chromium checks to an AI assistant. The original “My browser retest” cells were blank. These documents therefore do not claim that the repository owner independently executed those tests.

Before using this work as personal interview evidence, independently reproduce the relevant defects and update the retest fields with your own execution details and screenshots.

## Suggested repository location

Place this folder in the Travel Planner repository as:

`testing/`

The resulting paths will look like:

```text
Travel-Itinerary-Planner/
└── testing/
    ├── README.md
    ├── BUG_REPORTS.md
    ├── TEST_CASES.md
    ├── BUG-02_login_404.png
    ├── BUG-03_stats_error.png
    ├── BUG-04_one_day.png
    └── BUG-07_duplicate_email.png
```
