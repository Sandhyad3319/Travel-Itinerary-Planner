# Travel Planner — Defect Reports

## Test execution and verification notes

- **Initial test run:** 28 Dec 2026, commit `3bc06d7`.
- **Initial test method:** Django test client, temporary database, test email backend, and no OpenAI API key.
- **Fresh-install check:** `S-01` was run before the two missing packages were installed manually. The initial installation therefore remains a recorded failure.
- **Browser checks:** The original notes report that BUG-02 through BUG-08 were subsequently reproduced in headless Chromium by an AI assistant, with external assets blocked.
- **Owner verification:** The original test-case table's “My browser retest” column was blank. These documents therefore do **not** claim that the repository owner independently reproduced the defects.
- **BUG-10:** Added as a separate reported browser observation after the initial 38-case run. The original execution notes do not identify who reproduced it or provide a distinct post-submission screenshot. Its owner-verification status remains pending.

**Important:** “Open” means the defect has not been recorded as fixed. It does not mean the defect has not been observed.

### Severity definitions

- **High:** Blocks a main feature or prevents setup.
- **Medium:** Produces incorrect behaviour, data, or user feedback.

---

## BUG-01: Fresh install cannot start

- **Severity:** High
- **Status:** Open
- **Related test:** S-01
- **Verification:** Initial setup test failure

**Steps to reproduce**
1. Create a new virtual environment.
2. Run `pip install -r requirements.txt`.
3. Run `python manage.py check`.

**Expected result:** Django's system check completes successfully.

**Actual result:** `ModuleNotFoundError` for `speech_recognition`. The initial review also found that `pyttsx3` was not listed in the requirements file.

**Evidence:** No screenshot included in this package.

## BUG-02: Login redirect leads to a missing page

- **Severity:** High
- **Status:** Open
- **Related test:** A-01
- **Verification:** Reported as reproduced in headless Chromium by the AI assistant; owner retest pending.
- **Evidence:** `BUG-02_login_404.png`

**Steps to reproduce**
1. Log out.
2. Open `/planner/create-itinerary/`.

**Expected result:** The user is redirected to a working login page.

**Actual result:** The redirect points to `/planner/login/`, which returns 404. The login route shown in the URL configuration is `/login/`.

**Evidence note:** The screenshot visibly shows the 404 response, requested `/planner/login/` URL, and the `/login/` route in the URL patterns.

## BUG-03: Statistics page crashes

- **Severity:** High
- **Status:** Open
- **Related test:** P-03
- **Verification:** Reported as reproduced in headless Chromium by the AI assistant; owner retest pending.
- **Evidence:** `BUG-03_stats_error.png`

**Steps to reproduce**
1. Log in with at least one itinerary.
2. Open `/planner/stats/`.

**Expected result:** The statistics page loads.

**Actual result:** Django raises `NoReverseMatch` because the `quick_start` URL name cannot be reversed.

**Evidence note:** The screenshot shows the `NoReverseMatch` exception for `quick_start` on `/planner/stats/`.

## BUG-04: One-day trip is rejected

- **Severity:** Medium
- **Status:** Open
- **Related test:** T-02
- **Verification:** Reported as reproduced in headless Chromium by the AI assistant; owner retest pending.
- **Evidence:** `BUG-04_one_day.png`

**Steps to reproduce**
1. Open the itinerary creation form.
2. Enter the same date as the start date and end date.
3. Submit the form.

**Expected result:** A trip with the same start and end date is accepted as a one-day trip.

**Actual result:** The application rejects the trip with a message indicating that the trip must be at least one day.

**Evidence note:** The screenshot shows identical start and end dates and a displayed duration of 0 days. It does not clearly show the submitted response or rejection message, so capture a fresh screenshot after submission when independently retesting.

## BUG-05: 31-day trip is accepted

- **Severity:** Medium
- **Status:** Open
- **Related test:** T-05
- **Verification:** Reported as reproduced in headless Chromium by the AI assistant; owner retest pending.
- **Evidence:** No screenshot included.

**Steps to reproduce**
1. Open the itinerary creation form.
2. Set the end date to 30 days after the start date (31 calendar dates when counting both endpoints).
3. Submit the form.

**Expected result:** The application rejects the trip because the stated maximum is 30 days.

