# Travel Planner — Test Cases

## Execution and scope

- **Initial run:** 28 Dec 2026, commit `3bc06d7`.
- **Initial method:** Django test client, temporary database, test email backend, and no OpenAI API key.
- **Fresh install:** S-01 was run before two missing packages were installed manually.
- **Browser checks:** The source notes report that BUG-02 through BUG-08 were reproduced in headless Chromium by an AI assistant, with external assets blocked.
- **Owner retest:** The original “My browser retest” cells were blank. No case is marked as independently verified by the repository owner in this document.
- **Additional finding:** T-13 records BUG-10 separately. It was added after the original 38-case run and is not included in the original totals.

**Original run totals:** 38 cases — 25 passed, 11 failed, 2 observations. These totals describe the original test run only; they do not include the additional T-13 finding.

**Status meanings:** Pass = matched the expected result in the initial run; Fail = did not match; Observation = behaviour needs a written requirement or further confirmation.

---

## Setup

| ID | Test / input | Expected | Actual (initial run) | Status | Evidence / owner retest |
|---|---|---|---|---|---|
| S-01 | `pip install -r requirements.txt`, then `python manage.py check` in a fresh environment | Project starts and check passes | `ModuleNotFoundError: speech_recognition`; `pyttsx3` also reported as unlisted | Fail | No screenshot; owner retest not recorded |

## Registration

| ID | Test / input | Expected | Actual (initial run) | Status | Evidence / owner retest |
|---|---|---|---|---|---|
| R-01 | Valid details | OTP page opens; account is not yet created | As expected | Pass | No screenshot; owner retest not recorded |
| R-02 | Email already registered | Registration is rejected | Rejected | Pass | No screenshot; owner retest not recorded |
| R-03 | Same email with different capitalisation (`U1@X.COM`) | Duplicate is rejected | Accepted; OTP sent | Fail | `BUG-07_duplicate_email.png` shows OTP sent to uppercase address; first registration must also be evidenced |
| R-04 | Invalid email `bad-email` | Registration is rejected | Rejected | Pass | No screenshot; owner retest not recorded |
| R-05 | Weak password `12345` | Registration is rejected | Rejected | Pass | No screenshot; owner retest not recorded |

## OTP

| ID | Test / input | Expected | Actual (initial run) | Status | Evidence / owner retest |
|---|---|---|---|---|---|
| O-01 | 5-digit OTP | Rejected | Rejected | Pass | No screenshot; owner retest not recorded |
| O-02 | 7-digit OTP | Rejected | Rejected | Pass | No screenshot; owner retest not recorded |
| O-03 | Alphabetic OTP | Rejected | Rejected | Pass | No screenshot; owner retest not recorded |
| O-04 | Incorrect 6-digit OTP | Rejected; no account created | Rejected; no account created | Pass | No screenshot; owner retest not recorded |
| O-05 | 21+ incorrect attempts, then correct OTP | Attempts should be limited (requirement to confirm) | Account created | Observation | Confirm the intended attempt-limit requirement |
| O-06 | OTP is 11 minutes old | Rejected | Redirected to registration; no account created | Pass | No screenshot; owner retest not recorded |
| O-07 | Use old OTP after resending | Old OTP is rejected | Rejected | Pass | No screenshot; owner retest not recorded |

## Login and access

| ID | Test / input | Expected | Actual (initial run) | Status | Evidence / owner retest |
|---|---|---|---|---|---|
| L-01 | Valid username and password | User is logged in | Logged in | Pass | No screenshot; owner retest not recorded |
| L-02 | Valid email and password | User is logged in | Logged in | Pass | No screenshot; owner retest not recorded |
| L-03 | Incorrect password | User is not logged in | Not logged in | Pass | No screenshot; owner retest not recorded |
| L-04 | Empty login fields | User is not logged in | Not logged in | Pass | No screenshot; owner retest not recorded |
| A-01 | Open create-itinerary while logged out | Redirect to a working login page | Redirects to `/planner/login/`, which returns 404 | Fail | `BUG-02_login_404.png`; owner retest not recorded |
| A-02 | View another user's itinerary | Access is blocked | 404 | Pass | No screenshot; owner retest not recorded |
| A-03 | Delete another user's itinerary | Deletion is blocked; record remains | 404; record kept | Pass | No screenshot; owner retest not recorded |

## Create itinerary

| ID | Test / input | Expected | Actual (initial run) | Status | Evidence / owner retest |
|---|---|---|---|---|---|
| T-01 | 3-day trip | Created with 3 days | As expected | Pass | No screenshot; owner retest not recorded |
| T-02 | Same start and end date | Accepted as a 1-day trip | Rejected: must be at least 1 day | Fail | `BUG-04_one_day.png` shows same dates and 0-day summary; post-submit response not clearly captured |
| T-03 | End date before start date | Rejected | Rejected | Pass | No screenshot; owner retest not recorded |
| T-04 | 30 calendar dates, counting both endpoints | Accepted | Accepted | Pass | No screenshot; owner retest not recorded |
| T-05 | 31 calendar dates, counting both endpoints | Rejected (30-day maximum) | Accepted with 31 days | Fail | No screenshot; owner retest not recorded |
| T-06 | 32 calendar dates | Rejected | Rejected | Pass | No screenshot; owner retest not recorded |
| T-07 | Dates in 2020 | No written rule available | Accepted | Observation | Confirm intended past-date requirement |
| T-08 | Travelers = 0 | Rejected (form minimum 1) | Accepted by server | Fail | No screenshot; owner retest not recorded |
| T-09 | Travelers = -1 | Rejected | Accepted by server | Fail | No screenshot; owner retest not recorded |
| T-10 | Travelers = 1000 | Rejected (form maximum 20) | Accepted by server | Fail | No screenshot; owner retest not recorded |
| T-11 | Children = -1 | Rejected (form minimum 0) | Accepted by server | Fail | No screenshot; owner retest not recorded |
| T-12 | Empty destination | Rejected | Rejected | Pass | No screenshot; owner retest not recorded |
| T-13 | Same start and end date; inspect feedback after submission | A clear validation message explains the rejection | Additional finding reports that the form reappears without a visible message | Reported separately; not in original totals | No dedicated post-submit screenshot; owner retest pending |

## Pages and actions

| ID | Test / input | Expected | Actual (initial run) | Status | Evidence / owner retest |
|---|---|---|---|---|---|
| P-01 | Open itinerary list | Page loads | HTTP 200 | Pass | No screenshot; owner retest not recorded |
| P-02 | Open itinerary detail | Page loads | HTTP 200 | Pass | No screenshot; owner retest not recorded |
| P-03 | Open statistics page | Page loads | HTTP 500: `NoReverseMatch` for `quick_start` | Fail | `BUG-03_stats_error.png`; owner retest not recorded |
| P-04 | Search for Goa | Search page loads | HTTP 200; results not checked | Pass | Result correctness was not tested |
| P-05 | Open voice assistant page | Page loads | HTTP 200; voice function not tested | Pass | Voice behaviour was not tested |
| D-01 | Duplicate a trip with 2 children and a food preference | All details are copied | Copy has 0 children and no preferences | Fail | No screenshot; owner retest not recorded |

---

## Evidence files included

- `BUG-02_login_404.png` — Django 404 page for the login redirect.
- `BUG-03_stats_error.png` — Django `NoReverseMatch` error on the statistics page.
- `BUG-04_one_day.png` — itinerary form showing identical start/end dates and a 0-day summary; does not clearly show the post-submit error state.
- `BUG-07_duplicate_email.png` — OTP screen showing the uppercase email address; does not independently show the earlier lowercase registration.

## Retest checklist for the repository owner

Before describing these as personally reproduced in an application or interview, independently retest at least:

1. **A-01 / BUG-02:** Log out, open the create-itinerary URL, and record the redirect and final response.
2. **P-03 / BUG-03:** Log in, open the statistics page, and record the error.
3. **T-02 / BUG-04:** Submit a one-day trip and capture the result.
4. **T-13 / BUG-10:** Capture the same submission's missing-feedback state separately if it is reproducible.
5. Retest the remaining reported defects before claiming personal verification of them.

When a retest is completed, fill in the evidence and owner-retest information with the actual date, environment, result, and screenshot filename. Do not change a result to Pass or “owner verified” without running it.