**Actual result:** A 31-day itinerary is created.

## BUG-06: Server accepts invalid traveler counts

- **Severity:** Medium
- **Status:** Open
- **Related tests:** T-08 to T-11
- **Verification:** Reported as reproduced in headless Chromium by the AI assistant; owner retest pending.
- **Evidence:** No screenshot included.

**Steps to reproduce**
1. Open the itinerary creation form.
2. Use browser developer tools to remove the number field's client-side `min`/`max` restrictions.
3. Submit invalid values such as 0, -1, or 1000 travelers, or -1 children.

**Expected result:** The server validates the submitted values and rejects values outside the allowed range.

**Actual result:** The itinerary is created with invalid traveler or children counts.

## BUG-07: Duplicate email allowed with different capitalisation

- **Severity:** Medium
- **Status:** Open
- **Related test:** R-03
- **Verification:** Reported as reproduced in headless Chromium by the AI assistant; owner retest pending.
- **Evidence:** `BUG-07_duplicate_email.png`

**Steps to reproduce**
1. Register an account using an email address such as `qa@x.com`.
2. Start a second registration using the same address with different capitalisation, such as `QA@X.COM`.

**Expected result:** The second registration is rejected as a duplicate email address.

**Actual result:** An OTP is sent to the capitalised address and registration continues.

**Evidence note:** The screenshot shows an OTP being sent to `QA@X.COM`. By itself, it does not prove that the same address was already registered in lowercase; retain the first-registration step or capture both steps during an owner retest.

## BUG-08: Duplicated itinerary loses details

- **Severity:** Medium
- **Status:** Open
- **Related test:** D-01
- **Verification:** Reported as reproduced in headless Chromium by the AI assistant; owner retest pending.
- **Evidence:** No screenshot included.

**Steps to reproduce**
1. Create an itinerary with two children and at least one food preference.
2. Use the duplicate itinerary action.
3. Open the copied itinerary and inspect its details.

**Expected result:** The duplicated itinerary retains the original child count and preferences.

**Actual result:** The copied itinerary has zero children and empty preferences.

## BUG-09: OpenAI generation can never succeed with the recorded SDK call

- **Severity:** High
- **Status:** Open
- **Verification:** Code-reading finding; not recorded as a live API test.
- **Evidence:** No screenshot included.

**Steps to reproduce**
1. Install the recorded dependency version `openai==1.3.0`.
2. Invoke the `openai.ChatCompletion.create` call used in `planner/ai_engine.py`.

**Expected result:** The application makes a valid request to OpenAI.

**Actual result:** The call raises `APIRemovedInV1`. The reviewed application code catches the exception and returns a fallback itinerary.

**Verification limitation:** The failure was identified from the SDK/API call and code path. No successful or failed live OpenAI request is claimed.

## BUG-10: Rejected one-day trip shows no error message

- **Severity:** Medium
- **Status:** Open
- **Related test:** Additional case T-13 (not part of the original 38-case run)
- **Verification:** Reported as an additional finding; independent owner retest and distinct post-submit evidence pending.
- **Evidence:** No dedicated screenshot. `BUG-04_one_day.png` is related context only.

**Steps to reproduce**
1. Open the itinerary creation form.
2. Set the start date and end date to the same day.
3. Submit the form.
4. Inspect the page for validation feedback.

**Expected result:** The application displays a clear message explaining why the trip was rejected.

**Actual result:** The form reappears without a visible error message, according to the additional finding supplied with this report.

**Relationship to BUG-04:** BUG-04 concerns the incorrect rejection of a valid one-day trip. BUG-10 concerns the missing user-facing error message when that submission is rejected. They are separate behaviours and should be tracked separately.

---

## Additional observations (not confirmed defects)

- **O-05 — OTP attempts:** The notes report that after 21 or more incorrect OTP attempts, a subsequent correct OTP still allowed account creation. This suggests that an attempt limit may be missing; confirm the expected security requirement before classifying it as a defect.
- **T-07 — Past travel dates:** Dates in 2020 were accepted. The notes state that no written requirement was available, so this remains an observation.
- **Activity preferences and AI generation:** Code-reading observation only: activity preferences appear to be saved but not sent to the AI generator. This has not been recorded as a live functional test.
