# Sahha internship implementation plan

Last updated: 2026-11-05

Status values: `NOT STARTED`, `IN PROGRESS`, `BLOCKED`, `COMPLETE`

## 1. Working agreement

This is the living implementation tracker for Sahha Version 1.

It must be updated after every code, configuration, schema, infrastructure,
test, or material documentation change. An item is marked complete only after
its exit criteria are verified.

No application code was generated during the initial context and planning
task.

## 2. Progress dashboard

| Phase | Outcome | Status |
| --- | --- | --- |
| 0 | Context, scope, baseline audit, and living plan | COMPLETE |
| 1 | Repository, frontend migration, local infrastructure, and service foundation | IN PROGRESS |
| 2 | Authentication, active organisation, departments, memberships, and roles | COMPLETE |
| 3 | Administrative patient registry and duplicate detection | COMPLETE |
| 4 | Doctor availability, appointments, check-in, and real-time appointment notifications | COMPLETE |
| 5 | Consultations, diagnoses, medication, finalisation/corrections, and protected files | COMPLETE |
| 6 | Doctor messaging, referrals, selected-data sharing, revocation, and expiry | IN PROGRESS |
| 7 | Limited patient portal, audit completion, security hardening, and observability | IN PROGRESS |
| 8 | Full end-to-end verification, CI/CD foundation, and internship demonstration | IN PROGRESS |

Current phase: `Phase 8 — New patient onboarding release`

Current next task: manually deploy the latest feature/organisation-service
commit with deployToDemo=true, then verify the newly signed-in patient view.

2026-11-05 GitHub About completed through the user-authenticated Brave window:
saved the prepared project description, live HTTPS application URL and eight
technology/product topics. GitHub's API independently confirms the exact saved
values, and the repository About panel displays them. README, diagram and both
four-minute videos are already published. No application release is activated.

2026-11-05 repository showcase: refreshed the root README with the clinic
problem, five roles, patient journey, a Mermaid service architecture overview,
security boundaries, live app link and native development commands. Added the
finished four-minute English and French videos under docs/media, with a genuine
preview and docs/DEMO.md chapter guide. Verified unchanged export SHA-256 values,
240-second H.264/1080p/25-fps metadata and GitHub-uploaded blob identities. The
About description, homepage and topics are now saved and independently verified.
This publication preserves the onboarding correction and does not deploy it.

Showcase publication verified at 8b657b47b7c8627e7d58af905a48b30de524b9da
(content commit 304979e749ab97a8a80070047de1d574dfbf80b4). Both branch updates
were checked fast-forwards. The rendered GitHub README and 1280x720 preview
load; both direct MP4 downloads return HTTP 200 with the exact original sizes.
Twenty-two initial relative documentation/media links resolved; video links
were then changed to direct downloads after observing GitHub's binary-preview
limit. The private local publication receipt is under
infrastructure/.state/showcase/publication-2026-11-05.json. Repository About
is now verified saved through authenticated Brave.

2026-11-05 SMTP installation is confirmed by the operator receipt:
MAIL_INSTALLED_AUTH_READY, encrypted SMTP TLS/login PASS, previous cloud mail
configuration absent, Auth alone restarted and passed readiness. The normal
verification-resend request was accepted. A later user report quotes the
protected Patient Service account-link-not-found response; the remaining issue
is the patient portal's treatment of an account without a clinic record.
Public Auth CSRF was independently rechecked at 01:27:33 UTC and returned 200.
Receipt: infrastructure/.state/cloud-mail/mail-2026-11-05T01-26-25-110Z.json.
No email address or verification token is copied into project evidence.

The GET my-registrations contract returns a precise 404 problem for a missing
account link. The deployed overview presents that normal new-account condition
as an error. The tested frontend correction maps only this exact GET response
to an empty list and provides a clear clinic-registration starting message.
Unrelated failures and explicit link requests still fail;
no patient record is auto-created, matched by guesswork or made accessible.

The correction is published as 7c37fc92044a214820f09cda0807caaed51dcd50 on
feature/organisation-service. The GitHub update advanced exactly one commit
without force, after checking all four original frontend blobs against the
deployment branch. Exactly six paths changed: the adapter and workspace with
their tests, the remote plan and docs/PATIENT_ACCOUNT_ONBOARDING.md. Local
unrelated edits are preserved. Twenty-seven tests across the adapter,
workspace, patient appointments and notification entry points passed; the
TypeScript/Vite production build passed. The live frontend has not changed.
The existing pipeline requires a manual run with deployToDemo enabled. The
agent's Azure browser is at sign-in; the user has been given exact run options.

2026-11-05 constrained SMTP repair is ready for the user's PowerShell:
`node scripts/sahha-cloud-mail.mjs install` securely reads existing local mail
settings, checks Brevo TLS/login on the fixed VM, and then enables only Auth's
private mail properties. It preserves all source credentials, other runtime
files and existing unit/release definitions; Auth alone restarts. Atomic file
recovery covers operator helpers and private settings, including failures after
a file replacement. Runtime provisioning retains only the reviewed canonical
Auth mail fields, so later checks remain valid. Updated the two companion
source pins without changing generated unit definitions.

The operator prompts locally for the pending account email after installation,
then requests one normal verification resend with fresh CSRF. Separate `resend`
mode is available. It never creates another account, bypasses verification,
prints secrets or automatically retries email requests. The current register
success UI has no resend button; repeating a duplicate registration is not a
reliable recovery mechanism. No frontend change or app release was deployed.

Validation: 96 Python checks completed without failure/error (one existing
Linux-root FD probe skipped on Windows), five Node checks passed, Python/Node
syntax checks passed, and the actual local mail file maps to twelve reviewed
properties with the public HTTPS origin. Instructions and boundaries are in
docs/AZURE_REGISTRATION_RECOVERY.md. The user subsequently ran SMTP preflight
and installation successfully, as recorded above. The receipt does not prove
inbox delivery; the agent did not bypass its blocked SSH connection. The earlier
503 remains unexplained despite currently successful Auth/API probes.

2026-11-05 public signup diagnosis in progress:
the user reports a temporary-service error during signup and no verification
email. Live HTTPS registration page loads; Auth CSRF returns 200 repeatedly;
an empty registration receives the expected 400 validation response. One new
synthetic .test patient signup was accepted with HTTP 202 (request
84e00791-e8a2-4fc1-b7a1-1eafbd4254e8); this does not prove email delivery.
The earlier 503 was not reproduced, and its cause remains unknown. Direct SSH
from this session is blocked before authentication. Requested a user-run,
read-only VM state report. Existing local SMTP configuration is enabled and all
required fields are populated; values were not printed. Earlier deployment
records show cloud SMTP absent. Preparing a constrained, credential-preserving
mail deployment and SMTP preflight rather than disabling email verification.

2026-11-05 slower application videos delivered:
the user reports that the presentation is complete and requests slower playback
for clearer viewing. Created separate English and French copies at half speed
in C:\Users\LENOVO\Desktop\Sahha-Presentations\Slower-Videos:
Sahha-Demo-EN-Half-Speed.mp4 and Sahha-Demo-FR-Half-Speed.mp4.
Both are exactly 240 seconds, H.264, 1920x1080 and 25 fps. Full FFmpeg decoding
passed for both outputs; checksums confirm that both original two-minute videos
remain unchanged. The local half-speed-validation.json records input/output
hashes, duration and verification. No presentation or archive was regenerated;
the user's completed presentation was not edited. Choosing this version adds
two minutes of playback relative to its original clip; final talk timing depends
on the user's completed presentation. No cloud access or VM operation occurred.

2026-11-04 revised university decks delivered in both languages:
Sahha-University-EN-FR.zip and the University-Final folder under
C:\Users\LENOVO\Desktop\Sahha-Presentations replace the previous speaking deck.
Each language has one continuous sequence of 25 visible slides, with the
thank-you slide last and no hidden appendices. All 18 content requirements from
the two university screenshots are mapped in university-revision/validation.json.
Introduction, context, needs, technological justification, architecture/design,
implementation/demo and conclusion retain the university order. The revised
context develops the actual startup assignment, patient-coordination problem,
prototype critique, solution and incremental method. Slides 11–16 contain two
use-case diagrams, application architecture, Azure deployment, a domain model
and a sharing/revocation sequence. Slides 17–20 retain genuine screenshots.

Audience text and speaker notes describe implemented behavior without draft
progress/validation wording or blanket unverified production guarantees. Two
new 120-second EN/FR edits include patient self-service; the source scan chapter
is outside this speaking edit. Consultation/message panel crops focus on the
actual corresponding content; original screenshots, footage, receipts and
technical limitations remain unchanged in the evidence archive. No cloud
service, access rule, record or credential changed during this revision.

Validation: both languages rendered at 2560x1440; all 50 slides fit the SVG
canvas, each PDF has 25 pages, navigation ends at the closing, and PowerPoint
ZIP/XML/internal relationships/image hashes/relative MP4 links pass. Both new
MP4s fully decode; every edited segment has visible caption glyphs. Chrome
opened both delivered HTML decks and played their slide-21 120-second 1080p
clips from the relative media folder. Archive integrity passes. Allocated talk
time is 570 seconds including video, with 30 seconds to the university limit;
this is a speaking budget, not a measured rehearsal. Native PowerPoint was not
exercised by this builder. PDF/browser copies are included alongside PPTX.

2026-11-04 presentation revision requested: preserve genuine screenshots and
the approved ivory/teal visual language. Follow both university screenshots in
order: introduction; project context; needs; technologies and justification;
architecture/design; implementation/demo; results, skills and perspectives.
Remove draft progress/validation statements from audience slides and notes.
Describe implemented application behavior in the present tense without inventing
scan results, clinical access or measured production guarantees. Keep technical
capture limitations in the project evidence, outside the speaking deck. Replace
the weak use-case/support slides with readable use-case, architecture, deployment,
domain and sequence diagrams in the main sequence. Preserve previous exports.

2026-11-04 final capture and presentation delivery verified:
FULL-WALKTHROUGH-C5LgAt and ROLE-SETUP-QTrfj4 complete the media objective:
all five V1 user types and all eight chapters have genuine deployed footage.
UC-01/02/03/05/06/07/08 are VERIFIED; UC-04 remains
OBSERVED_WITH_LIMITATION (stored file, scan PENDING, download blocked).
Retained chapters preserve original timestamps. UC-03 verifies the saved
finalised source, its author/time and native disabled controls; no final record
was reopened. UC-08 recovers the existing REQUESTED booking and verifies its
owned registration scope; no duplicate appointment was created. The real inbox
returns six items, labelled INBOX_READ_ONLY rather than proof of live delivery.
UC-07 records actual protected-read denials: revoked recipient 404, unrelated
doctor 404 and receptionist clinical read 403.

Delivered English-With-Demo.pptx and Francais-With-Demo.pptx, each with 34 slides
(18 visible, 16 hidden evidence/appendix slides), genuine screenshots and linked
MP4s. The complete video is 223.72 seconds; the silent EN/FR captioned edits are
exactly 120 seconds each. Five role videos and eight chapter videos are included.
The 86-file Sahha-Demo-Presentations-C5LgAt.zip is under
C:\Users\LENOVO\Desktop\Sahha-Presentations\Requirements-Revision.
Extract the entire ZIP and retain its folders so the relative video links work.
Its SHA-256 is da83016b494a6cfc795a65b0de1851ba00c194f0afb901b930a4dff0155afc12.

Independent final checks passed: full FFmpeg decoding of all 16 delivered MP4s,
H.264/1920x1080/25-fps metadata, 52 step asset checksums, both decks' ZIP/XML,
slide counts and linked-video targets, plus delivery ZIP integrity, checksum and
private-filename/text-marker checks. Final receipt: walkthrough.json; local
post-export audit: delivery-validation.json in FULL-WALKTHROUGH-C5LgAt.
Native PowerPoint automation failed before opening either deck (COM
0x80070520), so native opening/playback and the timed rehearsal remain unverified.
Existing user presentations were preserved.

Visual review confirms the locked clinical record, selected diagnosis referral,
revoked grant, saved patient booking and readable EN/FR caption samples. It also
records UI limitations: the clinical-summary panel is unavailable, and the
messaging view retains a not-authorised banner while both actual messages are
rendered. Their underlying causes were not established by this capture; no
error panel was erased or replaced. The existing availability update conflict
is not claimed fixed. Media completion does not mark all Phase 6/7/8 product,
hardening, scan/download or real-time delivery exit criteria complete.

Earlier checkpoint — all five roles filmed; three chapters captured; two recorder checks fail:
reviewed FULL-WALKTHROUGH-wObzt6 and ROLE-SETUP-ceMKuq. UC-01 is reused with
original timestamps. UC-02 is VERIFIED through all six availability, registration,
booking, confirmation and check-in actions: Doctor A's exact existing schedule
was retained, and Doctor B published through the real UI. UC-04 is
OBSERVED_WITH_LIMITATION: private file stored, scan PENDING, download unavailable.
All five role types have real footage, but this is not the complete walkthrough;
UC-03/UC-08 fail recorder assertions and UC-05/06/07 never start. The combined
120.36-second partial video is not an EN/FR presentation edit.

The clinical action received FINALIZED, and the later file-capture screenshot
visibly shows Final clinical record and Signed source locked. The recorder used
fieldset.isDisabled(), which installed Playwright reports false even for a
native disabled fieldset while its controls are disabled. The corrected check
verifies the scoped API record, final author/time and unique synthetic diagnosis,
then the actual fieldset.disabled flag and effective :disabled state of every
core form control. It rejects decorative locks and editable legend exceptions.
The retry reviews the retained finalised source; no record is reopened or
finalised again. The local finalised flag/diagnosis ID is saved only after these
checks pass. No application security gate was removed or weakened.

The patient booking action also reached its successful HTTP response, but its
privacy-limited PatientAppointmentResponse intentionally has no
patientRegistrationId field. The recorder incorrectly required that field.
Verification now checks the actual submitted command and returned projection,
then confirms the ID in the signed-in patient's registration-filtered own list.
The previous request may already be committed: a narrowly scoped recovery reads
the checksum-pinned wObzt6 receipt, its failed-step time window, and the owned
API list, excluding the original receptionist appointment. Exactly one matching
request is required; missing/ambiguous requests cause no new booking. Future UI
commands are observed and checkpointed privately, with IDs saved before later
verification. No request is intercepted, mocked or blindly repeated.

Validated ten new clinical/recovery checks (1140.1807 ms), including real Chrome
native fieldset semantics, scope/author denials, genuine patient projections,
ambiguous recovery refusal and tampered receipt refusal. Workflow syntax passes.
The actual prior receipt SHA-256
11a2c27193101af54d573ba5a3c16936dfd351cd7a616b1ceb64096ae5ca049d
passed the real read-only proof loader; no business API request was made by that
local check. Cloud clinical/booking revalidation remains pending the user retry.

Media review also notes the file-capture screenshot's patient-summary panel
displays an unavailable-state message. No HTTP status/cause was captured for
that panel, and full patient-history access is not claimed from this footage.
The original failed segments/receipts remain intact; they are not silently
promoted into verified chapters. Messaging, selected sharing, revocation and
the final patient inbox still require actual execution before presentation export.

2026-11-04 UC-01 verified; patient start works; availability update conflicts:
reviewed ROLE-SETUP-6v8eio and FULL-WALKTHROUGH-zwlCd2. All seven initial role
PNGs now show loaded content; the patient's supported account-linking start is
explicitly labelled AUTHENTICATED_ACCOUNT_LINKING_START with accountLinked false.
Auth retains eight identities/passwords, and clinic setup passes 30 idempotent
checks. UC-01 completes all three real platform/department/staff actions: its
assembled video is H.264 1920x1080/25 fps, 24 seconds, with retained hashes and
genuine screenshots. Reviewed all seven role images and the UC-01 result images.
The private recovery mechanism can reuse this verified chapter with its original
timestamps; no need to recreate the clinic or presentation department.

UC-02 now observes the actual frontend token retry, ending in HTTP 409 after
403 on PUT /api/v1/availability/me, request ID
12bbf643-0253-4088-92a5-23f6b4a0ed9a. This remains a failed update. Neither its
submitted/current version nor the backend constraint/exception cause was
captured, so do not diagnose a confirmed loading race or claim the API conflict
fixed. The page already withholds its h1 while the initial query is pending.

Availability capture now checks saved state first. Only the precise absent
availability response permits normal UI creation. An existing schedule must
match the expected organisation/doctor/membership, valid version, all seven
09:00-17:00 windows, zone, booking rules, location and empty break/time-off lists.
A match is reviewed in the actual form and re-read from the API without another
PUT, labelled RETAINED_PUBLISHED_CONFIGURATION. An absent schedule is published
through the UI and verified by a fresh scoped read, labelled PUBLISHED_THROUGH_UI.
Differences, scope/version changes and conflicts still fail; no schedule is
reset, changed to a different version, or overwritten automatically. This is
idempotent capture handling, not proof the underlying update conflict is fixed.

A real Chrome regression exposed another selector problem: wrapped select
labels include option text for getByLabel with exact true. Confirmed counts
were zero for that locator and one for the exact combobox accessible name.
Availability, booking, appointment-action and sharing-context dropdowns now use
that semantic selector. No application/frontend/backend deployment was changed.
All 16 availability/observer/Chrome checks pass (1500.7413 ms), including no
Publish click for a matching retained schedule, refusal of changed state and
the later workflow dropdown labels. Node workflow syntax passes. Cloud UC-02
through UC-08 verification and final media remain pending the requested retry.

2026-11-04 staff role homes render; patient capture starts too early:
reviewed ROLE-SETUP-Lj1iKF/demo-setup.json. Auth retains all eight identities
(zero created), one platform admin and unchanged credentials. The idempotent
clinic/staff setup passes 30 current checks; initial creation had six additional
invitation-acceptance checks. Visually reviewed all six new 1920x1080 role PNGs:
platform, organisation admin, reception, doctor A/B and the unrelated doctor now
show real loaded workspaces. They cover four V1 role types, not complete user
workflows. The patient view reports an error and no patient PNG is accepted.
This attempt stops before the full recorder callback; no new workflow video.

Source review identifies the ordering problem: PatientAccountService requires
an explicit account-to-record link to list registrations and otherwise returns
the precise patient-account-link-not-found HTTP 404. PatientWorkspacePage sends
that response through its error state; PatientAppointmentsPage already offers
the supported account-linking form for this precondition. The recorded generic
error did not include its HTTP status/body, so this is a source-derived diagnosis,
not an observed cloud 404 trace. No private file permission was changed for
diagnosis, and no record link or other cloud data was changed by this agent.

The recorder now checks that exact registration contract: only the specific
missing-link response (or an empty successful list) selects the existing
/patient/appointments starting page. Linked patients retain /patient/overview.
Saved identity/home expectations remain unchanged, and other failures still
stop capture. UC-08 uses the same precise precondition handling, performs the
normal UI link and then explicitly captures the actual linked overview. This
does not claim the application's pre-link overview error has been redeployed
or repaired. Unexpected visible role errors now save a separate ERROR PNG after
the password-form guard; these are diagnostics, never presentation evidence.

Also corrected a further source-contract mismatch: PatientPortal has no
/patient/notifications route. The final UC-08 step now opens the existing bell
dialog from the real overview and verifies the registration-scoped notification
API plus a rendered, error-free notification list. Empty inboxes are allowed
and labelled INBOX_READ_ONLY; no real-time delivery is inferred.

Validation: all five new patient helper/real-Chrome tests pass (1177.1861 ms),
including precise missing-link handling, refusal of unrelated/forbidden errors
and the real bell control. Five existing PatientAppointmentsPage and
PatientNotificationCenter UI tests pass; workflow/setup Node syntax checks pass.
Cloud patient/recording verification remains pending the requested user retry.

2026-11-04 clinic setup succeeds; first real walkthrough is partial:
reviewed ROLE-SETUP-B2hijT/demo-setup.json: eight Auth identities retained (zero
created), one platform admin, existing credentials unchanged, rollback preflight
passed, two clinics/departments and six staff memberships with 36 real setup
checks. Reviewed FULL-WALKTHROUGH-XL7520/walkthrough.json: one platform review
action recorded successfully (genuine eight-second H.264, 1920x1080, 25 fps)
and its screenshot visibly shows the selected active Tunis clinic and admin.
No complete use case, complete role workflow, or final presentation edit exists.

The initial seven role-home PNG files are not usable role evidence: visual
review/checksums establish six session-loading images and one empty organisation
shell. Retain the originals and record this review separately; recapture them.
The existing h1 wait could accept Preparing your workspace. Both role homes and
workflow navigation now require a non-loading h1, hidden session loader and no
visible busy/loading state before continuing.

UC-01 failed because [name="description"] matched the real textarea plus the
page's meta description in frontend/index.html. Named fields now select only
visible input/textarea/select controls, with department and patient creation
scoped to their actual named dialogs. UC-02's observer stopped on the first
availability HTTP 403 even though the real frontend HTTP client already refreshes
CSRF and retries one write. The new observer watches that existing retry's final
response, enforces origin/path/method and fails on a second 403 or missing retry.
It never issues another click/API write, weakens authorization or treats a
forbidden response as success. The previous availability attempt's final result
was not observed; cloud resolution remains pending the next run.

Validation: nine browser-action checks pass (1203.8033 ms total), including real
installed Chrome tests for metadata/hidden-field exclusion and loading/empty
workspace readiness, plus denied/missing retry handling and listener cleanup.
The existing frontend httpClient suite passes three tests for its actual bounded
CSRF retry contract. Node syntax checks pass for workflow/setup files. These
offline fixtures are not application/media evidence. Requested the same normal
PowerShell recorder command while indexing the retained partial run.

2026-11-04 native gate passes; Auth created, clinic setup receives HTTP 403:
the user's normal-PowerShell run passed the full local PostgreSQL safety suite
and stopped its disposable server. Reviewed ROLE-SETUP-0SVqPB/demo-setup.json:
the rollback preflight passed, eight synthetic accounts were created on release
b2-2455b5189399, existing credentials were unchanged and one platform admin is
present. The user's console verifies normal browser sign-in for all eight
identities. The first clinic-list read completed, then POST
/api/v1/platform/organisations returned HTTP 403. No role-home screenshots or
workflow recordings were produced; do not label this a completed walkthrough.

Corrected a stale-token risk in scripts/cloud/operator.mjs: the Playwright
browser and API client share cookies, but the helper previously retained a
CSRF token across browser-driven changes. It now obtains the current Auth CSRF
token before every programmatic mutation. Initial sign-in also leaves the
application page before retaining a token, avoiding remaining UI requests.
Authorization denials are still failures; no mutation is retried automatically.
Unexpected HTTP 403 diagnostics now include only a cookie/header equality
boolean and a validated request ID, never token/cookie values or raw bodies.
This is a concrete client correction, not proof of the cloud 403's exact cause;
the real clinic write must be retried to verify resolution. Existing passwords,
platform roles, backend authorization and CSRF protection are unchanged.
Verified four offline CloudClient regression tests pass (65.137 ms total) and
Node syntax checks pass. These local transport fixtures are not cloud/media
evidence. The actual setup receipt SHA-256 is
2f9c005363d2e0ec1fbf740641e640c7e7f7c034a477a642739bd657bd0de032.

2026-11-04 actual CLI browser access and setup-test fixture correction:
the user connected sahha-browser. Its first-class navigation, resize, screenshot
and page-evaluation tools successfully opened the deployed HTTPS login page in
isolated Chrome at 1920x1080. Visually reviewed the genuine MCP-access-login.png
under Cloud-Evidence/MCP-ACCESS-20261104; selected same-origin checks returned
Auth CSRF HTTP 200 and anonymous memberships HTTP 401. Empty password field,
no authentication or data changes. This verifies dedicated browser control in
the CLI, not general Windows desktop access or video recording.

Code review identified a definite invalid final fixture in the native account
test: status LOCKED was set without locked_until, violating the existing V4
ck_user_account_lock_state constraint. The fixture now sets a one-hour expiry
with that status, preserving the real schema and bootstrap refusal assertion.
The four process/input boundary tests pass (0.237 seconds). The full native SQL
suite still needs a user-side run; its previous inaccessible error log cannot
establish that this fixture was the only failure. No gate was removed, no cloud
accounts were created, and authenticated chapters remain pending. Requested
the existing full recorder command in normal PowerShell while browser access
and the public screenshot are available in this session.

2026-11-04 user reaffirmed terminal-only Codex CLI:
corrected the previous desktop-only recommendation. Current official Codex MCP
documentation and Microsoft's Playwright MCP README were searched and fetched;
both support adding a browser-control MCP server to Codex CLI. This supplies
browser navigation/click/form/screenshot tools, not general Windows desktop
mouse access. Local read-only checks confirm codex-cli 0.164.0, codex.cmd and
npx.cmd, and the actual mcp add command grammar. The .ps1 launcher is blocked by
the existing PowerShell execution policy; use the installed .cmd entry points
without changing that policy. No server/configuration was added by this agent.

Prepared normal-PowerShell setup guidance: prime Microsoft's package with
npx.cmd -y "@playwright/mcp@latest" --help, add sahha-browser using cmd.exe /d /c
npx.cmd with --browser chrome --isolated, then restart/resume Codex and inspect
/mcp. Fresh isolated Chrome avoids adopting personal browser state. Do not use
remote-debugging backchannels, change sandbox restrictions or claim a successful
connection until actual MCP tools and target access are verified. The native
transaction test failure remains unresolved; connecting a browser does not
make that check or the account/capture work pass. The desktop handoff remains
an optional alternative; the user's chosen route is now CLI MCP.

2026-11-04 native check advances, but an actual test failure remains:
the user's retry prints ownership-verified interrupted-cluster cleanup,
initialisation, start, rollback/retention verification and successful test-server
shutdown, then Local bootstrap transaction safety checks failed. The timeout is
resolved for that attempt; do not call the full test passed. Latest fixture is
OWNED-TEST-epc8hmk0 (around 00:37 local). Its failure/log files are not readable
by the current sandbox. No permissions were altered to read them. Private cloud
account files and authenticated capture folders remain absent, consistent with
the code failing before account/SSH work. The actual failed assertion/SQL command
is still unknown; do not guess a database fix or remove the test gate.

Added opt-in saved diagnostics only for the offline fake-database test command.
Future failures save stdout/stderr under ignored cloud-media/bootstrap-diagnostics
and print the path, enabling precise diagnosis without exposing credentials.
The option is not enabled for SSH, hashing or authenticated application work.
Verified with an actual failing local child process and saved diagnostic readback;
Node syntax passes. This is diagnostics improvement, not a fix for the unknown
transaction failure.

The user asked how to grant direct control in this session. Applied OpenAI Docs
and plugin discovery: official Computer Use/browser-extension setup pages were
searched and fetched, confirming the documented desktop setup: select Codex in
the ChatGPT Windows desktop app, install/enable Computer Use, enable its server
and skill, then use @Computer and grant the intended app access. Current tool
discovery still has no direct mouse/browser-control connection; catalog search
returned no matching local Computer Use integration (TinyFish is a separate
cloud browser, not local PC control). No plugin was installed or connection
claimed. Do not promise a desktop connection automatically reaches this running
CLI chat. Continue in the desktop project with CLOUD_CAPTURE_HANDOFF.md and
verify the actual tools/access there before claiming control or recording.

2026-11-04 user-run recorder timed out before any account or capture work:
the user supplied Local bootstrap transaction safety checks timed out and the
returned PowerShell prompt. The latest owned local test folder is
OWNED-TEST-x96bk1i8 (created around 00:26 local). No private account files,
ROLE-SETUP or FULL-WALKTHROUGH folder appeared; the code stops before credentials
or SSH when this check fails. Recording did not start. The sandbox cannot inspect
that user-owned test directory or CIM process metadata; no permissions were
changed and no PostgreSQL process was stopped by this agent.

Corrected Windows daemon-launch handling in test_azure_capture_accounts.py:
initdb/pg_ctl now receive DEVNULL input and regular log files for output, so
subprocess.run waits for the launcher rather than inherited server pipe handles.
Cleanup is registered before attempting server start, including failed-start
cases. Added a narrowly scoped recovery for the exact interrupted fixture above;
the user-run retry verifies the data path, PID, executable, command-line -D path
and process creation time before a graceful pg_ctl stop. It never selects an
arbitrary PostgreSQL process/listening port and does not delete data directories.
That recovery has not run yet because only normal user PowerShell can inspect
the user-owned process/directory here.

The operator now forwards only fixed CAPTURE_CHECK progress lines during the
local gate, making startup activity visible before browser recording. Four
boundary/regression checks pass, including a real background-child test proving
the launcher returns without waiting for the child's inherited output handles,
and rejection of unrelated/reused process identities. Node syntax passes. Full
native SQL lifecycle execution still needs the user-side retry; do not mark it
passed based on these process tests. Direct mouse/desktop control remains absent
from this session; the dedicated Chrome runner is the available automation path.

2026-11-04 user explicitly reaffirmed account creation and full workflow capture:
the user wants screenshots and screen video for every user type, showing the
whole V1 app and adding genuine media to both presentations. Prepared a single
Windows launch: node scripts/sahha-cloud-walkthrough.mjs record. It includes
the existing guarded account/clinic setup, then drives visible fresh Chrome
contexts for the five active V1 roles; no personal Windows/browser session is
adopted. Tool discovery still shows no connected PC/browser control connector.
Added Desktop/Start-Sahha-Recording.cmd as a one-click launcher for that exact
command, with the final console output left visible; it has not been launched.
The CLI's known network restriction remains in force, so the user must launch
the runner in normal PowerShell. No agent network retry/override was attempted.

Added cloud/recorder.mjs, workflows.mjs and assemble.mjs plus the main runner.
The eight chapters cover organisation/staff administration, availability,
patient duplicate checking/registration, booking/confirmation/check-in,
structured consultation/finalisation, private upload and actual scan state,
doctor messaging, explicit selected consent/scope/acceptance, revocation and
actual denied reads, and linked patient profile/search/booking/notifications.
Requests use the deployed Gateway; recorded forms/actions use the real app.
There are no mocked API responses, public file links, scanner bypasses or
invented delivery claims. Existing finalised records/grants are not reset.

The runner checkpoints screenshots/MP4s and observed results per action. Its
private recovery journal retains hashes/timestamps and can reuse verified prior
chapters after partial failure, without replaying irreversible clinical steps.
It produces five role videos, eight case videos, full footage and EN/FR silent
120-second captioned edits using the established presentation budget. Failed
cases remain failed/partial; a stored pending-scan file is explicitly recorded
as a limitation, not an authorised download or malware-scanning success.

Added add_cloud_capture_to_presentations.py: after eight recorded chapters it
creates new EN/FR copies from the compatible decks, replaces slides 13/14 with
real screenshots/bundled video links, adds eight hidden evidence slides, and
keeps the original decks/main talk timing. A ZIP includes relative video links,
actual role/case/full/edited videos, source segments, screenshots and receipts,
excluding all passwords/cookies/keys/private journals. Source namespaces are
preserved to avoid the previous PowerPoint repair risk. Microsoft primary
PackagePart.CreateRelationship documentation confirms external relative links
resolve against the package location; native PowerPoint playback is still a
separate unverified local check.

Validation: Node/Python syntax passed; the actual local recorder self-check
captured a real inline button click, produced decoded 1080p H.264, and joined
clips successfully (NOT-SAHHA-XtVvx3). A real FFmpeg test passed French caption
and two-second timing adjustment. Two ignored 34-slide fixture decks passed
ZIP/XML/internal relationship checks (NOT-SAHHA-39slpy6s). These clearly labelled
mechanism fixtures are not cloud screenshots/workflow acceptance. Native Auth
transaction tests still gate the user's run outside the sandbox. No cloud
account, authenticated capture or final presentation export has run yet; only
the prior public login capture and twelve-service state receipt are verified.
Updated the capture manifest/handoff with the full launch and expected outputs.

2026-11-03 active cloud release/services and empty account state verified:
read infrastructure/.state/cloud-media/state-checks/READ-ONLY-facsCG/cloud-state.json
from the user's successful command. It records b2-2455b5189399 as the active
root-owned release link, and all twelve application units active/running/enabled
at 2026-11-03T22:30:03.827Z. Auth contains zero accounts, zero active platform
admins and zero synthetic accounts; the PLATFORM_ADMIN definition is present.
No data was changed. Indexed the actual receipt/hash in the presentation
manifest and marked HTTPS origin/deployed release operations evidence verified;
authenticated use-case/recording completion is still pending.

Prepared scripts/sahha-cloud-demo.mjs plus cloud/operator.mjs,
cloud/HashCloudPasswords.java and azure_capture_accounts.py. The one user-run
prepare command first runs a disposable local PostgreSQL 18 transaction suite,
then creates/retains exactly eight synthetic Auth identities with random local
BCrypt-12 passwords and only one platform assignment. Plaintext passwords stay
in an ignored Windows-ACL-protected private file; SSH receives validated hashes
only. The named-VM operator rechecks the exact release and twelve active units,
runs the Auth-owned transaction with ROLLBACK first, then commits the same checked
work. Existing account/hash/status differences stop rather than reset. Eight
account bootstrap events and one platform event have metadata-only outbox intent.
No source credentials, signing keys, binaries, service definitions or lifecycle
settings are changed; no account/clinic has actually been created yet.

The prepared browser flow signs in through the real unrecorded login form,
provisions two synthetic clinics and intended administrators/departments/staff
invitations/profiles through Gateway APIs, checks role/context denials and
captures seven initial role-home PNGs spanning all five V1 role types. It keeps
separate contexts, never saves cookies/password-entry recordings, and leaves
all eight action/result video chapters pending. Auth fixture activation is not
proof of registration email delivery; SMTP is still unprovisioned.

Validation: Node/Python syntax, two Python identity/wrong-host boundary tests,
Node fixed-origin/path/credential checks and eight actual BCrypt-12 encode/check
operations passed. The real PostgreSQL lifecycle fixture could not initialise
inside this Windows sandbox (restricted-token 87/3 and parent-directory access);
no lifecycle assertions ran, and that check is not marked passed. The command
requires the user-side fixture to pass in ordinary PowerShell before contacting
the VM, then also requires the VM rollback preflight. No network-policy override,
remote execution or permission change was attempted by the agent. Updated the
capture handoff and empty credential template; execution remains with the user.

2026-11-03 user-run public login capture verified:
the user returned PUBLIC_LOGIN_ONLY_CAPTURED with the output folder
Desktop/Sahha-Presentations/Requirements-Revision/Cloud-Evidence/PUBLIC-LOGIN-pVjdUs.
Read its actual receipt and visually reviewed the genuine 1920x1080 login PNG.
The receipt confirms Auth CSRF HTTP 200, anonymous protected API HTTP 401 and
a four-second/100-frame/25-fps MP4 with successful decoding. Recorded hashes,
capture time and genuine media paths in the presentation manifest. This is one
public login screenshot/preview; authenticated role/use-case media remain zero.
The active release is still unverified. No private credentials were present in
the prepared cloud-media/private directory; no cloud account counts are known.

Added scripts/azure_capture_state.py and scripts/sahha-cloud-state.mjs for a
user-launched read-only SSH check using the existing key and verified host entry.
The fixed named-VM inspector reads the root-owned current release symlink,
twelve service states and Auth aggregate counts only. Its PostgreSQL query runs
as postgres in a read-only transaction with a statement timeout. No account,
credential, service or data mutation is performed, and no identities/passwords
are printed. Receipt output is confined to ignored cloud-media/state-checks.
No installer/upload or permission-policy change is needed. Node/Python syntax
checks passed; invoking the inspector locally correctly refused the wrong host
before accessing the VM. Remote execution/results remain pending with the user;
the agent did not retry denied network access. Updated the capture handoff.

2026-11-03 user confirmed Codex CLI; prepared a local capture route:
the prior desktop Computer Use setup instructions do not apply to this CLI
interface. Official OpenAI Browser documentation was searched/fetched and
confirms the built-in Browser belongs to the desktop experience. Playwright
scripts remain available here; the actual browser launch was already verified,
with network access to Sahha blocked only in the agent session's attempted visit.
Do not change sandbox/permission policies or claim direct Windows desktop control.

Added scripts/sahha-cloud-capture.mjs plus Start-SahhaCapture.ps1. The public
check uses a fresh Chrome context, no credentials/personal profile, validates
empty login fields and actual API status 200/401, then captures a real PNG and
four-second 1080p/25-fps silent H.264 MP4. It uses installed FFmpeg and real CDP
browser frames, with bounded encoder/decode checks and a receipt. It deliberately
does not authenticate, seed data or implement/claim the full role walkthrough.

Validation: Node/PowerShell syntax checks passed. The final native local-only
self-check produced a PNG and 100-frame MP4, passed decode and returned
LOCAL_RECORDER_VERIFIED. The NOT-SAHHA self-check assets are clearly labelled and
remain in ignored infrastructure/.state; none are cloud application evidence.
The real public check must be launched by the user in their normal PowerShell
context and its result inspected. No repeated network attempt or policy changes
were made by this session. Cloud accounts/count outputs and all actual use-case
media remain pending. Updated capture handoff and access metadata accordingly.

2026-11-03 user requested direct PC control and complete presentation capture:
the user explicitly wants a full walkthrough for every user type, necessary
screenshots and videos. This expands the immediate work from guided commands to
browser-operated acceptance/capture while retaining the five active V1 roles and
synthetic-only scope. Read the existing eight-use-case capture manifest and
ten-minute/two-minute English/French presentation brief; preserve that structure.

Inspected actual session tools: no Computer Use/browser-control connector is
connected. Local Chrome/Edge, playwright-core and FFmpeg are installed. A fresh
Playwright Chrome launched successfully, but /login navigation returned
ERR_NETWORK_ACCESS_DENIED. This agent-session restriction does not contradict
the user's successful browser visit. No live application image/video was captured.
The ignored access receipt is infrastructure/.state/cloud-media/access-check/result.json.

Applied OpenAI Docs and plugin-management guidance. Official desktop Computer
Use/browser setup was searched and fetched; catalog searches returned no matching
local Computer Use connector. Did not install an unrelated plugin or change any
permission policy. User enablement/connection is required before claiming direct
desktop access. Do not retry navigation through alternate hosts/proxies or weaken
the session restrictions. Actual browser access must be verified after connection.

Asked the user asynchronously whether cloud demo logins exist; request only a
private local credentials-file path if saved. No response yet. Previous public
API/count command outputs are still absent, and SMTP remains unprovisioned.
Prepared CLOUD_CAPTURE_HANDOFF.md plus an empty credential-format example, and
updated capture access metadata while leaving all actual chapters/edits pending.
No account/data/config mutation, email, authenticated workflow or recording has
occurred. Continue independent capture preparation; wait for connection/account
information before authenticated steps. No new tests required for these docs.

2026-11-03 public frontend opening confirmed by the user:
after being given the public HTTPS Sahha URL, the user explicitly says yes it
opens correctly. Record browser-visible frontend success together with the
earlier passing-retry report. The exact skipped task name and final release-active
PASS text have not been supplied; do not fabricate full service/role acceptance.
The login page can now be captured as an initial real cloud screenshot; no
authenticated use-case screenshot/video is yet verified.

Reviewed Auth migrations/account registration and the existing synthetic tooling.
Auth owns public.user_account, public.platform_role and public.user_platform_role
in sahha_auth; migrations seed the PLATFORM_ADMIN role definition, not an admin
account. Existing synthetic-demo scripts target their isolated Windows cluster
and cookie namespace, so they must not be run unchanged against the live VM.
Auth mail defaults disabled and cloud SMTP has not been provisioned.

Prepared a read-only three-command handoff: Windows public CSRF API should return
200, unauthenticated organisation-membership API should return 401, and Ubuntu
local PostgreSQL aggregate counts show existing users/active platform admins.
No cookies/tokens, credentials or account identities are printed; no data or
application configuration changes. Counts/probe results and cloud bootstrap/login
remain pending. Use them to select a non-destructive bootstrap path, preserve
existing accounts and then record real role workflows with synthetic data.

2026-11-03 retry reported passing, with one unnamed skipped step:
the user says it passed and supplies Condition was not met / succeeded() /
Skipping step due to condition evaluation, without the step name or final
activation PASS. Re-read YAML: deployment intentionally sets checkout: none and
download: none, then explicitly downloads the current sahha-release artifact.
Checkout skipping is expected; skipping the actual activation task is not a
successful application deployment. Request the skipped name and verify that
Verify, stage and activate the tested release completed with release-active PASS.
A web-tool fetch of the HTTPS homepage was inaccessible through that tool; this
does not establish a public outage. User browser verification is still needed.

2026-11-03 first VM activation reached verified snapshot and recovered a reset error:
the user supplied Screenshot 2026-11-03 215307.png. Run/buildId 2 retains the
green hosted build (9m 26s); deployment job ran 59s and activation task 38s.
The log verifies the root-owned immutable snapshot b2-2455b5189399, previous
release none, and first-activation recovery: application services stopped and
current pointer removed. The exact failure is Managed application failure reset
failed (exit 1), followed by pipeline exit 1. Thus pool authorization and VM job
execution now work; this is no longer the earlier Azure permission gate.

The failure occurs before the helper's first service start call. Its old
unconditional systemctl reset-failed for all twelve units is incorrect for
unloaded stopped/never-started services. Systemd v255 source confirms
ResetFailedUnit does not load a unit and returns NoSuchUnit if absent. This
explains a likely cause consistent with the observed phase/exit; raw native
stderr was suppressed, so no specific unit/NoSuchUnit string was observed.

Corrected azure_release.py to list loaded failed services, intersect with the
fixed Sahha unit allowlist, and call reset-failed only when that subset is
nonempty. No-argument global reset and unrelated-unit resets are never used;
real inventory/reset errors still stop activation. Existing readiness/recovery,
definition pins and agent sudo policy are unchanged.

The installer can atomically upgrade only the exact reviewed installed prior
helper SHA-256 476d87ac31e3e8989ee4d9b6753e2da20ed458dd5859ef55d87640c74891b4af
to the new source. Unknown helper/policy contents remain rejected. Full sudo
and native file-boundary probes precede replacement; failed readback restores
the prior bytes. The agent cannot install/upgrade its privilege boundary.

Validation: 39 release tests pass, one Linux-root file probe remains skipped
locally (it runs during actual installation). Added first-start unloaded-unit,
managed-only/non-global reset, real-error propagation, exact prior-version
upgrade/retention, readback rollback and concurrent-change checks. The upgrade
pin matches a preserved ignored copy of the actual prior source. Native upgrade
and successful service startup remain pending.

Next handoff: upload only azure_release.py from Windows, sudo python3 -I install
it in Ubuntu, then Rerun stage/Rerun failed jobs for only Activate tested release
on Sahha demo in existing buildId 2. This reuses that run's tested artifact and
verified snapshot; no application/YAML change or full rebuild is required.

2026-11-03 first deployment run reached the agent-pool permission gate:
inspected the user-supplied Screenshot 2026-11-03 214711.png. Azure URL identifies
buildId=2; breadcrumb shows faresjebal.sahha_backend / sahha-20261103.2.
Test and build frontend and backend is green; its Native Java 21/React job shows
9m 26s. Activate tested release on Sahha demo and its deployment job are waiting.
The checks panel requests permission for the Environment-generated agent pool
environment-1-02573ce2-07b6-490e-abd3-c2b25927168b. The explicit Permit access
dialog says authorization applies to waiting/future runs of this pipeline.

This identifies the earlier generic permission-denied report as a pending Azure
resource authorization. The later task log above now proves the job passed this
gate and ran on the VM. Application readiness remains unverified; first
promotion was undone after the reset failure. Keep the successful helper
installation and green hosted build checkpoint.

2026-11-03 native Gateway/release-boundary installation verified:
the user supplied azure_systemd.py install output: twelve definitions passed
systemd-analyze verify and all twelve installed/retained. The subsequent
azure_release.py install returned PASS for native directory-FD copy/checksum and
symlink/hard-link rejection, isolated root-owned helper/exact-argument sudo
policy, and twelve loaded unit/settings definitions plus shared origin/HTTPS
matching reviewed policy. This proves the Gateway upgrade and release boundary
installation on the named VM. Retain both completed installations; do not rerun.
No application was enabled/started and no release copied/promoted by these steps.

The pipeline source was re-read: deployToDemo remains false by default; selecting
true in Run pipeline includes DeployDemo only for a manual run on the allowed
main or feature/organisation-service refs. Hosted tests/build remain required
before current-run artifact download/staging and the fixed sudo activation call.
No YAML/application changes are needed for this first activation handoff.

Next browser batch: existing sahha-demo Environment Resources must show
sahha-demo-vm Online; Environment Security Pipeline permissions restricted to the
existing Sahha pipeline; Approvals and checks Branch control allows only
refs/heads/feature/organisation-service,refs/heads/main. Branch-protection
requirement is left unchecked for this explicitly selected demo branch; no
claim of protected GitHub branches is made. Existing unrelated checks remain.
Then Run pipeline (runs page, not editor), select feature/organisation-service,
check Activate this tested release on the prepared demo VM and Run. Observe both
test/build and activation stages, or capture the first error/authorization prompt.
Microsoft primary docs for Environment permissions, branch control and runtime
parameters reviewed. The later screenshot above now verifies the queued run,
green build and pending agent-pool grant; exact branch-check values and VM
connection/job state are not shown there. SMTP, live role/use-case acceptance
and restart/rollback remain.

2026-11-03 public HTTPS and renewal reload hook verified:
the user supplied both azure_https.py PASS lines: certificate/key configuration
validated, HTTPS site installed/retained, Nginx reloaded, targeted root-owned
renewal hook installed/retained and certbot.timer enabled/started. The Windows
curl.exe HTTPS challenge probe returned literal sahha-acme-ready with normal CA
and hostname verification. Keep this completed checkpoint; no repeat issuance,
HTTP bootstrap or agent restart is needed. The application remains unactivated.

Prepared scripts/azure_release.py as a standalone /usr/bin/python3 -I entry
point for /usr/local/sbin/sahha-release. Its installer validates the exact 24
reviewed systemd unit/platform definitions, loaded fragments/no drop-ins, shared
origin, HTTPS-site hash, protected runtime metadata and narrow sudo syntax.
It runs native Linux directory-FD copy/checksum/symlink/hard-link rejection probes
before granting sahha-deploy only an anchored activate-plus-release-ID command.
Installation/check never enable/start application services or promote releases.

Activation validates schema/provenance/path/size/hash and complete payloads,
walks untrusted staging through held no-follow directory FDs, rejects special
files/hard-links and copies bounded streams into a root-owned versioned release.
Stored IDs are immutable; differing staged manifests conflict. Only managed
application units may stop/start/enable. Discovery, Config, domains and Gateway
have ordered bounded readiness gates, then native-v1 configuration, 11 Eureka
registrations, public-only RSA JWKS, TLS-served exact frontend bytes and anonymous
API 401 checks. Failure attempts previous code/pointer/boot-policy recovery or
first-activation stop/unpublish. It never reverses database migrations or data.

Updated azure_systemd.py only for the exact known Gateway settings transition:
server.forward-headers-strategy=native. Check previews it; install atomically
upgrades only the byte-identical legacy Gateway properties and daemon-reloads;
other custom content is preserved/rejected. Unit bytes and runtime secrets stay
unchanged. A real packaged-class/JVM/loopback Netty test caught that framework
forwarding produces an unresolved address, which the existing Gateway filter
maps to unavailable. Native Netty resolves the numeric address correctly; the
existing packaged Gateway preserves the sanitised external IP and removes forged
client-IP/forwarded headers. No application-code rebuild is needed for this fix.

Local validation: 22 systemd tests pass; 33 release tests pass with one native
Linux-root probe skipped on Windows; one real Java/Netty forwarding check passes.
WSL enumeration was access-denied in the sandbox and not escalated. The skipped
Linux primitives are exercised by the VM installer before sudo rights are added.
The native installation outputs recorded above now verify the previously skipped
Linux probes and both installations. Activation, SMTP, live workflows and
reboot/rollback evidence remain pending; continue with Environment access and
the manual deployment run.

2026-11-03 certificate issuance, SAN/dates and renewal simulation verified:
Certbot reported account registered and Successfully received certificate at
/etc/letsencrypt/live/sahha-demo-fares.spaincentral.cloudapp.azure.com/fullchain.pem,
with private key retained at its managed privkey.pem path. Public OpenSSL output
shows the exact CN/SAN, issuer Let's Encrypt YE2, notBefore 2026-11-03 02:11:19 GMT
and notAfter 2027-02-01 02:11:18 GMT. Targeted renewal --dry-run reports all
simulated renewals succeeded. Keep these checkpoints; no further production
issuance or repeat dry run is needed for the unchanged configuration.

Prepared scripts/azure_https.py, using the unchanged reviewed azure_http.py
companion pinned to ffe0b465e084c85c8b84a84427eb78436d5429fcfa4862ea6dd37a1c6dd1dbe1.
It checks root/named host, active baseline Nginx, root-owned certificate lineage
confined to the hostname archive, private-key file mode, expiry and hostname.
It accepts only the recognised HTTP/TLS managed-site contents, preserves the
existing hash-bucket variant, and atomically enables TLS 1.2/1.3, fixed-host HTTP
redirect, both ACME paths, release frontend root, private Gateway/API/WebSocket
proxying and closed internal diagnostic paths. Forwarded headers are overwritten
at Nginx; access logs are off and responses no-store. The future release path
can be absent: SPA fallback returns 503 rather than looping until activation.

The root-owned targeted renewal hook validates Nginx before reload and is used
for initial activation, so it is exercised on the VM before relying on renewals.
The helper enables/starts certbot.timer. Unknown site/hook contents are preserved;
failure restores the previous recognised site and removes only a newly created
hook, with a distinct message if rollback reload itself fails.

Twelve local fixture checks pass, covering configuration/WS edge, create/retain,
site/hook conflicts, certificate/archive/hostname rejection, syntax/timer/rollback
failures, byte-preserving conflict handling and targeted hook behavior. Native
commands/Unix metadata were mocked during preparation; the later VM installer and
public TLS outputs recorded above now verify this checkpoint.

Before application activation, install Gateway's tested native proxy setting so
its rate-limit client IP is the sanitised external address rather than loopback.
Nginx's and Gateway's settings and the privileged helper/sudo policy are now
verified by the latest native installation outputs. Service readiness/rollback,
SMTP, final role journeys and observed broader SSH rule remain open.

2026-11-03 user confirmed public-web handoff correct:
after the exact NSG rule/curl instructions, the user replied correct. Record
user confirmation of the expected public sahha-acme-ready response; the literal
curl output, saved NSG row and UFW status were not supplied. This confirms the
reported public HTTP checkpoint, not HTTPS serving, certificate issuance or a
full firewall audit. Do not repeat local/public probes as separate prerequisites.

Prepared the next three Ubuntu commands: Certbot certonly --webroot at
/var/www/sahha-acme for the exact hostname/cert-name, using the explicitly
provided mohamedfares.jebali@esprit.tn, noninteractive terms acceptance, no EFF
email sharing and keep-until-expiring; OpenSSL display of public subject,
issuer/dates/SAN only; targeted certbot renew --dry-run with random renewal sleep
disabled. Current Certbot primary docs reviewed. Keep/targeting avoids needless
production replacements; dry-run uses the staging service rather than replacing
the live certificate. Stop on the first failure and inspect before retrying.

Certificate issuance/public metadata/renewal results remain unverified. The
current managed Nginx site still serves HTTP challenges and returns 503 for other
HTTP paths; HTTPS site/proxy/frontend configuration and renewal reload hook must
follow certificate success. No application release or root activation helper is
installed by this certificate handoff.

2026-11-03 Azure Network settings screenshot inspected:
the shown sahha-demo-vm-nsg is attached to NIC sahha-demo-vm514 (0 subnets,
1 NIC); public IP remains 158.158.50.10 and private IP is 172.16.0.4. Five
inbound entries are shown: priority 300 Allow-SSH-MyIP on TCP 22 from
197.17.106.4, priority 1000 default-allow-ssh on TCP 22 from Any, and the three
standard 65000/65001/65500 VNet/load-balancer/default-deny entries. No explicit
public TCP 80/443 allow is shown; priority 310 is unused in this view.

Guide Create port rule > Inbound port rule on this existing NSG and the previously
specified exact 80,443/TCP/Any web rule, then test the actual public probe from
local Windows. No NSG modification or public response is yet confirmed. Also
retain the observed broader SSH rule as a real later hardening item: it means
the specific-IP rule alone does not restrict SSH. Before removing the broader
rule, verify the current SSH source still matches the retained specific allow
to preserve access. Do not change SSH while creating the independent web rule.

2026-11-03 user confirmed the updated HTTP/probe batch correct:
the user replied correct next to the upload/setup/local-curl handoff. Record
user confirmation of the expected successful local bootstrap/probe checkpoint,
without inventing the native hash diagnostic or its exact output. Keep CI,
origin and HTTP setup; do not repeat them as separate gates.

An attempted web-tool fetch of the HTTP probe was rewritten to HTTPS and was
inaccessible via that tool. A sandbox curl.exe to the HTTP hostname failed to
connect after roughly 62 ms. These show only this agent/tool path, not proof of
an Azure deny rule or universal public outage. Actual public reachability is
still unverified. Do not infer an NSG change from these failures alone.

Prepared the next handoff: in Azure VM Networking > Network settings inspect
inbound rules; if no equivalent public TCP 80/443 allow exists, add one fixed
web rule, Source Any, source ports *, Destination Any, Service Custom,
destination ports 80,443, Protocol TCP, Action Allow, unused priority 310
(or next suitable unused value) and name Allow-Sahha-Web. Inspect existing rules
to avoid duplicates/conflicting higher-priority denies. No external rule has
been changed by the agent. Read sudo ufw status without enabling/resetting UFW,
then request the fixed HTTP probe from local Windows PowerShell outside SSH.
Review results before certificate issuance; SSH/internal bindings are retained.

2026-11-03 staged Nginx test failed before reload:
the user returned STOP: Staged Nginx configuration test failed; raw diagnostics
suppressed. The old message hides the native cause. Reaching this stage implies
the helper's binary/active-service/existing-configuration/path preflight passed;
it does not establish successful staged configuration, reload or HTTP access.
The helper attempts rollback of only its newly created site on this failure.
Do not reinstall packages, redo origin/CI or request a certificate yet.

Reviewed Nginx hash sizing docs/source. The 48-character public hostname can
exceed a 64-byte hash bucket's per-entry space on a 64-bit build, making this a
plausible cause, not a confirmed VM diagnosis. Updated the helper to classify
native failures with fixed public labels, exit code and managed-site line only;
raw stderr/config values are not relayed. On Nginx's exact could not build
server_names_hash/server_names_hash_bucket_size error, and only that error, it
atomically retries its recognised managed site with bucket size 128 in HTTP
context. Other errors stop with the selected category. Existing unrelated
configuration remains untouched; a failed retry removes a new site or restores
the prior recognised managed bytes. A repeated success retains one directive.

All 13 local fixture checks pass, adding precise hash-error classification,
redaction of a private sentinel, unrelated-error distinction, successful hash
retry/idempotence, new-site rollback and pre-existing managed-file restoration.
Native Nginx is not available locally; the real cause/fix remains unverified
until upload/retry/curl. The existing three-command handoff remains valid with
the updated helper. Certificate account email and completed CI/origin remain.

2026-11-03 user advanced after the package handoff; HTTP setup prepared:
the user said okey next without pasting package/service outputs. Treat this as
an acknowledgement to proceed, not independent proof of package/timer state.
The new scripts/azure_http.py preflight checks the actual native binaries,
active Nginx, standard Ubuntu conf.d include and managed root-owned paths before
writing. It accepts only root on the named Linux VM and no CLI path arguments.

The helper prepares root-owned ACME directories/probe under /var/www/sahha-acme
and the fixed /etc/nginx/conf.d/sahha-demo.conf. Only challenge files are served
for the known hostname on HTTP; other application paths return 503. It creates
managed files atomically without overwriting conflicts, tests the whole Nginx
configuration before reload, rejects conflicting-server-name warnings, and
removes only its own new site on validation/reload failure. Existing package
sites and service/credential settings are retained. HTTPS/app activation and
Azure network rules are not changed by this helper.

Eight new local fixture checks passed: minimal HTTP policy, create/retain,
site/probe conflict refusal, failed syntax/reload retention/rollback, atomic
no-overwrite writing and early host guard. Native Nginx and Unix owner/mode
checks were mocked locally; actual nginx -t/reload/loopback probe remain VM gates.
Prepared upload, guarded setup and fixed Host/loopback curl as the next three
commands. No HTTP reachability or certificate issuance is yet verified.

The user explicitly chose to provide a certificate account email and supplied
mohamedfares.jebali@esprit.tn. Use that exact address for the HTTPS certificate
account when issuing after HTTP reachability is verified; do not ask again.
No account registration/certificate request or external message has been sent.

2026-11-03 first hosted build and public-origin installation verified:
the user's screenshot shows the Test and build stage green, one completed job,
duration 10m44s, 99.9% tests passed, and one artifact. The Native Java 21 and React
job is green. This verifies successful hosted CI and one published artifact;
exact test pass/skip counts and the artifact contents were not shown, so do not
claim 100% of tests executed/passed or a live deployed application. Keep this
completed CI checkpoint and do not rerun the successful stage without a change.

The Ubuntu installer returned PASS: public-origin settings created; root:root
600, with the reviewed HTTPS origin/issuer/audience/private-JWKS/cookie aliases
validated and no application started/restarted. This completes shared-origin
installation/readback. Proxy inventory returned nginx MISSING, certbot MISSING,
and /etc/nginx/sites-enabled absent. The agent status pasted alongside this is
the same earlier 01:01:53 UTC, 8 ms startup snapshot, not a new sustained-health
or portal Online observation; do not restart it again as a prerequisite.

Prepared the next three Ubuntu commands: apt-get update; noninteractive native
APT install of nginx, certbot and python3-certbot-nginx; systemctl show for
nginx.service and certbot.timer with Id/ActiveState/SubState/UnitFileState only.
Current official Ubuntu package/docs reviewed. No certificate request, external
network-rule opening, proxy site, application promotion/start or SMTP setup is
performed by this package handoff. Nginx may start its package-default site;
review service metadata before configuring the specific hostname and ACME path.
Package installation and certbot timer activation on this VM are not yet verified.

2026-11-03 first Azure pipeline run created (screenshot):
run sahha-20261103.1, Set up CI with Azure Pipelines, repository
faresjebal/sahha_backend, branch feature/organisation-service, commit 2455b518,
reason Individual CI by faresjebal. Its Build/native Java 21 and React job is
Not started with the blue queued icon, at a screenshot age of roughly 2 seconds.
Zero published artifacts and no test result at this point are not failure
evidence. This verifies creation/accepted run graph, not checkout, hosted agent
allocation, test/build success, artifact publication or VM deployment. Do not
cancel/recreate the queued run just for its initial waiting state.

Prepared scripts/azure_origin.py to finish the already planned shared-origin
input while CI runs. It permits Linux/root/sahha-demo-vm only, pins the existing
runtime companion and exact non-secret public-origin source SHA-256, validates
root-only parent directories, reuses the reviewed atomic no-overwrite writer
and checks protected readback. Existing matching files are retained; conflicts,
wrong modes/ownership and source changes stop without replacement. It reads no
database/Kafka/Redis/S3/signing credentials and starts no process. The runtime
companion was not changed (its installed pin remains valid).

Local checks confirm both pins and Windows refusal before installation. In a
confined removed fixture with Unix host/metadata checks mocked, exercised
check-only/no-write, atomic creation/readback, repeat retention and conflict
preservation. These prove helper logic, not VM file ownership or host success.
The three-command handoff uploads the new helper plus existing public-origin
file from local PowerShell, runs install in Ubuntu, then inventories nginx,
certbot and enabled-site names without reading private configuration. No new
VM installation/readback or HTTPS setup result has yet been supplied.

Remaining deployment work includes the privileged release helper/narrow sudo
policy, HTTP/TLS proxy and network publication, VM resource Online/permissions,
actual artifact promotion/readiness/restart/rollback and synthetic role journeys.
Auth mail is disabled by default and SMTP settings are not yet provisioned on
the VM; enable and verify the existing provider integration before claiming
deployed email/registration/invitation use cases. First hosted test/build remains
pending; no application release or final deployment success is claimed.

2026-11-03 starter YAML reached; native frontend/backend pipeline prepared:
the user supplied the Azure Pipelines starter editor content, whose trigger is
feature/organisation-service, matching the local branch. Local origin is the
selected sahha_backend repository and local HEAD tracks frontend. Prepared root
azure-pipelines.yml, self-contained for the browser editor: all four Python
programs are inline, so no new untracked helper is required by the first run.
The YAML file has not yet been committed remotely or run in Azure. Set-Clipboard
and an exact text readback confirmed the full YAML is on the Windows clipboard
for the user's browser-editor paste; no credential was read or printed.

CI uses Microsoft-hosted ubuntu-24.04, Java 21, Node 24 LTS and dependency caches.
It installs native PostgreSQL 16/Redis on the disposable hosted runner, creates
its own non-superuser service database owners at port 15432 (Auth's dedicated
sahha_auth_test and isolated domain schemas), Redis at 16379, and a private
generated .env.database.local. Host guards explicitly refuse sahha-demo-vm.
Native tooling tests, full Maven clean verify without skipped tests, React tests
with JUnit output and production build precede an allowlisted release artifact.
CI cleanup stops only its owned test cluster/Redis and removes its generated
connection file. No VM credentials are used in hosted CI.

The release has backend/<module>.jar for all twelve apps, frontend production
assets and a sahha-release-v1 SHA-256/size/provenance manifest. React uses the
same-origin /api/v1 and explicit false auth/domain mock flags. PR validation stays
hosted and does not publish a deployable artifact. Triggers retain the selected
feature branch plus main. Local connection to GitHub through git ls-remote was
blocked at TCP connect, so remote branch freshness remains unverified.

The optional deployToDemo parameter defaults false; its VM stage is absent on
the first run. When enabled later it is manual-only, limited to the two explicit
branches, uses the exact sahha-demo/sahha-demo-vm Environment VM, no checkout,
and only the current run's release artifact. It checks hashes, complete contents,
path/symlink constraints and run provenance before staging, then calls the fixed
root-owned /usr/local/sbin/sahha-release activate <release-id> contract. That helper,
its narrow sudo policy, public-origin installation and HTTPS/release readiness
are still pending. Do not enable activation merely because CI passes. Resource
pipeline/branch permissions must be restricted before first VM deployment.

Validation: YAML loaded and four inline Python programs parse; 12 new packaging/
artifact-verification checks ran (11 passed, Windows symlink creation unavailable
for one skip). They cover altered bytes, missing/unlisted files, duplicates,
traversal, hidden frontend files, invalid/provenance metadata, local bootstrap/
cleanup refusal and exclusion of private source connection files. All native
tooling checks completed (one optional infrastructure skip). The exact frontend
JUnit command passed all 364 tests in 54 files; production typecheck/build passed.
The exact packer and validator also accepted the twelve existing executable Boot
JARs and newly built frontend: 26 payload files, 1095.0 MiB, using a synthetic
build identity in a confined temporary fixture that was removed. Those JARs were
the prior skip-tests build; this is packaging evidence, not a new backend test
pass. Native hosted setup/full backend verification and Azure server-side YAML
validation await the first pipeline run. No cloud release or app started.

2026-11-03 parallel-job capacity screenshot verified:
the user's Parallel jobs screen shows Private projects > Microsoft-hosted >
Free tier, 1 parallel job up to 1800 minutes/month, currently 0/1800 consumed.
Private-project Self-hosted shows one parallel job, one free, zero monthly
purchases. This verifies the displayed hosted/self-hosted capacity; do not
repeat the capacity check, request a grant or purchase jobs. It does not prove
a successful pipeline execution or remote Environment VM Online state.

Next browser handoff is project Pipelines > Pipelines > New/Create pipeline >
GitHub, authorise only faresjebal/sahha_backend if app repository selection is
requested, choose that repository, stop at Configure before Save and run.
The agent is enabled/running at the earlier supplied snapshot; portal Online
still has not been supplied. No GitHub app connection, YAML commit, build/test
run, artifact promotion, application startup or HTTPS availability is claimed.

2026-11-03 deployment-agent systemd startup supplied:
the user's svc.sh start output shows the escaped vsts.agent unit installed,
enabled and active (running) since 2026-11-03 01:01:53 UTC, MainPID 7530
(runsvc.sh), with its Node child. The snapshot is only 8 ms after startup;
this verifies initial service activation, not sustained listener health or a
successful Azure connection. The intended service identity was supplied to the
installation command, but User= was not independently read back in this output.

The warning about non-absolute input comes from upstream svc.sh calling
systemd-escape --path on its logical service name. Its escaped hyphens (\x2d)
match the loaded unit. It did not prevent the shown startup. Do not reinstall,
rename or edit the running vendor unit merely to remove this warning.
The standalone BOM-aware metadata PASS still was not supplied; use the expected
portal environment/resource Online view as the next connection checkpoint,
without repeating credential-mode or agent-location checks.

Prepared three browser steps: confirm sahha-demo > Resources > sahha-demo-vm
Online; inspect organisation Pipelines > Parallel jobs for Microsoft-hosted
capacity; connect GitHub through New pipeline, select only the existing
faresjebal/sahha_backend repository in the GitHub app authorisation, and stop at
Configure before creating a placeholder run. Local HEAD contains frontend and
tracks its package/lock files; use that canonical root source. The frontend
remote remains retained, and its separate contents/remote freshness were not
inspected. No YAML, GitHub app connection, hosted entitlement or pipeline run
exists in the supplied evidence. Full release/promotion/HTTPS work remains open.

2026-11-03 deployment-account cwd and credential-file modes verified:
the corrected pwd returned /var/lib/sahha-deploy/agent. chmod completed without
output and readback confirms sahha-deploy:sahha-deploy 600 for .credentials,
.agent and .credentials_rsaparams. The repeated original find failure is followed
by a successful corrected batch, so this working-directory issue is resolved.
Do not repeat location searches, chmod or permission readback as a new checkpoint.

The BOM-aware registration result remains absent from supplied outputs. Prepared
a three-command service handoff: rerun the corrected selected-field validator;
only on PASS install via sudo env --chdir=<existing-agent> ./svc.sh install
sahha-deploy; only on successful installation start via ./svc.sh start from the
same directory. The explicit service user prevents using azureuser/root as the
listener identity. Upstream Linux svc.sh template confirms install enables the
unit and creates .service; start also displays status. Stop on any error or an
already-existing unit; inspect rather than overwrite/uninstall/re-register.

After start, verify the existing sahha-demo environment's sahha-demo-vm resource
shows Online. No registration PASS, installed unit, listener startup/Online,
pipeline run or application release is yet claimed. This remains deployment-only
Environment VM use; Microsoft-hosted CI remains the build/test plan.

2026-11-03 permission command hit an inherited-working-directory failure:
the user ran sudo -H -u sahha-deploy find with the shell still in /home/azureuser.
GNU find reported Failed to change directory and Failed to restore initial
working directory: /home/azureuser: Permission denied. -H sets HOME but does not
change the current directory. Do not change either account's home permissions.
The output does not establish whether any selected file modes were changed;
the chmod operation is idempotent and needs corrected execution plus readback.

Corrected both agent-mode find commands to run through env
--chdir=/var/lib/sahha-deploy/agent, then use find . with maxdepth one and the
same regular .agent/.credentials* selection. Prepared a three-command recovery:
show that working directory as sahha-deploy, apply mode 600, inspect modes.
The user has not supplied the earlier BOM-aware reader's PASS/STOP output;
registration target and connectivity remain unverified. No service is installed
or started by this batch. No on-VM retry success is claimed.

2026-11-03 registration files found; reader encoding bug reproduced locally:
the user's stat confirms the intended agent directory is sahha-deploy owned 700,
.agent and .credentials are sahha-deploy owned 664, and svc.sh is sahha-deploy
owned 755. The bounded find returned only
/var/lib/sahha-deploy/agent/.agent. Do not repeat that location search.
The diagnostic reader still returned invalid JSON text. These results establish
the files and their metadata, not the registration target or agent connectivity.

Microsoft IOUtil.SaveObject explicitly writes with .NET Encoding.UTF8. A local
synthetic reproduction confirmed Python json.loads of BOM-prefixed UTF-8 text
fails with the previous reader; decoding with utf-8-sig accepts both BOM/plain
JSON and still rejects malformed JSON. The .NET UTF8 preamble is EF-BB-BF.
This identifies a reader defect and a plausible VM cause, not yet proof that the
VM file has a BOM. Corrected both documented readers to accept utf-8-sig, added
an explicit BOM indicator and preserved all environment/organisation checks.

Prepared the next Ubuntu batch: BOM-aware registration validation, chmod 600 of
only regular .agent/.credentials* files as sahha-deploy at agent-root depth one,
then metadata-only permission readback. The existing directory 700 restricts
traversal; mode 664 alone is not proof of credential exposure. Credential bytes
remain unread/unprinted. No on-VM encoding fix, target validation, permission
change, agent service installation/start or pipeline run has yet been verified.

2026-11-03 agent metadata check returned STOP:
the user supplied only STOP: registration metadata missing or unexpected; raw
contents suppressed. The original check merged missing/unreadable/invalid JSON,
wrong target/organisation and missing VM resource ID into one message. This does
not establish a failed PAT, successful registration or its cause. The preceding
interactive configuration result and subsequent file-mode output were not given.

Prepared a read-only three-command diagnostic handoff: stat the known directory,
.agent, .credentials and svc.sh; print only whitelisted .agent settings with
missing/invalid/read-error cases distinguished; find .agent file locations under
the two existing user homes at bounded depth to detect an alternate install.
Credential contents and raw logs are excluded. Do not reconfigure/replace agents
or install/start the service until this result is reviewed. No new VM result,
registration fix, online agent, pipeline or application startup is claimed.

2026-11-03 registration panel reached (user confirmation):
the user now reports obtaining the registration script after Add resource >
Virtual machines > Linux guidance. This confirms access to the registration
panel, not completed VM registration or an online listener. Close the panel to
finish creating the environment if still in the initial creation wizard.

Prepared a three-command Ubuntu SSH handoff: configure the existing agent as
sahha-deploy with explicit environment/project/organisation/name/work options;
read only selected non-secret .agent fields and require an Environment VM
resource ID; inspect ownership/modes without reading credential contents.
Obtain only the value following --token privately from the generated script,
then enter it at the agent's hidden interactive PAT prompt. Do not execute the
generated download block, pass a token in command arguments or paste it here.

Reviewed current Microsoft Linux/environment documentation and agent source:
omitting --token causes a secret prompt; Linux configuration generates svc.sh
without requiring --runasservice. Registration, metadata and credential modes
have not been run/read back on the VM. Service install/start follows review of
this batch. Hosted CI plus deployment-only Environment VM scope is retained;
no application startup, release promotion or pipeline result is claimed.

2026-11-03 actual Azure DevOps project URL supplied:
the user provided https://dev.azure.com/sahha-demo-fares/sahha. Use organisation
base https://dev.azure.com/sahha-demo-fares and project name sahha for subsequent
registration; preserve the returned project-name case. Project visibility and
permissions were not independently inspected. Hostname remains the verified
sahha-demo-fares.spaincentral.cloudapp.azure.com; no further hostname lookup is
needed as a separate checkpoint.

Re-read the user-approved host-preparation decision: builds/tests use hosted CI;
the VM agent is deployment-only, registered as an Environment VM resource, not
an ordinary shared build pool. Preserve that scope. Existing agent 5.279.0 is
already extracted/basic-startup verified at /var/lib/sahha-deploy/agent; do not
download or run a second agent package. Next portal handoff: Pipelines >
Environments > New environment, name sahha-demo, Resource Virtual machines,
Next, Linux, then Close to create the environment without running the generated
installer. It contains a short-lived PAT and must not be pasted into chat.
Registration of the existing files under sahha-deploy and controlled service
installation remain the following steps; no PAT was requested or provided here.

Current Microsoft environment/Linux-agent/PAT/capacity documentation reviewed.
Hosted parallel-job entitlement must be checked during CI setup; do not assume
capacity or silently move untrusted build jobs onto the deployment VM. No live
environment creation, agent registration/service, pipeline connection/run,
artifact promotion or application startup is yet verified. Phase 8 IN PROGRESS.

2026-11-03 Azure DevOps profile screenshot received:
the signed-in work/school profile displays Get started with Azure DevOps and
Create new organization, with no organisation list shown. This records the
visible current-account state, not global absence under other accounts.
Prepared browser creation guidance: organisation sahha-demo-fares (suffix 2026
if unavailable), Europe/West Europe hosting if offered, existing Azure for
Students subscription if requested; then private project Sahha with Git/default
remaining options. Name availability, subscription eligibility and successful
creation remain unverified. Do not invent the final project URL.

Current Microsoft guidance requires manual organisation creation in the web
portal and may request an active Azure billing subscription; no new subscription,
paid capacity, additional users or resource purchase is part of this handoff.
The existing VM agent remains unregistered in saved evidence. No remote org,
project, agent registration, pipeline run, release or application startup is
claimed. Keep the completed DNS/unit/credential checkpoints. Phase 8 IN PROGRESS.

2026-11-03 public DNS hostname confirmed and origin settings prepared:
the new public-IP Overview screenshot shows DNS name
sahha-demo-fares.spaincentral.cloudapp.azure.com on the existing Standard/Regional
158.158.50.10 address, still associated with sahha-demo-vm. A local Windows
Resolve-DnsName A query successfully returned that exact hostname mapped to
158.158.50.10. Mark the portal-label and tested DNS-resolution checkpoint verified;
this is not HTTP/HTTPS availability, certificate issuance or application startup.

Prepared infrastructure/azure/public-origin.properties with non-secret HTTPS
issuer/frontend/origin aliases, audience sahha-api, private loopback JWKS URI,
Secure cookies and SameSite Lax for the installed units' shared-origin input.
Using actual cached Spring Boot 4.1 property loading and the ten client modules'
real application.properties, verified placeholder resolution for issuer/audience,
private JWKS, secure-cookie flags, Gateway origins and Communication/Notification
WebSocket origins. No application context/server was started. The file is local
preparation only; /etc/sahha/services/public-origin.properties has not yet been
installed or read back on the VM. No certificate, proxy, pipeline or release was
created. Next guide the user to the DevOps organisation/project screen; its remote
existence is still unknown. Phase 8 remains IN PROGRESS.

2026-11-03 portal screenshot confirms the Azure DNS label is not configured:
the supplied VM Overview shows sahha-demo-vm Running, Ubuntu 24.04, Spain Central,
Standard D4s v4 (4 vCPUs, 16 GiB advertised memory), public IPv4 158.158.50.10,
and DNS name Not configured. This establishes the Azure-provided DNS label state,
not the absence of any externally managed custom domain or a DevOps project.

Prepared the next portal handoff within the existing deployment: click the
current public IP, open Configuration, set DNS name label to sahha-demo-fares
(sahha-demo-fares-2026 if unavailable), then Save and copy the exact generated
full hostname. These are proposed labels only; availability, save success and
DNS resolution remain unverified. Do not invent a regional suffix or change the
existing public IP association/allocation while setting the label. Project/agent
connection and CI/CD remain pending; no app or HTTPS publication completed.
Phase 8 stays IN PROGRESS.

2026-11-03 native unit installation verified; project/DNS lookup guidance:
the user supplied successful check and install outputs. All twelve definitions
passed actual systemd-analyze verification; all twelve installed/retained lines
were returned after protected readback and daemon-reload. No application was
enabled/started and no release promoted. Mark syntax/install checkpoint verified;
do not repeat installation. Activation still requires release artifacts and
public-origin.properties for Gateway/domain services.

The user then asked how to check whether the requested project/hostname already
exist. Existing repo remotes are GitHub backend/frontend; no DevOps project URL
is recorded in the inspected deployment docs/scripts. This does not establish
remote project absence. Provide read-only browser steps: sign in to Azure DevOps,
open an existing organisation/project and copy its project URL; inspect
sahha-demo-vm Overview/Public IP/DNS name in the Azure portal. A blank Azure DNS
label does not exclude a separately configured custom domain. Ask for the actual
URL/hostname or the observed sign-up/create/blank state before creation steps.
No DevOps project, DNS label, agent registration, pipeline YAML/run, public-origin
file, artifact promotion or application startup was created by this lookup task.
Independent build/deployment preparation remains ongoing; Phase 8 IN PROGRESS.

2026-11-03 native tool version and inventory failure identified:
the user supplied systemd-analyze 255 (255.4-1ubuntu8.17), unified cgroups, and
the updated check failure: systemctl unit inventory failed (exit 1). The check
reached inventory after its named-host/account/file/systemd/Java preflights, but
did not reach staged syntax verification or persistent installation.

Primary systemd v255 source confirms that list-unit-files returns -ENOENT when
the final match count is zero. This is consistent with the known absence of
Sahha units before first installation. Corrected the helper to query the populated
system service inventory without a name pattern and filter only expected Sahha
names in Python. Real command errors still abort; no blanket acceptance of exit
1 or bypass of vendor-unit/drop-in checks was added. Generated units and private
settings remain unchanged. Nineteen focused tests passed, including first-install
zero matches, existing local/vendor matches and genuine inventory failure.

Prepared upload/check/conditional-install batch. No retry output, native unit
syntax PASS, persistent unit installation or application startup is claimed yet.
Retain systemd version and all completed prerequisites; no package upgrade or
reprovisioning is needed for this helper defect. Phase 8 remains IN PROGRESS.

2026-11-03 unit-definition check stopped before installation:
the supplied check output is STOP: Host command failed; no raw service diagnostics
displayed. The old message did not distinguish the version query, unit inventory
or syntax verifier; no specific failing command or configuration cause is yet
established. check performs no persistent installation/reload/start. Retain the
verified accounts, private properties and local packaging; do not redo them.

Updated only the installer's diagnostics: fixed command labels, numeric exit
codes and whitelisted error categories. Parser locations are mapped to the
known generated unit name/line/directive; raw messages, values and arbitrary
paths remain suppressed. Generated units, credentials, validation requirements
and installation behavior are unchanged. Fifteen focused tests passed, including
failure-stage distinctions and synthetic secret-sentinel non-disclosure.
Prepared a check-only recovery batch: upload updated installer, show the native
systemd-analyze version, rerun check. VM failure cause remains pending actual
output; do not invoke install before the check succeeds and is reviewed.
Phase 8 remains IN PROGRESS. No unit installation or application startup claimed.

2026-11-02 private runtime dependency properties verified on the VM:
the user supplied successful check then init outputs: all nine service settings
were absent, then created with protected readback. The helper validated existing
DB credentials for nine services, eight separate Kafka identities, Redis only
Auth/Communication, S3 only File and signing keys only Auth. Each successful
readback enforces root:root 0600 regular files and canonical expected contents.
Source credentials stayed unchanged; no service started. Mark this private-file
provisioning checkpoint verified without claiming live backing-service logins,
systemd credential delivery or application health. Do not repeat provisioning.

Added scripts/azure_systemd.py with a SHA-256-pinned dependency on the existing
azure_runtime_secrets.py beside it, plus 12 passing focused tests. check/install/
verify are fixed to the named root/Linux VM. Generated files are twelve root-only
SERVICE-platform.properties and twelve root:root 0644 sahha-SERVICE.service files.
All pre-existing targets must match before writes. Units use distinct users,
per-unit LoadCredential, explicit loopback HTTP/Eureka addresses, restored health/
API imports, bounded JVM/cgroup memory, graceful stop, restart limits and read-only
system/home protection. Seven existing outbox producers, Scheduling's Clinical
consumer and Notification's three consumers are configured for future startup.
Audit has no API-policy resource; generation uses its actual health policy only.

The helper verifies Java 21/systemd >=250 and stages only non-secret unit text in
a temporary /run review directory. systemd-analyze verify --recursive-errors=no
must pass before installing definitions. install reloads systemd only: no enable,
start, code promotion or release upload. Gateway/domain units require nonempty
public-origin.properties; every unit requires its release JAR. Public hostname
and DevOps project inputs were requested again asynchronously for those later
stages. No placeholder origin, release or executable is created. Conditions and
After ordering do not replace staged readiness checks in the future pipeline.

Local tests cover identity/credential references, loopback/resource imports,
memory totals (8832 MiB), profile/event flags, conflict and syntax-failure
write prevention, repeat install, no-start/no-enable command scope and safe
diagnostics. Linux metadata and the actual systemd parser remain VM checks;
local Windows correctly refused before host queries. No successful VM unit
installation is supplied yet. Backend health/CI/CD/HTTPS/acceptance remain open.

Backend packaging blocker narrowed and resolved locally: the default offline
Maven cache lookup still failed, but explicitly selecting
C:\Users\LENOVO\.m2\repository with Java 21 succeeded across all 14 reactor
modules, producing twelve executable application JARs. Verified their executable
manifests and expected packaged health/API/platform resources, and no credential-
like resource filenames in BOOT-INF/classes. This packaging run skipped tests;
no backend test-suite, VM artifact deployment or release acceptance pass is
implied. The explicit cache selection is process-local, not a global settings
change. CI build/test/promotion remains required. Phase 8 stays IN PROGRESS.

2026-11-02 application identities verified and private dependency settings prepared:
the user supplied all twelve Created lines plus PASS. Public passwd/id readback
confirms distinct non-root UIDs, matching private primary groups only,
/nonexistent homes and /usr/sbin/nologin shells. passwd --status reports L for all
twelve. UID:GID values: auth 994:985, organisation 993:984, patient 992:983,
scheduling 988:982, clinical 987:981, communication 986:980, notification 985:979,
file 984:978, audit 983:977, gateway 982:976, discovery 981:975, config 980:974.
Mark this host-identity checkpoint verified; do not rerun account creation.
The repeated RMI 4e result adds no new access-control evidence.

Added scripts/azure_runtime_secrets.py and its focused tests. check/init/verify
are fixed to the named Linux VM and root, validate the twelve identity/group
boundaries and the recorded protected source metadata, then reuse existing
service-owned DB files, eight Kafka passwords, Redis requirepass, bucket-scoped
File S3 keys and the persistent Auth key pair. Nine root:root 0600 files are
planned at /etc/sahha/services/SERVICE-dependencies.properties. Existing matching
targets are retained; a differing existing target blocks all new writes. Atomic
no-overwrite creation and readback permit safe completion of a partial init.
No credential regeneration, source rewrite, permission relaxation, daemon group
grant, service startup or public-origin setting is included.

Runtime decision: future units will receive their own properties through
systemd LoadCredential and SPRING_CONFIG_ADDITIONAL_LOCATION=file:%d/runtime.properties.
DB/signing env files remain unchanged protected sources; credentials do not need
to be passed in unit environment variables. Each Kafka client receives only its
own SCRAM identity plus inline public PEM CA, SASL_SSL and HTTPS hostname checks.
Redis is included only for Auth/Communication; S3 only for File; signing keys only
for Auth. Audit receives only its own database configuration. Source inspection
found Auth datasource/Flyway/JPA settings only in the local profile; generated
private properties explicitly provide them without activating local. All pools
are bounded to five maximum/one minimum connection, Flyway validation is enabled
and Hibernate uses validate, without changing existing databases in this step.

Validation: 19 local synthetic-only tests passed. They cover credential isolation,
key matching/strength, Redis ambiguity, bucket scope, malformed sources, no-write
check/verify, unchanged sources, repeat init, conflict preflight, partial-init
resumption, atomic no-overwrite, metadata predicates and suppressed raw errors.
The real cached Spring Boot 4.1.0 loader/binder, Java 21 and Kafka client 4.2.1
successfully loaded generated properties, parsed JAAS, loaded PEM trust material,
and signed/verified with the loaded Auth keys. No broker connection, full Spring
application startup or backend Maven build is implied. Windows permission
fixtures are mocked; actual Linux enforcement/readback remains for VM check/init.
The CLI refused local Windows before source access; disposable fixtures were
removed. No successful VM execution of this new helper is yet supplied.
Public hostname/DevOps inputs, units, CI/CD, HTTPS and acceptance remain open;
Phase 8 stays IN PROGRESS.

2026-11-02 runtime metadata and local RMI outputs received:
the supplied stat results are root:redis 0640 /etc/redis/redis.conf;
root:seaweedfs 0750 /etc/seaweedfs and 0640 its s3.json; root:kafka 0750
/etc/kafka/tls and 0640 its ca.crt. These preserve the existing daemon-group
access; no secret values were supplied or changed. Application users must not
join those daemon groups merely to obtain the public Kafka trust certificate.

All twelve proposed sahha-{auth,organisation,patient,scheduling,clinical,
communication,notification,file,audit,gateway,discovery,config} passwd records
are MISSING from the supplied inventory. The bounded loopback probe returned
RMI response 4e on 37663: Java RMI transport identified. Combined with prior
Windows TcpTestSucceeded=False, this establishes protocol and that tested path's
TCP failure, not authenticated management access or universal network policy.
Do not repeat the completed probe or metadata inventory as a separate checkpoint.

Prepared scripts/azure_service_users.sh, guarded to Linux/root/sahha-demo-vm.
It preflights all twelve user and matching group names before creation, refuses
any existing name, and uses useradd system/private-group/no-home/nologin options.
It grants no extra groups or sudo, starts no service and reads no secrets.
/nonexistent is a passwd home field only; the user-deferred /var/lib/sahha state
tree remains unnecessary. A failed creation stops; no automatic deletion or
retry that alters existing identities is provided.

Validation: Git Bash -n passed; running on local Windows correctly stopped at
the platform guard before account operations. Reviewed Ubuntu 24.04 useradd and
passwd documentation for these flags and locked status L. No Linux account
creation is claimed from local checks. Prepared the three-command Ubuntu batch:
guarded creation, passwd/id readback, passwd --status readback. Application
credential wiring, service supervision, public-origin/DevOps inputs and final
acceptance remain open. Phase 8 stays IN PROGRESS.

2026-11-02 persistent Auth signing-key VM gate complete:
the user supplied successful init and repeat-init outputs: created then retained,
RSA 3072 bits, ephemeral generation disabled, identical public-key SHA-256
348589624926358a5ed9df213e1f736fb79b137ff79789b5076ff0867bc61f93.
Independent stat confirms root:root 600 regular file at
/etc/sahha/services/auth-signing.env. Mark this provisioning/readback/retention
checkpoint verified; do not repeat key creation or upload. This is not evidence
of Auth startup, JWT endpoint/session behavior or key recovery after VM reboot.

Source inspection confirms existing native DB and Kafka credential files, Redis
password in its protected config, and the bucket-scoped S3 identity can be reused.
The Kafka public CA currently resides under its private root:kafka path; future
application TLS wiring must preserve hostname verification and provide only
public trust material to each application, without opening broker secrets.
Next metadata batch inspects Redis/S3/CA paths and proposed service accounts,
and obtains the still-missing local RMI transport response on current port 37663.
No credential contents or account changes are requested. Public hostname and
Azure DevOps organization/project URL were requested asynchronously for later
HTTPS/CI/CD steps. No runtime-secrets helper or application service was deployed
by this task. Phase 8 remains IN PROGRESS.

2026-11-02 Auth helper destination and VM preflight verified:
the supplied remote sha256sum for /home/azureuser/azure_auth_keys.py exactly
matches local SHA-256
51270f2166355f76b707ee3488c1776c50558125e65ffb610e28e3344615a75d.
The subsequent sudo python3 -I helper check returned PASS for the named VM,
root-only config directories and existing OpenSSL, with signing-key file absent.
The missing-helper obstruction is resolved; its earlier cause is not established.
Do not repeat the completed upload, hash or preflight as a separate checkpoint.

Prepared the next Ubuntu batch: init; init again to demonstrate retained keys
and the same public fingerprint; metadata-only stat of auth-signing.env. Init
includes its own preflight and protected readback. Stop on any failure. No
successful init output has been supplied, so key creation and on-VM crypto remain
pending. Auth startup, CI/CD, HTTPS, local RMI evidence and acceptance gates remain
open; Phase 8 stays IN PROGRESS. No helper code change or new test run was needed.

2026-11-02 Auth helper transfer discrepancy:
the user reports that scp reached 100%, but both Ubuntu check and init returned
Python Errno 2 for /home/azureuser/azure_auth_keys.py. Neither invocation ran the
helper, so no key creation, preflight or service change is verified. The local
source exists and is 8748 bytes. Transfer completion alone does not reconcile
the destination filename, connection target or the existing SSH session.
Prepared a corrected diagnostic handoff: explicitly addressed scp.exe upload,
fresh SSH sha256sum of that exact destination, and check in the existing VM
terminal only after the preceding steps succeed. Retain the already passing
local tests; no helper code change or redundant test run is needed. Review the
results before init. Phase 8 remains IN PROGRESS.

2026-11-02 Windows TCP result and independent Auth runtime preparation:
the supplied Test-NetConnection result is TcpTestSucceeded=False for
158.158.50.10:37663, from Wi-Fi 2 / private source 192.168.1.5; PingSucceeded=False.
The TCP connection failed on this source/path at this time. This is not proof of
universal NSG/firewall restrictions or of a local-only management connector.
The local bounded RMI transport result remains unreported; retain that check
before publication without blocking independent private runtime preparation.

Added scripts/azure_auth_keys.py: named-VM/root/directory guards, RSA-3072
generation through the existing OpenSSL binary, Java-compatible PKCS#8 private
and X.509 public encodings, and root:root 0600 auth-signing.env with ephemeral
generation disabled. Atomic creation never overwrites a file; valid existing
keys are retained and invalid existing files stop without rotation. Output is
limited to metadata and a public-key fingerprint. This neither starts Auth nor
wires its future systemd unit; no live key creation is claimed.

Validation: 11 focused tests passed locally, including Java 21 key loading and
sign/verify, matching-pair/container checks, preservation on repeated init and
invalid existing content, no-overwrite commit, metadata guards and suppressed
OpenSSL diagnostics. Windows CLI check correctly refused before VM file access.
POSIX metadata fixtures do not establish actual Linux permissions; VM check/init
must supply that evidence. The initial test run found a version-dependent error
message expectation for rejected PKCS#1 input; corrected the assertion to require
rejection, and all 11 tests then passed. No application build or release pass is
implied. Phase 8 remains IN PROGRESS.

2026-11-02 runtime/release and agent-marker inventory received:
the supplied output confirms /etc/sahha/services and /opt/sahha/releases are empty
directories. Agent .agent, .credentials and .service markers are all absent at
/var/lib/sahha-deploy/agent. The inspected runtime/release files and local agent
registration markers are absent; this does not establish remote DevOps project/
environment absence or future registration permissions. Retain the completed
metadata check. Only the local RMI probe and Windows source-specific TCP test on
current port 37663 remain unreported from this batch. No secret contents, service
changes or live deployment completed; Phase 8 remains IN PROGRESS.

2026-11-02 current listener and memory outputs received:
the user supplied the outstanding ss/free results. SeaweedFS PID 952 owns all
eight loopback TCP ports; PostgreSQL PID 992 binds 127.0.0.1:5432; Redis PID 718
binds IPv4/IPv6 loopback 6379. Kafka PID 710 binds IPv4-mapped loopback 9092/9093
and wildcard *:37663. The current extra-listener target is 37663, not 45313.
SSH binds wildcard IPv4/IPv6 22. This is socket evidence, not a fresh dependency
authentication/health test or proof of external exposure/restriction.

Memory output: 15 GiB total, 1.1 GiB used, 13 GiB free, 896 MiB buff/cache,
14 GiB available, no swap. The earlier units result remains recorded; no expected
application/Gateway/discovery/configuration/HTTP(S) listener appears in the supplied
snapshot. Apply explicit JVM/cgroup limits during runtime setup, without assuming
unbounded memory or adding swap as an unsolicited prerequisite.

Next three checks advance the current checkpoint and runtime preparation together:
bounded local JRMI transport handshake on 37663; metadata-only application/release
directory and agent-marker inventory; Windows source-specific TCP reachability
test of the same port. A 4e transport byte would not by itself establish JMX access
control. No Kafka restart, JDK install, network change or secret-value display is
requested. Do not repeat the completed ss/free/unit batch. Phase 8 IN PROGRESS.

2026-11-02 installed-unit inventory received (one result from the current batch):
the user supplied redis-server.service enabled/enabled as the only unit matching
the requested application/server/gateway/agent/proxy patterns. No matching Sahha
application, Azure Pipelines agent or Nginx unit was returned. This is a unit-file
inventory, not proof of process absence, configuration-file absence or Redis
runtime health. Retain it and request only the outstanding ss -ltnp and free -h
outputs. No setup or service changes made; Phase 8 remains IN PROGRESS.

2026-11-02 native deployment continuation:
the user accepted that Docker/Kubernetes are unnecessary for the agreed V1 and
requested continued work. Preserve the native Ubuntu/systemd/Azure DevOps plan.
The successful filtered Kafka runtime output is retained; no repeated JVM flag
query is necessary. Current socket output still has not been supplied, so the
extra management-listener port remains unknown for PID 710.

Prepared the next three-command Ubuntu batch: current TCP listeners with owners,
RAM/swap capacity, and installed application/agent/proxy unit files. These are
read-only checks and also establish inputs for JVM budgets and avoiding duplicate
runtime service creation. Unit inventory does not establish service health,
agent registration or absence of manually launched applications. No VM output,
new application configuration or deployment success is claimed. Public origin,
DevOps project inputs and final release/media gates remain open. Phase 8 stays
IN PROGRESS; review the actual batch output before dependent runtime changes.

2026-11-02 Kafka runtime output received and remaining deployment steps explained:
the supplied script succeeded for Kafka PID 710 and Ubuntu OpenJDK 21.0.12.1 at
/usr/lib/jvm/java-21-openjdk-amd64/bin/java. Selected management startup arguments
show jmxremote=true, authenticate=false and ssl=false, with remote/RMI port,
host, local.only and RMI hostname unset on the command line. Alternate management
configuration request and extra Java-options environment are both False. The
leading raise SystemExit source line is not a printed failure. This supersedes
the old JVM PID 714; no current ss or external reachability output was supplied,
so port 45313 must not be presumed current and the listener is not marked resolved.

Reviewed primary OpenJDK connector/socket source. The flags are consistent with
local management defaults; they do not establish effective live system settings,
Kafka broker TLS/SCRAM configuration or external exposure. No JDK installation,
service restart or security-setting change was made or requested for diagnosis.

The user asked to understand remaining work. Recorded a plain-language delivery
map: listener review; private application configuration and fixed JWT keys;
existing agent registration/service; GitHub-to-Azure-DevOps build/test/artifact/
promotion; supervised application startup/migrations; HTTPS frontend/Gateway/
WebSocket publication; full synthetic workflow/denial, recovery and rollback
acceptance; then presentation media. Retain previously verified infrastructure
and inspect live state before configuring steps that might already exist.
Known booking-retry-after-reschedule acceptance work remains explicit. Domain
and DevOps inputs, final release and captures stay open. Phase 8 IN PROGRESS.

2026-11-02 deployment resumed at the user's requested last checkpoint:
the user switched from presentation work back to completing deployment, then
explicitly asked to check where work last stopped and continue there. The last
supplied deployment output is the October 25 post-restart SeaweedFS success
(PID 3592, enabled/active, no automatic restarts, all eight listeners on loopback),
followed by the missing matching jcmd stop. No management-status query ran.
Kafka PID 714's wildcard 45313 listener remains unidentified in the saved evidence.

Retain completed storage/database/Redis/Kafka setup. Resume with three read-only
Ubuntu checks: current Kafka unit PID/state, current listener sockets, and guarded
whitelisted management startup/runtime metadata without jcmd. Do not assume
the recorded PID/ephemeral port is unchanged. Then identify the actual transport
and source-specific external reachability before the publication gate. No JDK
installation, service restart, credential rotation or network-rule change is
needed merely to perform this diagnostic. Independent application preparation
may proceed without treating unresolved flags as an established exposure.

Re-read the deployment guide, runtime-profile source and last checkpoint. Direct
agent SSH to the recorded IP again failed with connection-level Permission denied;
no remote command ran and no new VM state is established. Existing shell tooling
and connected tools do not provide usable Azure deployment access; a plugin
search returned no suitable Azure DevOps capability. Asked for public hostname
and DevOps organization/project inputs asynchronously. Continue through the user's
working SSH terminal in the saved three-command format. Full native application,
Azure DevOps CI/CD, HTTPS and acceptance scope remains active. Presentation media
work stays open for after verified deployment. Phase 8 remains IN PROGRESS.

2026-11-02 complete school brief received and presentation content rebuilt:
the user supplied both local JPEG paths. Read both images: introduction; project
context with company, problem, existing-baseline critique, proposed solution and
method; actors and functional/non-functional requirements; technologies and their
justification; architecture/design; implementation/demo; results, skills and
perspectives. All 18 visible content bullets are now known. Sections 1–3 are no
longer missing. The ten-minute limit is explicit; final lines below mail controls
are still partially obscured and no separate Q&A allowance is assumed.

The user supplied the host profile: a small startup developing custom web
applications on demand, and requested professional wording. Described Peregrine
IT as a small startup specialising in custom web applications tailored to client
needs, with the already confirmed Bekalta location, supervisor and internship
dates. Stored the user-sourced profile in internship_details.json. No staffing,
client names, founding date, achievements or broader business claims were added.

Replaced the rejected twelve-slide content with 18 concise main slides and eight
hidden appendices per language. Each of the 18 brief bullets maps to actual main
content in requirements_coverage.json and the generated requirements matrix.
The existing-baseline study is grounded in the documented initial React prototype,
not an invented external market/company audit. The introduction, company, problem,
proposed solution, incremental method, needs, technology reasons, architecture
and sequence now directly follow the school topics. Results address internship
work and contribution rather than operating timestamps. Technical detail remains
supporting material. Kept the approved palette, typography, motifs and soft frames.

Revised timing: 540 seconds including a 120-second short demonstration, plus a
60-second buffer inside 600 seconds. The complete eight-use-case recording remains
separate (375 seconds of chapter budgets, excluding operations). Updated capture
planning and both professional speaking scripts. English/French notes contain
694/759 spoken words excluding the demo across 420 allocated seconds; these are
script budgets, not a measured rehearsal. Real images, recording, release metadata
and final cloud/whole-application acceptance remain pending and explicitly labelled.

Current source exports use Sahha_Presentation_EN_Requirements and
Sahha_Presentation_FR_Requirements, with full 26-page PDFs and 18-page main PDFs.
Additional image-slide compatibility copies preserve each checked PNG. New Desktop
delivery folder is C:\Users\LENOVO\Desktop\Sahha-Presentations\Requirements-Revision.
It contains both variants/languages, PDFs, HTML, full text, notes, split previews,
coverage, timing, validation and a combined ZIP. Earlier drafts are superseded;
no previous user file was overwritten by the new delivery folder.

Verification: 18/18 visible content requirements mapped with matching slide IDs
and timing in EN/FR; 52 editable slides match preview text and notes; both complete
PDFs have 26 pages and both main PDFs have 18; layout, shape/text bounds, color
pairs, reduced motion and main/appendix navigation pass. All four 26-slide PPTX
variants open in the SDK with zero schema errors. Both compatibility decks contain
26 byte-identical PNG sources each. All 25 Desktop delivery-copy hashes match and
ZIP CRC passes. Visual review of the main content and supporting contact sheets
passes. Native PowerPoint acceptance remains separately unverified: the prior
native failure was missed by schema checks. No app/VM/CI release changed, and
Phase 8 remains IN PROGRESS. Next: obtain genuine release-identified demo media.

2026-11-02 presentation content rejected; requirement-based correction:
the user states that the deck does not answer the requirements in the earlier
screenshots. Treat the content as rejected, retaining the approved visual style.
Review identified an excessive emphasis on technical status/security, insufficient
explanation of developed features, a results slide dominated by build/VM checks,
and an unverified mapping of the opening to unknown school sections 1–3.

The available school screenshot begins at section 4. Its actual architecture,
design-diagram, implementation, demo, results, skills and perspective bullets
are retained verbatim in the coverage mapping. Asked for the missing section
1–3 text while independently rewriting every confirmed topic in EN/FR. Created
content-review/REQUIREMENTS_MATRIX.md, REWRITE_EN.md and REWRITE_FR.md, with direct
answers about the project layers/choices, meaningful design diagrams, concrete
functions by user responsibility, the connected demo journey, internship work
and results, acquired skills and future improvements. Shift internal operating
checks to supporting evidence. Source facts come from PROJECT_CONTEXT, the
existing report and recorded phase acceptance; do not invent company activity,
formal methodology, measured outcomes or completed deployment/media.

The content rewrite has seven matching section IDs in each language and covers
all seven visible subject bullets. It remains text-only for the confirmed
sections; no final rubric-compliance or completed presentation is claimed.
Update the deck opening and exports once the missing source requirements arrive,
rather than generating another guessed full presentation. Real screenshots/video,
final release acceptance and native opening confirmation remain open. Phase 8
stays IN PROGRESS. Next: receive sections 1–3 and complete the full content mapping.

2026-11-02 native PowerPoint repair/close failure and rebuilt packages:
the screenshot confirms PowerPoint found a problem with content in the actual
Sahha-English.pptx, and the user reports that Repair closes it. This is a native
opening failure despite the previous SDK zero-error result; withdraw any implied
native-acceptance conclusion from structural validation. No document-control
session or running PowerPoint instance is accessible to this execution session.

Replaced the minimal package writer with a complete standard container from the
MIT-licensed python-pptx default template, plus its full notes-master template.
Fetched official source files through the connected GitHub tools, pinned blob
SHAs/attribution and retained the license under scripts/presentation_templates.
The rebuilt package preserves standard master/layout/theme/view relationships,
complete note placeholders, correct package-control namespaces, slide metadata
and current personal attribution. Native text, speaker notes, slide order and
eight hidden appendices per language are retained. The exact original repair
trigger is not established; full notes/master structure is a compatibility
improvement rather than a proven single-cause diagnosis.

Added build_presentation_compatibility.py: an additional 20-slide image-based
deck in each language uses the checked PNGs with no embedded note structures.
These copies preserve appearance; their slide text is not editable. Kept the
editable variants and standalone speaking notes. Preserved the failed Desktop
originals in the private repair state folder; refreshed Desktop delivery files,
README, manifests and combined ZIP, retaining any locally changed copy.

Validation: both editable exports pass text/preview and note-body round trips,
language/appendix checks, all 40 previews/full PDFs and both 12-page main PDFs.
All four rebuilt packages open in the SDK and have zero schema errors. Both
compatibility decks have one PNG per slide with byte-identical preview sources,
preserved order/hidden flags and ZIP/relationship integrity. Desktop hashes and
ZIP CRC checks pass. Native PowerPoint opening still requires the user check;
do not mark this defect resolved solely from the same schema validator. No Office,
Trust Center, execution policy or file-association setting changed; no app/VM
deployment work or media capture is declared complete. Phase 8 stays IN PROGRESS.

2026-11-02 presentation opening report and local delivery fallback:
the user reported that it will not open, without an exact error or confirmation
whether this concerns the chat link, PowerPoint or PDF. Requested that distinction
and continued independent read-only checks. All four previously linked files
exist and are nonempty. Located Microsoft's Open XML SDK 2.5.4728.0 already
installed with Office and validated both complete 20-slide PPTX files read-only:
zero schema errors. Stored the actual result in
docs/internship/presentation/openxml_validation.json. No malformed package or
specific cause is established; native PowerPoint UI/rendering remains unverified.

Created C:\Users\LENOVO\Desktop\Sahha-Presentations with short-name English and
French PPTX, 12-page PDFs, complete PDFs, standalone HTML and notes. All ten
delivery copies match source SHA-256 hashes. Added opening instructions, manifest,
validation evidence and a CRC-checked ZIP. The original sources/content and
captures remain unchanged. Provide Win+R / direct-folder instructions so opening
does not depend on a chat link. No Office/file-association or execution-policy
setting changed. A temporary on-disk validator script was not permitted by the
existing script policy and was removed; allowed read-only interactive validation
commands produced the recorded result without changing that policy. User-side
opening and the exact failure remain pending; Phase 8 stays IN PROGRESS.

2026-11-02 school brief and bilingual presentation drafts (user-directed):
the supplied screenshot shows section 4 (architecture/design), section 5
(implementation/application demo), conclusion (results, skills, improvements)
and a ten-minute total. Sections 1–3 and the obscured bottom instructions remain
unknown. The user explicitly requested both English and French; no language
choice is pending. The opening context/problem/objective proposal is provisional
against the incomplete brief, not an inferred school requirement.

Built en/Sahha_Presentation_EN_Draft and fr/Sahha_Presentation_FR_Draft under
docs/internship/presentation, each with 12 main slides, eight hidden appendix
slides, native diagrams/editable text, language-specific embedded speaker notes,
matching HTML, full 20-page PDF and 12-page main PDF. Retained the approved visual
style and original 22-layout library. Added BRIEF_AND_TIMING.md, matching speaking
scripts, machine-readable route and a 165-second short-video edit plan. Complete
eight-use-case chapter budgets still total 375 seconds and remain a separate
recording deliverable. All media, capture provenance and release evidence stay
pending; no simulated screenshot or video is presented as genuine evidence.

Both routes budget 540 seconds including the 165-second video, plus 60 seconds
of buffer inside the 600-second limit. This is a budget; no measured rehearsal
is claimed. Results distinguish repository acceptance, the local frontend build,
prior VM storage evidence and open Azure application/CI/CD/HTTPS acceptance.
Personal contribution/skills wording awaits the user's final review.

Validation: both 20-slide packages pass ZIP/XML/relationship checks and native
text/preview matching, 20 note-body round trips and eight hidden-appendix flags
per language. All 40 slide previews and full PDF pages, both 12-page main PDFs,
text/shape bounds, main/appendix navigation, reduced motion and semantic color
pairs pass. Visual review of all four split contact sheets passes. EN/FR slide
IDs/timing match; video chapters are contiguous and cover exactly 165 seconds.
A 22-slide theme export regression check passes after optional notes/hidden-slide
support was added to the shared writer. Desktop PowerPoint rendering remains
unverified under the existing COM limitation. No app/VM/pipeline state changed;
Phase 8 remains IN PROGRESS. Next: reconcile the opening with brief sections 1–3.

2026-11-02 presentation design refinement (user-directed):
the user approved the visual direction and requested a smoother style, restrained
background motifs and more pages. Expanded the library from ten to 22 layouts,
with rounded frames, low-opacity native vector rings/connection marks/dots,
manual-advance PowerPoint fades and a reduced-motion-aware HTML crossfade.
Retained the approved palette/fonts and all subject/media placeholders. Added
outline, comparison, priorities, timeline, component, paired-capture, detail,
statement, wide-diagram, measurement, next-step and appendix compositions.

Current artifacts are Sahha_Visual_Theme_v2.pptx/.pdf/.html in
docs/internship/presentation/design, plus full and split contact sheets. The
original PowerPoint is retained. Verified all 22 preview slides and PDF pages,
16:9 geometry, text/shape bounds, semantic color pairs, navigation and reduced
motion. ZIP/XML/relationship checks and PPTX/SVG text matching pass; each slide
has a native fade. Visual review of both contact sheets passed. Native desktop
PowerPoint rendering remains unverified because the existing COM limitation
persists; actual app screenshots/video and final subjects remain pending.

Answered the user's Canva cost question using the official Canva connection
guide: Canva Free can connect; selected paid actions still require an eligible
plan. No purchase, installation, connection or Canva editing is claimed. Local
presentation work does not depend on the optional integration. Phase 8 remains
IN PROGRESS; next task is to apply the user's subjects to this revised theme.

2026-11-02 presentation delivery and visual-system work (user-directed):
the user extended delivery to tomorrow and added a full presentation containing
screenshots and video captures of use cases. Exact time/language and deployment
access/domain await reply. The user will supply the subjects and explicitly
requested layout/colors first. Keep full deployment/CI/CD active; this additional
work does not authorise omitted deployment gates or mock screens as live evidence.

Created ten subject-neutral templates under docs/internship/presentation/design:
native editable PPTX, SVG/HTML, Chrome-rendered PDF/PNGs, overview and style guide.
Palette follows Sahha's ink/mint identity with ivory, deep teal and sand/copper;
typography is local Georgia/Arial. Templates cover title, section, content,
diagram, screenshot, actor/action/result, video, evidence and closing. All media
is explicitly placeholder; actual use-case captures remain pending. The earlier
deck_en.json is provisional content and does not lock the user's subjects.

A disposable Chrome recording fixture converted to 1280x720 H.264 MP4 using the
installed FFmpeg in a project-private encoder cache. This is tooling validation,
not a Sahha use case or deployed recording. No app/global browser cache changed.
Existing English report/diagrams and acceptance tooling remain reusable.

Applied plugin-management for the requested recommendations. Optional Canva was
suggested; installation/connection is unconfirmed and does not block local work.
No website-layout skill is applied. PowerPoint is installed but COM activation
is unavailable (0x80070520), so native package structure/editable shapes and
Chrome visuals are checked separately; desktop PowerPoint rendering is pending.
Final subjects, live screenshots/video, content assembly and full deployment
acceptance remain pending. Phase 8 stays IN PROGRESS.

2026-11-02 deadline feasibility review (user requests completion tonight):
the existing approved scope remains native application deployment plus Azure
DevOps CI/CD on the same VM. Do not silently substitute a manual application
release or defer CI/CD without a user scope decision. Prior database/Redis/Kafka/
SeaweedFS evidence is retained; no fresh November 2 VM state is established.
The October 25 listener-identification results remain unreported and must be
included in the network/publication gate, without blocking independent runtime
configuration preparation.

Review found no deployment profiles, application systemd definitions, reverse
proxy configuration or pipeline YAML in the local source inventory. The connected
default-branch GitHub root listings also have no pipeline root files; this is not
an exhaustive claim about every remote branch or Azure DevOps UI configuration.
Saved records leave agent registration/service, bounded release promotion,
runtime signing keys/service secrets, application integration, HTTPS routing and
release acceptance open. Domain, DevOps organization/project, hosted build access
and the exact Tunisia-time deadline were requested; no credentials are requested.

Fresh local checks: frontend npm.cmd run build passed TypeScript and Vite
production bundling. A Java 21 Maven package preflight with tests skipped could
not begin compilation: offline resolution lacked the required Boot parent, and
the normal attempt failed Maven Central access with Permission denied: getsockopt.
This is unresolved dependency/network access, not an established source-code
failure or a backend test result. Direct SSH to the recorded VM likewise failed
at connection-level Permission denied before remote execution. Logs are under
infrastructure/.state/deployment-20261102/. No runtime or Azure resource changed.

Critical path: establish source/access/DNS and fresh host state; prepare reviewed
VM profiles, fixed signing keys and per-service secret/OS isolation; implement
and validate the GitHub-to-Azure-DevOps build/artifact/deployment path; complete
HTTPS/frontend/Gateway/WebSocket routing; then verify synthetic workflow/denials,
restart/reboot recovery and rollback. Use tested bulk handoffs to reduce manual
overhead while keeping the guided workflow and security boundaries. A working
demo tonight is conditional on readiness and live results; full completion is
not promised and no application/release gate is marked complete. Phase 8 stays
IN PROGRESS.

2026-10-25 post-restart storage passed; JVM diagnostic unavailable (supplied output):
SeaweedFS is active/running and enabled as new PID 3592 with NRestarts=0 and
MemoryCurrent=116064256 bytes (about 110.7 MiB). All eight weed listeners remain
127.0.0.1 and belong to PID 3592, establishing the post-restart service/socket
checkpoint. Kafka remains PID 714 with loopback 9092/9093 and wildcard *:45313.
The guarded JVM query stops at Matching JDK diagnostic tool is unavailable:
no ManagementAgent.status operation ran and no JMX status was established.
This does not invalidate storage or establish Kafka authentication failure.

Use existing tools only: a whitelist of Kafka JVM command-line properties and
Java release metadata (not full arguments/environment); a seven-byte, bounded
loopback JRMI transport handshake (no remote invocation); and a Windows TCP
connection test to the recorded VM address/port. OpenJDK 21 defaults to a local
management connector that may use a wildcard socket yet reject remote peers.
That is a candidate explanation, not a conclusion about this VM; runtime/flags,
protocol and actual source-specific reachability still require the next outputs.
Startup flags are not a full live system-property dump; extra Java-option
environment or alternate management configuration is reported only as booleans.
No JDK package installation, Kafka restart, firewall/NSG change or agent start is
requested. Local syntax, safe-output and handshake-fixture checks pass; no live
VM or external connection test was executed by the agent. Phase 8 stays IN PROGRESS.

2026-10-25 SeaweedFS retained-data restart/cleanup passed (user-confirmed):
the user replied correct next after the three-command service restart, retained
object verification and owned-object cleanup batch. Record matching bytes after
a controlled SeaweedFS restart and cleanup's expected object-absence/state-removal
check as user-confirmed; raw PASS output and the new PID were not supplied.
This closes the service-restart synthetic-storage checkpoint by user report.
Actual VM reboot recovery, the real File Service SDK/runtime integration and
broader Phase 8 acceptance remain open. Do not rerun prepare/cleanup or rotate keys.

Prepared three read-only checks: post-restart SeaweedFS properties, all current
TCP listeners, and a narrow Kafka ManagementAgent.status query. The JVM query
uses systemd's current nonzero Kafka MainPID, confirms kafka.Kafka in that
process's command line without printing it, selects jcmd from the same JDK and
runs only the low-impact status operation as kafka. It prints only explicit
agent/connection/host and selected JMX binding/security properties, suppressing
connector URLs, credential properties, full arguments and raw errors.
Kafka's upstream launch defaults include management flags, so JMX is a candidate
explanation for *:45313, not yet a VM-established conclusion or exposure finding.
No Kafka restart, management-agent start/stop or configuration change is requested.
Local syntax/filter/target-guard checks pass; actual VM diagnostics are pending.
Phase 8 stays IN PROGRESS.

2026-10-25 signed storage preparation passed (user-confirmed):
the user replied correct after the helper upload, prepare mode and follow-up
service-state batch. Record signed upload/download, anonymous object denial,
wrong-key denial, signed foreign-bucket denial and retained synthetic-object
creation as user-confirmed; raw helper output was not supplied. The follow-up
active/running PID 2993 and NRestarts=0 are also user-confirmed against the
previous raw baseline. Do not infer persistence from those pre-restart checks.

Prepared the next three commands: restart only seaweedfs.service, wait five
seconds for component startup then run verify against the existing object,
and run cleanup only after verify passes. The existing helper/state and exact
credential pair are reused; prepare/upload are not repeated. A slow or failed
startup/readback must stop before cleanup so retained evidence remains available.
The wait is not a readiness assertion: verify must actually return matching bytes.
All helper tests and the real-curl fixture already passed; only handoff syntax
is rechecked for this unchanged helper. Actual VM restart/readback/cleanup,
post-restart service properties, full VM reboot recovery, real File Service SDK
integration and Java wildcard-listener identification remain pending.
Phase 8 stays IN PROGRESS.

2026-10-25 SeaweedFS runtime/listener/anonymous checks passed (supplied output):
the service is active/running as PID 2993, NRestarts=0, started at
2026-10-25 08:25:49 UTC, with MemoryCurrent=29859840 bytes (about 28.5 MiB).
All eight intended TCP listeners belong to weed PID 2993 and bind 127.0.0.1:
8333, 9333, 18080, 18888, 18333, 19333, 28080 and 28888. No additional weed
TCP listener appears in the supplied all-listeners output. Unauthenticated S3
root GET returns HTTP 403. These live checkpoints pass from supplied evidence;
signed credentials, object bytes, foreign-bucket scope and persistence are not
inferred from them.

The same socket output shows Java PID 714 owning loopback Kafka 9092/9093 and
a wildcard listener *:45313. Its purpose and effective network exposure remain
unverified. Record a separate follow-up to identify that listener and assess its
binding/NSG boundary; do not label it JMX or change/stop Kafka without evidence.

Added scripts/azure_storage.py: fixed loopback S3 endpoint/bucket, root-only
operator execution, existing credential readback and native curl SigV4 signing.
Credentials are passed via curl's stdin configuration, never command arguments
or a new credential environment. Curl defaults/proxies/redirect following are
excluded and time/response-size bounds apply. The helper checks signed byte
roundtrip, anonymous and wrong-key object denials, and a signed foreign-bucket
HEAD denial. It creates the intended bucket only if absent and retains one
uniquely marked synthetic object plus root-only non-secret probe state for the
subsequent restart check. Repeat prepare refuses existing state. Verify is
read-only; cleanup accepts only the marked synthetic path/payload, verifies
object absence and removes its own state, never deleting a bucket or unrelated
objects. Failed checks retain the state for diagnosis/recovery.

Validation: all 12 test_azure_storage.py contracts pass, including denial failures,
corrupt byte detection (including CRLF changes), unrelated-object preservation,
repeat refusal, secret-output suppression and credential argument separation.
A disposable loopback fixture independently verified actual native curl SigV4
signatures and completed prepare/verify/cleanup with expected three denials.
Evidence: infrastructure/.state/seaweedfs-validation/storage-probe-validation.json.
This is local synthetic fixture evidence, not actual SeaweedFS/Azure acceptance.
The VM upload/prepare, controlled restart/retained verification/cleanup, VM reboot,
real File Service SDK integration and Java wildcard-listener review remain open.
Phase 8 stays IN PROGRESS.

2026-10-25 SeaweedFS initial startup passed (user-confirmed):
the user replied correct after verify/reload, enable --now and the selected
state/identity/memory readback. Record loaded/enabled, active/running, nonzero
MainPID, seaweedfs user/group, NRestarts=0 and the intended memory limits as
user-confirmed. Raw output, the numeric PID and actual memory usage were not
supplied. This confirms the initial startup checkpoint by user report only;
it does not establish stable sockets, authentication or object persistence.

Prepared three read-only checks: follow-up service state with start timestamp,
restart count and memory use; all listening TCP sockets so unexpected SeaweedFS
ports are visible; and a bounded unauthenticated GET to loopback S3 with the
response body discarded. Expect active/running, NRestarts=0, the eight configured
SeaweedFS TCP ports bound to 127.0.0.1, and HTTP 403. Existing infrastructure
listeners are also displayed and are not restarted or altered. HTTP 000 or a
connection/timeout error is not an access-denial pass. HTTP 403 checks only this
anonymous request; signed access, bad-key/foreign-bucket denial, object roundtrip,
restart persistence and VM reboot recovery remain separate pending gates.
Local Bash syntax passes; no live request or VM command was executed by the agent.
Phase 8 stays IN PROGRESS.

2026-10-25 SeaweedFS port preflight passed (supplied VM output):
the requested eight-port ss query returned only its column header, with no
listeners. This verifies availability of the checked ports at that instant.
The preceding unit-creation and systemd-analyze outputs were not separately
supplied, so do not infer their success from the port result. The next batch
gates daemon-reload on a successful unit verification, then enables/starts only
seaweedfs.service and reads selected non-secret service properties.

Expected initial state is loaded/enabled, active/running, nonzero MainPID,
User/Group seaweedfs, NRestarts=0, MemoryHigh=805306368 and MemoryMax=1073741824.
These are expectations, not supplied results. Startup/boot enablement, stable
process behavior, live sockets, authentication/denials, object roundtrip,
persistence and reboot recovery remain pending. No VM command was executed by
the agent. Local Bash syntax validation passes; no Linux runtime result is
claimed. Phase 8 stays IN PROGRESS.

2026-10-25 S3 authentication-file preparation passed (user-confirmed):
the user replied correct after the three-command creation/metadata batch.
Record /etc/seaweedfs root:seaweedfs 0750 and s3.json root:seaweedfs 0640 as
user-confirmed; raw output and secret values were not supplied. The generated
bucket-scoped credentials are retained. This does not establish active S3 auth.

Prepared a three-command systemd batch: exclusively create a root-owned 0644
seaweedfs.service, verify it with systemd-analyze, and inspect all eight intended
TCP ports for conflicts. The unit runs the existing 4.48 binary as seaweedfs,
uses /var/lib/seaweedfs for volume/master/filer metadata, and explicitly binds
127.0.0.1. HTTP ports are 8333/9333/18080/18888; gRPC ports are
18333/19333/28080/28888. Unused Iceberg, Lance and IAM APIs are disabled.
The unit references the existing S3 file without embedding credentials, captures
logs on stderr, limits memory with GOMEMLIMIT=768MiB/MemoryHigh=768M/MemoryMax=1G,
restricts persistent writes to its data directory, uses private temp/devices and
adds localhost-only IP filtering. IP filtering is defense in depth; support and
effective runtime behavior still require VM checks. No new data directory,
credential rotation, application startup or Azure resource is introduced.

Local checks cover Bash syntax, unit/ExecStart structure and port/flag intent,
complete heredoc capture, and refusal to overwrite an existing unit. They do not
run Linux systemd-analyze or establish live isolation/readiness. VM unit creation,
verification/port results, reload/start/enablement, actual socket bindings, S3
positive/negative checks, restart persistence and app handoff remain pending.
Phase 8 stays IN PROGRESS.

2026-10-25 SeaweedFS existing-state inventory reviewed (supplied VM output):
systemctl lists zero unit files matching seaweed/weed names. The process query
for weed/seaweedfs prints no matching process. The bounded maxdepth-4 filename
search under /etc, /opt, /home/azureuser and /var/lib/seaweedfs prints no matches
and no errors in the supplied transcript. Together with the prior stat errors,
this confirms the expected S3 paths are absent and no matching service, process
or candidate configuration was found in the checked inventory. It does not prove
absence under arbitrary names or outside the searched depth/directories.

Proceed with the previously validated three-command S3 configuration batch;
no reinstall of the binary, account recreation or data-directory reset is needed.
The exclusive creation guard remains, preserving an unexpectedly existing file.
Creation/metadata output, systemd configuration, live S3 checks and persistence
remain pending. No VM mutation was executed by the agent. Phase 8 stays IN PROGRESS.

2026-10-25 expected S3 configuration path absent (supplied VM output):
sudo stat reports No such file or directory for both /etc/seaweedfs and
/etc/seaweedfs/s3.json. This verifies absence at those exact paths only; it does
not establish absence of an existing configuration elsewhere, a service unit,
or a running process. The JSON inspection at the missing path is redundant and
is skipped. Next read-only inventory covers matching unit names, process names
without arguments, and candidate filenames under bounded relevant directories.
No credential creation, account changes, storage startup or deletion is requested
before reviewing that inventory. Phase 8 remains IN PROGRESS.

2026-10-25 existing-state correction (user-directed):
the user believes the S3 configuration steps may already have been completed
and requested inspection. The saved records establish a prepared creation
batch and local dry-run checks, not absence on the VM. Defer the creation
batch until existing state is established; preserve any existing credentials.
An agent read-only SSH attempt using the recorded key/address, strict host
verification and noninteractive authentication failed before connection with
ssh: connect to host 158.158.50.10 port 22: Permission denied. No remote
command ran; this does not establish a missing file or failed SSH credentials.
Prepared three read-only Ubuntu checks for file metadata, JSON identity/action
summary and credential-presence booleans without secret values, and matching
service-unit inventory. VM results are pending. Phase 8 remains IN PROGRESS.

2026-10-25 SeaweedFS installation checks passed (user-confirmed):
after the installed-version, account-record and filesystem-metadata checks,
the user confirmed that SeaweedFS is correct and requested continuation.
Treat the 4.48 installed binary, non-login account and protected persistent
directory as user-confirmed; raw command output and numeric UID/GID were not
supplied. This does not establish a running storage server or authenticated S3.

Prepared a three-command batch to create /etc/seaweedfs as root:seaweedfs 0750,
generate independent S3 credentials in an exclusively created root-managed
s3.json, and inspect metadata without printing credentials. The one identity
has Admin:sahha-medical-files only, preserving the File Service's existing
head/create-bucket workflow while restricting its storage scope. The file is
initially root-only 0600 and becomes root:seaweedfs 0640 after writing; an
existing file is refused rather than overwritten or rotated. No anonymous
identity or local-development credentials are used.

Local validation covers Python/Bash syntax, JSON/credential shape, one-bucket
scope, no secret output, exclusive creation and unchanged contents on a repeat
attempt. Linux ownership/mode, actual creation, loopback listeners, systemd
isolation, authenticated S3, persistence and application handoff remain VM gates.
No VM command, service startup or new Azure resource was executed by the agent.
Phase 8 remains IN PROGRESS.

2026-10-18 Kafka provisioning/live verification passed (supplied VM output):
the repaired verify run reports Plan: 0 new topics, 0 new service identities,
0 missing ACL entries. All eight service logins and cluster-administration
denials pass. The eight foreign-topic write denials, service publish/consume
roundtrip and foreign-group denial pass, followed by the exact final Kafka
application provisioning/checks PASS. This closes the operator provisioning and
live-check checkpoint for the existing eight topics/identities/35 scoped ACLs.
The helper's final ACL check and synthetic cleanup path completed without a STOP;
do not infer a separate raw resource inventory or new cluster counters.

Kafka no longer needs setup/retry commands. Per-service Spring Boot credential
handoff and real domain event workflows remain deployment/integration work;
VM reboot recovery and Phase 8 release exits remain open. All 19 local helper
tests passed in the preceding repair task; no code changed or repeated test run
is necessary for this supplied-success checkpoint.

Historical 2026-10-18 installation handoff (user-confirmed on 2026-10-25):
resume the preserved SeaweedFS 4.48 staging path
/home/azureuser/sahha-seaweedfs-4.48.u9JNnC/weed. Installation/account/data-folder
results were not supplied before Kafka was prioritized. Prepare three Ubuntu
commands: root-owned executable installation, account lookup/create if absent,
and service-owned persistent-directory creation. An existing seaweedfs account
is preserved and displayed rather than deleted/recreated. Binary/account/file
metadata and storage configuration/startup/authentication remain pending.
No local app service or new Azure resource was started. Phase 8 stays IN PROGRESS.

2026-10-18 Kafka helper ran on VM; consume assertion failed (supplied output):
all eight auth/clinical/communication/file/notification/organisation/patient/
scheduling login and cluster-administration denial lines are PASS. The helper
then reports STOP: Synthetic service consume failed. This resolves the earlier
execution ambiguity: the VM helper did run. It does not establish final message
roundtrip/group-denial/cleanup acceptance or overall Kafka provisioning completion.
The successful service lines also follow the helper's complete ACL/topic checks;
this is code-path evidence, not a separately supplied full resource inventory.

Found a deterministic verifier defect in the Kafka 4.3.1 CLI interaction:
deprecated consumer.config/consumer-property aliases print notices to stdout,
which the strict single-payload assertion rejects. Upstream ConsoleConsumerOptions
source confirms this; the observed stop alone does not prove that the actual
message was received. Corrected the helper to use command-config/command-property
for producer and consumer calls, retaining exact payload and denial checks.
No broker settings, passwords, permissions or data were loosened to fix the test.

Added a regression model of CLI notice emission. Before the fix, the dedicated
test failed and the existing full verification model raised the same consume
STOP. After the fix, all 19 local unittest cases pass. Validated a small guarded
VM patch: exact expected occurrences required, Python syntax compiled before
write, corrected result equals repository helper, and unexpected input is left
unchanged. Bash syntax also passes. Evidence:
infrastructure/.state/kafka-tls-validation/cli-repair-validation.json.
Prepared three commands: preserve helper backup, patch only its CLI flags, then
run verify (not apply). Refreshed the complete paste artifact with corrected
source for future fresh handoffs. Actual VM repair/message/group/final-PASS results
remain pending. Existing accounts/passwords/business topics are retained; no local
service starts, certificate/reformat round or further SeaweedFS step is requested.
Phase 8 remains IN PROGRESS.

2026-10-18 user requested the full Kafka script directly in chat:
the user explicitly wants to paste/run the provisioning helper and finish Kafka
before continuing SeaweedFS. This resolves the delivery-format ambiguity; no
successful VM apply run is assumed. Prepared one Bash heredoc block that writes
/home/azureuser/azure_kafka.py and runs its apply mode only if writing succeeds.
The block contains the exact tested scripts/azure_kafka.py source; the quoted
delimiter stays in column one, preserving Python indentation and literal secret
provider references. No SCP upload or repository checkout is needed on the VM.
This full-script request supersedes the three-command format for this handoff.

Added non-secret progress at preflight and every five installed ACL entries to
make the multiple CLI operations visible. All 18 local tests pass after this
change. Python parsing, Bash wrapper parsing, delimiter placement and exact
embedded-source equality passed. Paste artifact:
infrastructure/.state/kafka-tls-validation/paste-kafka-setup.sh (473 lines).
The artifact contains code only, no real credentials. No VM command was executed
by the agent and no local app process was started. Live setup/verification and
runtime credential handoff remain pending; Phase 8 remains IN PROGRESS.
SeaweedFS's supplied archive/version checks are retained. Its system-install
commands are not marked executed and further storage work waits for Kafka PASS.

2026-10-18 SeaweedFS archive and binary version passed (supplied VM output):
the SHA-256 check reports OK for
/home/azureuser/sahha-seaweedfs-4.48.u9JNnC/linux_amd64.tar.gz. The extracted
binary reports version 30GB 4.48 530be3e37337488ecc34d58441e0bc476e121c93
linux amd64. This verifies archive integrity, extraction and version execution;
it does not start storage or show a 30GB disk allocation.
Prepared a three-command batch installing /opt/seaweedfs-4.48/weed as root:root
0755, creating seaweedfs as a non-login system account/group and creating
/var/lib/seaweedfs as seaweedfs:seaweedfs 0750. Command syntax is checked locally;
actual VM creation/metadata results remain pending. Independent S3 credentials,
loopback/systemd configuration, live storage/persistence and app integration are
still open. The separate question about whether Kafka apply ran is pending;
storage preparation can continue independently and does not establish Kafka
application provisioning. All 18 local helper tests were rerun successfully.
Phase 8 remains IN PROGRESS; no local service or new Azure resource was started.

2026-10-18 Kafka evidence clarification after test-script location request:
the user asked where the script for the "remaining 18 local tests" is located.
Confirmed scripts/test_azure_kafka.py and scripts/azure_kafka.py exist and reran
all 18 local tests successfully (18 tests, OK). These are portable helper tests,
not 18 outstanding VM checks. The earlier "it passed correctly" was interpreted
as a VM apply result without explicit command/final-PASS confirmation. That
interpretation is now uncertain: bundled VM application topic/account/ACL
provisioning must remain unverified until the user confirms the actual apply run.
Previously established Kafka foundation/SASL evidence is unchanged. Asked whether
the VM helper returned its final PASS; no destructive rerun/rotation requested.
Storage architecture/disk/port evidence remains valid; SeaweedFS download and
runtime outputs are still pending. Phase 8 remains IN PROGRESS.

2026-10-18 storage preflight passed (supplied VM output):
uname reports x86_64. The /var/lib filesystem is /dev/root with 61G total,
3.9G used, 58G available and 7% usage. The supplied socket query contains only
headers: no TCP listeners on 8333/9333/18080/18888/19333/28080/28888 at that time.
Architecture, free-space and intended-port checks pass; no storage daemon has
been installed or started by this work.

Selected upstream SeaweedFS 4.48 for the VM, preserving local Windows 4.41.
Reviewed the official latest-release redirect, release assets/digests and
version-command source. Pinned linux_amd64.tar.gz and its published SHA-256
4a7d108384d044d95212d1342cdda9533fa55842c1c9b41f606ca3c8a9561124.
Prepared three single-line Ubuntu commands: fresh private directory plus HTTPS
download, SHA-256 check, then extraction/version only after a matching digest.
Commands run without sudo and do not install/start a system service. Actual
download, hash and Linux binary execution remain pending. Command syntax is
checked locally; live storage authentication/persistence/File Service integration
and Phase 8 exit criteria remain open. No new Azure resource or local app startup.

2026-10-18 bundled Kafka provisioning passed (user-confirmed):
the user reported "it passed correctly" after the consolidated helper handoff.
Record the bundled step as passed at that reported evidence level; no raw plan,
resource inventory or verification output was supplied. Do not invent individual
new runtime counters or independently verified logs. Kafka application topic,
identity and scoped-ACL provisioning is no longer the active guided setup task.
Spring Boot credential handoff and real domain event flows remain unverified
until application runtime deployment. Phase 8 stays IN PROGRESS.

Next dependency is private S3-compatible storage for File Service. Existing code
uses SeaweedFS via the AWS S3 SDK; browsers access files through Gateway and File
Service, not storage endpoints. Inspected FileStorageConfiguration,
SeaweedFsObjectStorage, application properties and docs/LOCAL_SEAWEEDFS.md.
Reuse the non-conflicting local layout: S3 8333, master 9333, volume 18080 and
filer 18888; check associated internal ports 19333, 28080 and 28888 too. Config
Server retains 8888 and Gateway 8080. No storage installation or startup has been
performed. Prepare a three-command Ubuntu read-only architecture/disk/socket
batch; outputs, release selection, authentication, systemd and signed/anonymous
storage tests remain pending. Existing development credentials must not be reused
on the VM. No new Azure service or application process is started.

2026-10-18 Kafka setup consolidated after the user requested faster progress:
the post-SASL service-state, controller no-certificate and wrong-SCRAM-password
checks passed at the user's confirmation level; no raw counters/output were
provided. Kafka installation, TLS/controller protection and technical SCRAM
accounts are established. Application integration is still pending.

Added scripts/azure_kafka.py with plan/apply/verify modes for the existing named
VM and cluster only. Application source inspection identifies eight business
topics, seven producer services and scheduling/notification consumers, requiring
eight service identities. Audit has no Kafka integration in the current code.
The helper creates missing one-partition/one-replica topics, independent root-only
credentials and 35 exact loopback/literal ACL entries, including producer-only
IdempotentWrite. It grants no topic Create, wildcard, administrative or superuser
access to applications. Existing data, broker settings, credentials and unrelated
ACLs are preserved; unexpected managed ACLs/topology/credentials stop the run.
Reruns reuse saved secrets and do not re-register existing identities.

Apply includes live checks for all eight logins/topic metadata and cluster-admin
denials, eight foreign-topic write denials, an auth-to-notification synthetic
message roundtrip and a foreign-group denial. Temporary test permissions, topic
and any persisted test group target random resources created by that run and are
cleaned up; no test payload enters a business topic. CLI errors/timeouts are not
accepted as authorization passes. No restart, formatting or dependency install.
Passwords travel only through root-private files or CLI stdin, never argv/env or
console output. Service runtime access to these staged credentials remains open.

Validation: 18 portable unittest checks passed on Windows, covering repository
contracts, scoped ACLs, preserved credentials, no mutation in plan, apply reruns,
secret transport, inventory parsing, denial classification and failure cleanup.
POSIX ownership checks use fixtures/mocks and Kafka workflows use an API model;
this is not live Kafka 4.3.1/Linux verification. The guide supplies a three-command
PowerShell upload/remote-plan/remote-apply batch using the user's existing SSH key.
Remaining Kafka operator time estimated at 30-60 minutes if the VM checks pass;
this does not estimate the entire deployment or mark Phase 8 complete.

2026-10-18 SASL activation/admin quorum passed (user-confirmed):
the user confirmed expected installation/restart and administrator quorum results
without raw output. Record positive TLS/SCRAM/admin-authorization/quorum evidence
at that reported level; do not invent new PID, epoch or watermark values. Prepared
three checks after this runtime change: service state/restarts, renewed controller
no-certificate denial and broker wrong-password rejection using the existing admin
identity/CA/hostname settings but a deliberately incorrect connection-only password.

The password probe substitutes exactly one provider reference in memory and sends
the modified client properties via stdin to a root administrative CLI. It neither
reads/rotates the real password nor modifies the saved client file. It reports
PASS only for nonzero exit plus SaslAuthenticationException and invalid-credential
message evidence; success, timeout, connection failure and other SASL failures
are not accepted. Unexpected output is retained under the root-only admin directory.
Local mocked checks passed this classification, unchanged source client and
missing-reference rejection. Linux/live rejection was subsequently user-confirmed
on 2026-10-18 without raw output.
Evidence: infrastructure/.state/kafka-tls-validation/wrong-scram-password-validation.json.
Application identities/scoped ACLs and Phase 8 release acceptance remain open.

2026-10-18 SASL artifact review passed (supplied VM output):
server.sasl.properties is root:kafka 640 and the admin client.properties is
root:root 600. The complete diff contains only the intended map change to
BROKER:SASL_SSL/CONTROLLER:SSL, SCRAM-SHA-512 broker/inter-broker settings,
listener-specific client-certificate requirements, broker JAAS secret reference,
and node/broker/admin technical superusers. Existing default deny and other
node/quorum/data/retention/TLS settings are preserved. Administrator allowlisted
settings show SASL_SSL, SCRAM-SHA-512, the root-only secrets path, PEM trust at
/etc/kafka/tls/ca.crt and https hostname verification.

Prepared three activation commands: install the reviewed stage as root:kafka 640,
restart Kafka, and query quorum status using the root-only SCRAM admin client.
The admin CLI runs with a private cwd/LOG_DIR and a 90-second limit. Expect the
existing cluster/voter with leader 1 and zero lag; epoch/watermark may advance.
Actual activation and SCRAM authentication/authorization output remain pending.
The before-scram TLS checkpoint is retained; no credential rotation or storage
format is requested. A client error requires diagnosis before more changes and
does not itself prove the broker failed. Negative login/ACL tests, application
identities/integration and Phase 8 exit criteria remain open.

2026-10-18 SASL staging/parser batch passed (user-confirmed):
the user confirmed the expected broker stage/admin client creation and Kafka
4.3.1 storage-info results without raw output. Creation and parser/storage
recognition pass at that reported evidence level; exact new file metadata and
full diff remain to be supplied. Prepared three read-only commands: stat both
files, compare the broker stage with before-scram, and select non-secret client
protocol/mechanism/provider-path/CA/hostname settings. The selection excludes
JAAS/password fields. Expected diff includes only the intended SASL map,
mechanism/JAAS, per-listener client-auth and technical-superuser changes.
No active installation, restart, live SASL login or scoped ACL result is claimed.
Phase 8 remains IN PROGRESS; activation follows actual artifact review.

2026-10-18 SCRAM registration passed (user-confirmed):
the user confirmed both technical registrations and the expected credential
inventory without raw output. Record sahha-kafka-broker and sahha-kafka-admin
with SCRAM-SHA-512/8192 iterations at that evidence level. Authentication via
SASL_SSL is not yet enabled or tested. Prepared a three-command stage-only batch:
create root:kafka 640 server.sasl.properties from the current TLS configuration,
create root:root 600 administrator client.properties, then inspect the stage
with the installed Kafka 4.3.1 storage tool. Neither file overwrites an existing
stage; current config must still match before-scram before staging.

The staged map uses BROKER:SASL_SSL and CONTROLLER:SSL. Broker client-certificate
auth is explicitly none because clients authenticate with SCRAM; controller auth
is explicitly required and keeps the node TLS identity/trust. Broker JAAS uses
its password-provider reference. Technical superusers are the node CN, broker
and Kafka administrator; no application service is a superuser. Default deny and
all existing node/quorum/data/retention settings are retained. The separate admin
client uses root-only SCRAM credentials, public CA trust and hostname verification,
without the node private key or keystore password. SASL activation is deferred
until staged metadata/diff/parser review; no restart is requested in this batch.

Local fixture checks passed preservation, listener separation, bounded secret
references, technical superusers, no overwrite and changed-checkpoint rejection.
Actual Kafka clients 4.2.1 JAAS parsing on Java 21.0.12 accepted both login strings
with synthetic secrets; this is not a Kafka 4.3.1 broker/runtime or real-password
login test. POSIX owner/mode calls were mocked on Windows. Evidence:
infrastructure/.state/kafka-tls-validation/sasl-staging-validation.json.
VM creation/parser evidence, live SASL logins/denials/scoped ACLs and Phase 8
exit criteria remain pending.

2026-10-18 SCRAM password preparation passed (user-confirmed):
the user confirmed expected checkpoint equality, independent secret-file creation
and metadata results without pasting raw output. Retain that evidence level:
checkpoint root:kafka 640, broker password root:kafka 640/64 bytes, administrator
directory root:root 700 and admin password root:root 600/64 bytes. Prepared two
separate registrations for sahha-kafka-broker and sahha-kafka-admin using
SCRAM-SHA-512/8192 iterations, then a non-secret credential inventory.

Registration uses root administrative CLI subprocesses, private cwd/LOG_DIR,
umask 077 and the existing mTLS bootstrap client. Passwords are validated as exact
64-character lowercase hex and sent only through stdin to --add-config-file
/dev/stdin; no temporary credential file, secret argument or secret environment
value is created. Kafka 4.3 source confirms file values use unbracketed
iterations=8192,password=... (unlike --add-config shell syntax). Subprocess output
is captured; failures save password-redacted diagnostics under the root-only
admin directory and stop. Successful commands print only public identity summaries.

Local mocked subprocess checks passed stdin format/identity/TLS arguments, no
secret argv/output, redacted failure logs and malformed-secret rejection before
network calls for both roles. Actual Linux stdin/CLI/API mutation is not yet
verified. Evidence: infrastructure/.state/kafka-tls-validation/scram-registration-validation.json.
This batch will change SCRAM records in Kafka metadata; it does not enable SASL
listeners, grant new superuser privileges, restart or reformat Kafka. VM outputs,
actual SCRAM logins/scoped ACLs and Phase 8 exits remain pending.

2026-10-18 controller/hostname negative tests passed (supplied VM output):
controller port 9093 negotiated TLS 1.3 with verified node certificate, then
rejected the absent client certificate with alert 116/certificate required.
Broker wrong-host.invalid verification failed with error 62/hostname mismatch
and certificate verify failed. These are the intended specific rejections;
server Verification: OK alone was not used as denial proof. The protected
before-scram copy command completed without output; byte equality and metadata
will now be verified, since non-overwriting copy can preserve an existing target.

Prepared three commands: compare current/checkpoint bytes, generate independent
32-byte random secrets encoded as 64 ASCII hex characters without printing them,
and stat the checkpoint/secret paths. Broker password is root:kafka 640 under
/etc/kafka/secrets; admin password is root:root 600 under root:root 700
/etc/sahha/kafka-admin. Existing password files cause a stop before generation;
exclusive opens also refuse overwrite. These are filesystem credentials for
later technical identities sahha-kafka-broker and sahha-kafka-admin, not yet
registered Kafka SCRAM users or application service accounts. No listener,
service, cluster metadata or ACL change is requested in this batch.

Local checks passed distinct 64-byte hex secrets, no newline/disclosure and
preservation of existing files, including an admin-only partial existing state.
POSIX owner/mode calls were mocked on Windows; actual VM stat is required.
Evidence: infrastructure/.state/kafka-tls-validation/scram-password-preparation-validation.json.
VM checkpoint/secret outputs, SCRAM provisioning and Phase 8 exits remain open.

2026-10-18 service/socket/broker certificate denial passed (user-confirmed):
the user confirmed the expected results of all three checks; raw output was not
pasted. Record active/running and zero automatic restarts, loopback-only Kafka
ports, and the intended broker certificate-required alert at that evidence level.
Prepared controller no-certificate and broker wrong-hostname probes (10-second
bounds), plus a non-overwriting before-scram configuration checkpoint. Expected
errors are deliberate test outcomes; timeout/refusal alone is not passing proof.
OpenSSL 3.0 hostname verification/abort semantics were reviewed. VM probe/copy
results and checkpoint byte equality/metadata remain pending; no restart or
credential provisioning is requested. SCRAM, application ACLs and Phase 8 exits
remain open.

2026-10-18 initial live TLS quorum check passed (supplied VM output):
metadata-quorum.sh with the SSL bootstrap client configuration returned cluster
8GgFebaBSvCO9YkQUXSiNg, leader 1, epoch 5, high watermark 44177, follower lag 0
and lag time 0. CurrentVoters contains only node 1, directory
VlrLTBNKQYaDtb3NUabsWQ at CONTROLLER://127.0.0.1:9093; observers are empty.
This is live positive TLS/AdminClient/quorum evidence using the existing node
identity, protected keystore password, explicit CA trust and hostname checking.
Individual install/restart outputs were not pasted; do not separately claim
observed execution/status of those commands. Runtime stability/socket exposure
and mandatory client-certificate denial are the next checks; full TLS/ACL/SCRAM
acceptance and Phase 8 exits remain open.

Prepared a three-command read-only batch: systemctl state/PID/start/restarts,
loopback port bindings for 9092/9093, and a bounded OpenSSL TLS 1.3 connection with
CA/IP verification but no client certificate. The negative test keeps reading
past stdin EOF to observe the server alert, with a 10-second external timeout.
Expected alert is certificate required (TLS alert 116); a generic timeout,
connection refusal or server-verification error is not passing rejection proof.
A preliminary Verification: OK line refers to server trust and does not by itself
show client rejection. OpenSSL 3.0 docs and OpenJDK 21 TLS 1.3 source were reviewed
for these semantics. No VM negative test was executed locally or claimed passed.

2026-10-18 staged cleanup and final diff review passed (supplied VM output):
exact cleanup removed the three confirmed listener fragments. Refreshed Kafka
storage info reports unchanged cluster 8GgFebaBSvCO9YkQUXSiNg, directory
VlrLTBNKQYaDtb3NUabsWQ, node 1/version 1 without problems. The complete supplied
unified diff contains only old listener/fragment removal and the intended TLS
bootstrap block. Other process/node/quorum/data/internal-topic/retention settings
are preserved. The new block binds broker/controller to loopback, maps both to
SSL, advertises only BROKER, requires client certificates, uses the bounded
password provider and existing PKCS12/PEM material, and enables StandardAuthorizer
with default deny and only User:CN=sahha-kafka-node as bootstrap superuser.

Prepared three VM commands: install the reviewed stage as active root:kafka 640,
restart only Kafka, then describe the quorum using bootstrap-client.properties
through the broker endpoint. Official Kafka 4.3 source confirms --command-config
is a top-level option before describe and is passed to the AdminClient. This
batch now requests actual activation; it is not claimed executed yet. Expect the
existing cluster/leader/voter identity and zero follower lag; epoch/watermark may
advance. A successful client status is initial positive TLS/client-auth/quorum
evidence, not completion of plaintext/no-cert/hostname/ACL denial tests or SCRAM.

The original before-auth backup, source PKI and initialized data are retained.
A restart briefly interrupts Kafka; stop on command errors and diagnose actual
service/client results before further security changes. No data formatting,
credential provisioning or release/Phase 8 completion is requested or claimed.

2026-10-18 explicit TLS client recovery passed (supplied VM output):
source diagnostics identify staged listener fragments at line 8 ':9093', line 10
'//127.0.0.1:9093', and line 12 'ER:PLAINTEXT', each with leading spaces. These
are consistent with the earlier split/truncated listener edits and explain the
custom '='-only reader failure. Explicit client creation completed successfully.
Both server.tls-bootstrap.properties and bootstrap-client.properties are now
verified root:kafka 640. This verifies artifact creation/metadata, not live TLS.

Prepared a three-command batch to remove only the three exact reported fragment
lines from the stage, re-run Kafka storage info on that changed configuration,
and review the full unified diff against the retained before-auth backup. The
cleanup requires each reported fragment exactly once and aborts before writing
if that precondition fails. All other bytes are preserved; actual listener and
protocol values, comments and password references must remain. No active config
or original backup is edited and no restart/format operation is requested.

Local disposable checks passed exact-line removal and preservation of settings,
comments and provider references; missing/duplicate fragment cases were rejected
without modifying the staged fixture. Evidence is at
infrastructure/.state/kafka-tls-validation/listener-fragment-cleanup-validation.json.
VM cleanup, refreshed parser/storage results and full diff review remain pending.
A diff exit code of 1 is expected for these changes; no live TLS/ACL/SCRAM or
Phase 8 completion is claimed.

2026-10-18 bootstrap client creation failed (supplied VM traceback):
the previous inline Python reader raised ValueError: dictionary update sequence
element #3 has length 1; 2 is required. It attempted to split every nonblank,
non-comment line on '='; at least one selected line lacked that separator.
The actual line/content is not yet known and must not be assumed to be EOF,
a BOM or another specific artifact. Failure occurred while building settings,
before os.open or any write in this attempt. Metadata/diff outputs were not
supplied and remain pending. Existing staged parsing success still stands, but
does not establish that every source line matches the custom reader's assumption.

Prepared a three-command recovery: list numbered nonblank/non-comment lines
without '=', create the TLS client directly from explicit reviewed settings
without parsing the broker file, and stat the staged/client configuration files.
Password references and bounded provider/CA/hostname settings are retained.
Exclusive creation still refuses to overwrite an existing client file. Diagnose
and review the complete staged configuration before active installation/restart;
do not silently remove unknown lines or claim runtime security is verified.

Local reproduction matched the separatorless-line ValueError at sequence element
3 and confirmed failure before output-file creation. The corrected command passed
explicit TLS settings, literal password references, bounded provider, preservation
of broker source and refusal to overwrite an existing client. POSIX owner/mode
operations were mocked on Windows; actual VM metadata and live TLS remain pending.
Evidence: infrastructure/.state/kafka-tls-validation/bootstrap-client-parser-repair-validation.json.

2026-10-18 mutual-TLS staging passed (supplied VM output):
secret directory is root:kafka 750 and keystore.password is root:kafka 640.
The staging command completed with TLS bootstrap configuration staged. Kafka
4.3.1 storage info successfully parsed the staged configuration as kafka and
found existing /var/lib/kafka/data metadata: cluster 8GgFebaBSvCO9YkQUXSiNg,
directory VlrLTBNKQYaDtb3NUabsWQ, node 1, version 1, with no reported problems.
This verifies configuration parsing and storage recognition, not live TLS or
ACL enforcement. Staged file metadata remains to be supplied independently.

Prepared a three-command batch to create a protected bootstrap TLS client file
from the staged provider/keystore/trust/hostname settings, stat both configuration
files, and review a unified diff against the original backup. The client file
contains password references rather than secret values; existing node identity
is for internal/bootstrap use, not application services. Creation is exclusive,
missing required source settings fail before a file is created. A diff exit code
of 1 means differences were found and is expected in this review. No active
configuration installation, restart or SCRAM provisioning is requested yet.

Local disposable checks passed explicit TLS identity/CA/hostname settings,
literal password references, bounded provider settings, exclusion of broker-only
properties, existing-file preservation and incomplete-source rejection. Unix
owner/mode calls were mocked on Windows; actual VM metadata/client authentication
remain pending. Evidence: infrastructure/.state/kafka-tls-validation/bootstrap-client-validation.json.
Phase 8 stays IN PROGRESS; its existing end-to-end/CI/reproducibility exits remain
open. The next controlled restart will follow review of these prepared artifacts.

2026-10-18 unattended keystore/backup/SCRAM preflight passed (supplied VM output):
Java keytool as kafka read the existing password file without a password prompt
and reported the expected sahha-kafka-node PrivateKeyEntry and chain length 2.
Node/CA fingerprints and certificate details match the prior runtime inspection.
Silent cmp confirms active and before-auth backup bytes match; the completed
Kafka user inventory returned no entries or errors, establishing no existing
SCRAM credentials listed. Secret-file ownership/modes still need supplied stat
output. Prepared a three-command batch to inspect those modes, create a separate
server.tls-bootstrap.properties, then run Kafka storage info against that staged
configuration without formatting or starting a second broker.

Security decision: first use mutually authenticated TLS on both loopback broker
and controller listeners, with StandardAuthorizer/default deny and only the
existing node certificate principal as bootstrap superuser. This enables later
SCRAM provisioning over authenticated TLS, then SASL_SSL application access;
application services will not receive the node private key or superuser access.
The staged configuration advertises only the broker listener, retains existing
node/quorum/data/retention settings, and resolves the keystore password through
the bounded DirectoryConfigProvider. It refuses an existing stage destination or
an active config that differs from the original backup. No live configuration
replacement, restart or credential provisioning occurs in this batch.

Synthetic local checks passed retention/data preservation, unique security
replacements, literal provider references, active/backup preservation, no stage
overwrite and rejection after active-config modification. POSIX owner/mode calls
were mocked on Windows; actual VM stat and Kafka parser results remain required.
Evidence: infrastructure/.state/kafka-tls-validation/stage-tls-validation.json.
Live TLS/ACL behavior and all Phase 8 exit criteria remain open.

2026-10-18 password-file preparation handoff (results not supplied):
the user requested the next step after the protected secret-file batch without
pasting creation/stat output. Do not yet mark file creation or Linux metadata as
verified. Prepared Java keytool access as kafka using -storepass:file, a fresh
comparison of active configuration with the retained before-auth backup, and a
read-only Kafka SCRAM identity inventory. Official Java 21 documentation confirms
file-based password input; Apache Kafka 4.3 documentation/source confirms that
user descriptions list mechanisms/iterations without passwords. No output from
cmp is the expected equality result; no SCRAM entries are expected if none exist.
All VM results remain pending. No broker configuration, storage, credentials,
listener security or ACL enforcement is changed or claimed complete.

2026-10-17 broker preflight passed (supplied VM output):
combined broker/controller node 1 uses loopback PLAINTEXT ports 9092/9093,
controller bootstrap 127.0.0.1:9093 and /var/lib/kafka/data. Advertised listeners
currently include both endpoints. Kafka is active/running, PID 709, NRestarts 0;
active and before-auth backup files are root:kafka 640. Prepared root-managed
/etc/kafka/secrets and hidden password capture into keystore.password, validated
against the installed PKCS#12 before exclusive creation. DirectoryConfigProvider
will later read the exact file contents with an explicit allowed-path restriction.
Local synthetic tests passed correct/wrong/empty password handling, no overwrite,
exact bytes/no newline and non-disclosure; Unix owner/mode operations were simulated
on Windows and require actual VM stat verification. Private evidence is under
infrastructure/.state/kafka-tls-validation/password-store-validation.json.
Password-file creation and provider/TLS/SCRAM/ACL activation remain pending;
no live broker configuration is changed in this preparation batch.

2026-10-17 runtime node keystore recovery verified (supplied VM output):
the corrected runtime .p12 is root:kafka 640, 5780 bytes. Java keytool executed
as kafka from /var/lib/kafka reports alias sahha-kafka-node, PrivateKeyEntry and
chain length 2. Supplied certificate details match the inspected node/CA identities,
4096-bit RSA keys, SHA256withRSA, localhost/127.0.0.1/::1 SANs, node CA:false,
serverAuth/clientAuth and signing/encipherment usage; the CA has CA:true/pathlen:0
and certificate/CRL signing usage. Runtime installation, effective account access
and Java recognition now pass on actual output. The .p1/source files are retained.
Prepared three read-only broker preflight commands selecting non-secret connection
settings, service state and active/backup metadata. Reviewed Kafka 4.3 listener
separation and support for PKCS12 keys with PEM CA trust. No broker TLS/SCRAM/ACL
configuration or live authentication result is claimed yet.

2026-10-17 runtime keystore filename mismatch identified (supplied VM output):
the staged kafka-node.p12 exists as root:root 600, 5780 bytes; /etc/kafka/tls is
root:kafka 750. The directory listing shows runtime kafka-node.p1, while the
expected kafka-node.p12 is absent. The differently named file's contents have
not been verified. Prepared copying the previously verified staging keystore to
the correct runtime .p12 name with root:kafka 640, followed by size/metadata and
Java-account readback checks. Preserve the .p1 file and all existing source
material; no key regeneration or rename of unverified files is necessary.
Recovery and runtime checks remain pending; live TLS/SCRAM/ACLs are unchanged.

2026-10-17 runtime keystore verification failed (supplied VM output):
stat reports /etc/kafka/tls/kafka-node.p12: No such file or directory. This
overrides the earlier installation acknowledgement: runtime installation is not
verified. Stop the previous cmp/keytool batch and diagnose the actual paths.
Prepared independent read-only checks of the staged .p12, runtime directory and
one-level file listings to distinguish a missing copy, filename mismatch or
missing directory. Actual diagnostics are pending; no key regeneration,
certificate reissue, Kafka reformat or runtime configuration change is required
by this inspection. Existing source material is retained.

2026-10-17 node keystore installation reported (later verification failed):
the user initially confirmed the runtime copy was installed. Raw installation
output was not supplied; subsequent stat output shows the destination is missing.
At the user's explicit request, continue with batches of three
commands, explaining only each command's purpose, why it is needed and expected
output; this replaces the earlier one-command/flag-by-flag presentation.
Prepared read-only runtime keystore checks: root:kafka 640 metadata, cmp against
the verified staging copy and Java keytool readback as kafka from /var/lib/kafka.
Batch results and all live TLS/SCRAM/ACL verification remain pending. The current
deployment estimate remains a planning range; batching reduces handoff overhead
without establishing faster integration or completed acceptance gates.

2026-10-17 Kafka Java keystore inspection passed (user-confirmed):
the user confirmed the expected node alias, PrivateKeyEntry and two-certificate
chain; raw output was not pasted. Prepared installation from root-only PKI
staging to /etc/kafka/tls/kafka-node.p12 with root:kafka 640. Installation,
runtime metadata/access and all live TLS/authentication checks remain pending.
At the user's request, recorded a planning estimate of 20-35 focused hours for
remaining VM integration, HTTPS, Azure DevOps CI/CD and deployment acceptance.
This is an estimate for the existing demonstration scope, conditional on access,
DNS readiness and integration/fix effort; it is not a completion commitment.
The known booking-retry-after-rescheduling gate and other Phase 8 exits stay open.

2026-10-17 Kafka keystore integrity/structure inspection passed (user-confirmed):
the user confirmed the expected OpenSSL summary without errors; raw output was
not pasted. Password/integrity and container structure checks pass at that
evidence level. Prepared Java keytool -list -v inspection of the same PKCS#12
alias to confirm Java recognises a private-key entry and its two-certificate
chain. The password remains private and is entered only at the tool's prompt.
VM Java inspection, metadata, runtime installation and live TLS remain pending.

2026-10-17 Kafka node keystore export completed (user-confirmed):
the user confirmed the expected interactive export result; no raw output or
password was supplied. Prepared read-only OpenSSL PKCS#12 integrity/structure
inspection with -info -noout. It uses the same password at a hidden import prompt
and should show MAC/algorithm details, two certificate bags and a shrouded key
bag. This does not expose key material or establish live broker TLS. The VM
inspection result, metadata, Java inspection and runtime installation remain
pending; the staging directory remains root-only.

2026-10-17 Kafka-account CA readback passed (user-confirmed):
the user confirmed the expected Sahha Kafka Demo CA subject/issuer readback as
the kafka OS account; raw output was not pasted. Effective account read access
and public-certificate parsing pass from that confirmation. Prepared interactive
PKCS#12 export of the existing node material, with public CA chain and alias
sahha-kafka-node, staged under /etc/sahha/kafka-pki. The password is entered at
OpenSSL's hidden prompts and retained privately for later runtime configuration.
Reviewed OpenSSL 3.0 export options. A disposable local OpenSSL 3.6.0/Java 21
check passed export, integrity read, Java private-key entry, alias, two-certificate
chain and wrong-password denial; test material was removed. Private evidence is
in infrastructure/.state/kafka-tls-validation/pkcs12-export-validation.json.
VM OpenSSL 3.0.13 export, keystore inspection/installation and live TLS remain
pending; local validation is not a claim of VM completion.

2026-10-17 Kafka runtime CA metadata verified (user-confirmed):
the user confirmed root:kafka 640 for /etc/kafka/tls/ca.crt; raw output was not
pasted. Prepared a read-only OpenSSL x509 readback under sudo -u kafka to check
effective file access and parse the public certificate's subject/issuer.
The readback result and all runtime TLS listener/authentication configuration
remain pending. Source CA signing material remains in the root-only PKI directory.

2026-10-17 Kafka runtime TLS directory verified (user-confirmed):
the user confirmed the expected root:kafka 750 metadata; raw output was not
pasted. Prepared installation of the public ca.crt into that separate directory
with root:kafka 640. Only public CA material is copied; ca.key and the source
PKI permissions remain root-controlled. The copy, its runtime metadata/readback
and all broker TLS/authentication configuration remain pending user evidence.

2026-10-17 Kafka PKI ownership and permission check passed (supplied output):
the user supplied root:root 700 for /etc/sahha/kafka-pki, root:root 600 for both
private keys and root:root 644 for both public certificates. Root-only PKI access
and private-key modes are verified. Prepared creation of /etc/kafka/tls with
root:kafka 750 so root manages the directory and Kafka can read/traverse it.
Directory creation and metadata verification remain pending user evidence;
no source PKI permissions, keys or broker configuration are changed by this task.

2026-10-17 Kafka certificate checks completed by user confirmation:
the user confirmed the expected error from the deliberately incorrect hostname
check; raw error text was not pasted. Together with the previous positive
confirmations, the planned certificate-file checks are complete at that evidence
level. Prepared read-only metadata inspection of the PKI directory, both private
keys and both public certificates. The CA signing key remains root-only; Kafka
will receive separate runtime node credentials and public trust material.
Metadata output, runtime TLS files, broker authentication and ACLs remain pending.

2026-10-17 Kafka TLS client-purpose verification passed (user-confirmed):
the user confirmed the expected OK result of the strict sslclient-purpose check;
full output was not pasted. Prepared the final certificate identity check with
the deliberately absent hostname wrong-host.invalid. Hostname mismatch and
verification failure are the expected passing evidence for this negative case;
the VM result is pending. Certificate inspection and the positive checks do not
establish live Kafka TLS, client authentication or ACL enforcement.

2026-10-17 Kafka IPv6 certificate verification passed (user-confirmed):
the user confirmed the expected OK result of strict chain, TLS server-purpose
and ::1 IP SAN verification; full output was not pasted. Server identity checks
for localhost, 127.0.0.1 and ::1 are now user-confirmed. Prepared the separate
sslclient-purpose check, reviewed against official OpenSSL 3.0 usage requirements.
Its VM result and the negative-name check remain pending. No runtime TLS or
Kafka authentication configuration is changed or claimed verified.

2026-10-17 Kafka IPv4 certificate verification passed (user-confirmed):
the user confirmed the expected OK result for strict chain, TLS server-purpose
and 127.0.0.1 IP SAN verification; full output was not pasted. Prepared the
equivalent ::1 IPv6 check using the same documented -verify_ip option.
Its VM result, client-purpose and negative-name checks remain pending. These
are certificate-file checks, not runtime TLS/authentication acceptance.

2026-10-17 Kafka localhost certificate verification passed (user-confirmed):
the user confirmed the expected OK result of the strict chain, TLS server-purpose
and localhost hostname check. Full command output was not pasted. Recorded that
confirmation without claiming runtime TLS installation. Prepared the separate
127.0.0.1 IP SAN check, reviewed against OpenSSL 3.0 verification documentation;
its VM result is pending. IPv6/client-purpose/negative-name checks follow.
Existing keys, certificates, Kafka storage and running configuration are retained.

2026-10-17 manual Azure deployment resumed (user-requested):
reviewed the project scope, Phase 8 exit criteria and saved VM checkpoint.
The existing Kafka endpoint certificate passed contents inspection on October 12;
chain, server-purpose and localhost identity verification remain the next VM step.
Rechecked the prepared command against OpenSSL 3.0 documentation and clarified
that -CAfile supplies the Sahha CA without disabling other default trust sources.
No command has been executed on the VM in this resumed session; no keys,
certificates, Kafka data or runtime configuration have been changed. Continue
one command at a time, with explanations and user-supplied output as evidence.

2026-10-14 attestation mobile-viewer compatibility repair completed:
the user's latest Downloads image shows garbled characters only in the two
edited lines of the previous export. Those lines reused extracted Type 1 subsets
as composite fonts; desktop rendering had not revealed the phone-viewer problem.
Rebuilt them from the untouched original with a complete embedded Times New Roman
TrueType font and WinAnsi encoding. Saved the replacement as
Downloads/Mohamed_Fares_JEBALI_attestation_final.pdf. Both MuPDF and independent
PDFium render and extract the corrected text; all other text and unaffected
regions are preserved, and the original hash is unchanged. Visually inspected
the PDFium result; an actual phone retest remains unverified. Evidence is under
infrastructure/.state/pdf-correction/mobile-repair. The earlier _corrige copy is
superseded. No runtime/VM changes; the saved VM resume task remains unchanged.

2026-10-14 internship attestation correction completed (user-requested):
created Downloads/Mohamed Fares JEBALI_corrige.pdf from the supplied one-page
attestation. Replaced both Monastir references with Tunis and removed the entire
HR-director/administration title; retained the signature/stamp label. Preserved
the original PDF. Validation confirms one page, both replacements, title removal,
all remaining text and identical pixels outside the edited lines. Inspected the
rendered result; private evidence is in infrastructure/.state/pdf-correction.
No application/runtime or VM changes; the saved VM resume task remains unchanged.

2026-10-14 local project shutdown completed (user-requested):
stopped the verified Vite process and all twelve ownership-checked native backend
services. Shut down the user-owned Redis helper and stopped the verified SeaweedFS
process; the recorded Kafka JVM/batch launcher had already exited. No listeners
remain on project/frontend or session-helper ports. Existing PostgreSQL Windows
service is retained, along with all database/object/broker data and logs.
Recorded private evidence in infrastructure/.state/local-run/shutdown-summary.json.
Native status reports all twelve services DOWN/unmanaged; no application code or
VM changes are part of shutdown. The saved VM resume task remains unchanged.

2026-10-14 internship cover wording revision completed (user-requested):
replaced graduation/degree headings with Engineering Internship Report and
Engineering Internship; removed the academic-supervisor field from the current
PDF/Word cover, administrative source and English Markdown. Updated the baseline
generator's footer and cover-structure check so regeneration retains this choice.
Current filenames end in _ESPRIT_Internship. Native opaque document shapes cover
the old wording embedded in the original artwork; the original file is retained.
Validation: 30 PDF pages/bookmarks; all 29 body pages remain textually and visually
identical; Word body XML is unchanged. Filled fields, editable replacement
headings, removal checks, page bounds, original/baseline hashes and Word structure
pass. Rendered cover was inspected. Existing report body and runtime are unchanged.

2026-10-14 ESPRIT cover update completed (user-requested):
located Downloads/Page Garde Rapport Stage(Ang).docx. Its third-page cover uses
the embedded ESPRIT artwork and six anchored objects; two stored page boundaries
identify it after the approval form and second page. Working from a private copy
with the original hash recorded. Word's isolated read-only renderer stalled and
was closed without touching the user's Word windows. Reusing original artwork,
native text boxes and their positions. Created English PDF/Word files ending in
_ESPRIT, cover artwork/geometry assets and validation_esprit_cover.json, with
scripts/apply_esprit_report_cover.py for regeneration. Filled Sahha title, student
name/ID/class, company, supervisor contacts and the confirmed two-month period.
Academic supervisor remains unspecified; academic-year confirmation is still open.
The company-name/contact block replaces the unsupplied company-logo placeholder.
Validation: exact 30 PDF pages and 30 bookmarks, all 29 body pages identical in
text and pixels, Word body XML unchanged and native editable cover fields present.
Original template and previous English PDF/Word hashes are unchanged. Cover text
fits its boxes/page; rendered cover was visually inspected. Word section and
image relationships pass structural checks; its rendered pagination is not claimed.
No application, local runtime or VM changes are part of this document revision.

2026-10-13 local startup completed (user-requested):
PostgreSQL 18 was already running; packaged backend sources pass the timestamp
freshness preflight. Started user-owned loopback Redis after Windows denied
Memurai service control, existing SeaweedFS with retained objects, native Kafka
and the Vite frontend. Kafka recovery required clearing read-only attributes on
168 checkpoint/deleted files and runtime-only retention/cleaner overrides to
avoid its Windows index-renaming failure; no manual data deletion or reformat.
Kafka quorum has leader 1 and zero follower lag. Browser login renders HTTP 200
with zero page errors; the Vite-to-Gateway session request returns the expected
401 without credentials. All twelve managed backends report liveness, readiness
and aggregate health UP, discovery registrations and native-v1 configuration.
All 108 existing read-only operational assertions pass, including denial of
non-public Actuator paths. Documented event publishers/consumers are enabled;
the synthetic clean hook is disabled for this interactive run. Frontend runs at
http://localhost:5173/login and Gateway at 127.0.0.1:8079. Runtime PID records,
logs, health evidence and screenshot are under infrastructure/.state/local-run
and native. Existing PostgreSQL databases and SeaweedFS filer metadata are reused.
No new build, full clinical workflow acceptance or VM validation is claimed.

2026-10-12 English report translation completed (user-requested):
created report_30_pages_en.md, Sahha_Internship_Report_30_Pages_EN.pdf and
Sahha_Internship_Report_Editable_EN.docx. All chapters, tables, captions, diagram
labels, headers and metadata are English; ten English SVG/PNG diagrams are under
diagrams/en. Confirmed student/company/supervisor details, two-month period,
scope and dated evidence are retained. French source/PDF/Word and diagrams remain
references; SHA-256 checks confirm the French PDF/Word are unchanged. Preserved
the French validation record as validation_fr.json and updated the current index
in English. Added --report-only to reuse and revalidate the already open journal.
Validation: exactly 30 PDF pages, 30 bookmarks, 29 explicit Word page breaks and
ten Word illustrations; every heading, paragraph and table cell is rendered in
PDF and Word. French/English chapter/block structures, table dimensions/figures,
diagram identities and reference URLs match. English SVG labels/fonts/XML,
page bounds, supplied identity fields, journal and template preservation pass.
Reviewed all pages in a montage and full-size cover, permissions, private-file,
results, deployment, CI/CD and references pages. Word's rendered pagination is
editor-dependent; the PDF remains the 30-page reference. No VM/application work.

2026-10-12 student name and class update completed (user-confirmed):
filled Mohamed Fares Jebali and class 4SAE2 in the journal, French PDF/Word report
and editable sources; retained level 4SAE, identifier, company, supervisor and
two-month period. The current journal filename ends in
_211JMT4937_Mohamed_Fares_Jebali_EN.pdf; prior opened copies are retained.
Validation passes ten administrative values across all three deliverables,
student-name placeholder removal, author metadata, exact 30/6 page counts, 45
dated entries, ten diagrams and original/supervisor preservation. Both covers
were visually inspected. Academic supervisor, academic-year confirmation and
signatures remain open; no VM or application change occurred.

2026-10-12 supervisor clarification completed (user-confirmed):
the user confirmed that Zouaii.tarek@gmail.com and the same supplied contact
phone, 97 889 425, belong to company supervisor Zouaii Tarek. Assigned these
values to the supervisor fields in the journal and French PDF/Word report and
updated the editable JSON, Markdown and README. The new journal filename ends
in _211JMT4937_supervisor_EN.pdf, retaining previously opened copies. The company
telephone remains 29 586 525; student name and academic supervisor are still
unspecified. Validation passes eight administrative fields across the journal,
report PDF and Word; clipped-field checks confirm the supervisor name/email/
phone are in the correct journal fields and the contact-owner placeholder is
removed. Existing page/day/diagram, bounds and original/supervisor preservation
checks pass. Both rendered covers were visually inspected. No VM change occurred.

2026-10-12 administrative document update completed (user-requested):
the user supplied Peregrine IT, its Bekalta address and company telephone,
student identifier 211JMT4937, level 4SAE and the exact two-month 2026 period.
Filled the current English journal and French PDF/Word report; added editable
internship_details.json and updated the Markdown sources and document README.
The personalized journal filename now includes 211JMT4937; the previously opened
unpersonalized PDF was locked by its viewer and is retained as a reference copy.
Replaced the template's default level with 4SAE in the filled copy. The supplied
email and second telephone are retained as an additional contact, with ownership
pending clarification. Student and supervisor names, academic year confirmation,
evaluation, stamp and signatures remain open. Validation: generator passes all
seven supplied ID/level/company/contact fields in the journal/report PDF and Word,
30/6 page counts, 45 dated entries, ten diagrams and existing layout/preservation
checks. Rendered updated journal/report covers were visually inspected; original
template and supervisor pages remain unchanged. No VM/application change occurred.

2026-10-12 English journal revision completed (user-requested):
the user confirmed 15 July to 15 September, English and dd/mm/yyyy dates, and
reiterated that the journal must cover the full two-month period. The year 2026
follows the existing project/session year. Created internship_journal_en.md and
Internship_Journal_Sahha_15-07-2026_to_15-09-2026_EN.pdf under docs/internship.
All 45 Monday-Friday dates are included across three daily pages, adding one
continuation to the original template; the resulting journal has six pages.
The cover labels the duration two months. Weekends are omitted; holidays and
absences were not supplied. Daily activity allocation remains a retrospective
draft. Later Azure installation and late-September shared-treatment/attachment
acceptance are excluded; deployment requirements appear as planning. The report
remains French, with its cover period aligned to these dates. Unknown identity
fields remain placeholders; supervisor evaluation, stamp and signature remain
untouched. Original French journal files are retained as superseded references.
Validation: generator passes exact 30/6 report/journal page counts, 45 sequential
dated entries, complete weekday coverage, dd/mm/yyyy dates, all text/cell bounds,
ten diagrams and Word structure. Original-template SHA-256, supervisor pages and
cover signature area are unchanged. Rendered English cover, first daily page and
last daily page were visually inspected. This is document validation only.

2026-10-12 internship-document deliverables prepared:
created docs/internship/journal_8_semaines.md (40 detailed entries), a separate
five-page filled copy of the user's ESPRIT template, rapport_30_pages.md, a
30-page French PDF, an editable DOCX and ten vector diagrams with Word images.
The report covers context, functional/non-functional requirements, actors,
architecture, data ownership, sessions/permissions, patient/scheduling/clinical
flows, files, collaboration, events, frontend, dated tests and the full Azure
delivery design. The target deployment is described in architectural present;
the pending VM/CI/CD acceptance remains explicit rather than falsely completed.
Exact internship dates/identity fields still await user confirmation; the daily
allocation is provisional, with unknown fields marked and supervisor evaluation,
stamp/signature untouched. Page 5 says "completed manually, then scanned";
it does not explicitly use "handwritten". Treating handwriting as mandatory was
an interpretation, not an established school rule. Acceptance of typed entries
printed, signed and scanned is not resolved by the template's wording alone.
Validation: document generator passes exact 30/5 page counts, 40 sequential days,
ten diagrams, bounded page/cell layout, embedded Word illustrations and 29 page
breaks. SHA-256 confirms the original Downloads PDF is unchanged; the supervisor
and recommendations pages remain textually and visually identical. Rendered
montage, journal cover/daily page and detailed report pages were inspected.
Word pagination is editor-dependent and not claimed to be exactly 30 rendered
pages. No new application build, VM command, service change or pipeline execution
is part of document generation. Existing test figures retain their dated scope.

2026-10-12 internship-document task and VM stopping point:
the user supplied the endpoint certificate inspection. Subject is
CN=sahha-kafka-node, issuer CN=Sahha Kafka Demo CA, validity
2026-10-12 02:39:13 to 2027-10-12 02:39:13 GMT, SANs localhost/127.0.0.1/::1,
critical CA:FALSE and Digital Signature/Key Encipherment, with TLS server/client
extended usages. These inspected settings pass; VM chain, purpose/address
verification and runtime TLS/SCRAM/ACL installation remain pending.
The user stopped the manual VM session and requested a two-month daily journal
using Downloads/journal_stage_4_en.pdf and a detailed 30-page project report.
Exact internship dates and identification fields are requested asynchronously;
until confirmed, eight weeks/40 working days are an explicitly provisional
reconstruction, not a verified dated attendance record. Supervisor evaluation,
stamp and signature stay blank. The report describes the completed deployment
design without claiming unfinished deployment acceptance has passed.

2026-10-12 Kafka endpoint issuance handoff (user-confirmed):
the user confirmed the expected signing-command result. Prepared read-only
inspection of the resulting public certificate before trusting its VM contents.
Expect subject CN=sahha-kafka-node, issuer CN=Sahha Kafka Demo CA, 365-day
validity, critical CA:FALSE and Digital Signature/Key Encipherment, server/client
TLS usages and SANs localhost, 127.0.0.1 and ::1. Actual VM certificate parsing,
inspected settings, chain/address/purpose validation and runtime installation
remain pending. The local synthetic command check is not a substitute for these
VM checks. Existing keys and running Kafka configuration are retained.

2026-10-12 Kafka CSR verification checkpoint (user-confirmed):
the user confirmed the expected request-signature verification and subject
CN=sahha-kafka-node. CSR existence, signature and inspected name pass. Prepared
OpenSSL req -CA/-CAkey issuance with SHA-256, 365-day validity, copied CSR SANs,
critical CA:FALSE and digitalSignature/keyEncipherment, serverAuth/clientAuth,
and explicit subject/authority key identifiers. The combined node acts as TLS
server and client; no CA signing rights are granted to its endpoint certificate.
Reviewed OpenSSL 3.0 docs and the 3.0.13 req source's extension replacement logic.
A disposable local OpenSSL 3.5.4 check with RSA 2048 test keys and a v3_ca-style
default configuration passed issuance, CA:FALSE override, copied SANs, strict
server/client purpose checks, all three address checks and wrong-hostname denial.
Temporary test files were removed. This is local command validation, not evidence
of VM issuance under OpenSSL 3.0.13. VM certificate creation/inspection/chain and
address checks, explicit runtime installation and Kafka TLS/auth remain pending.

2026-10-12 Kafka CSR creation handoff:
the user continued after the CSR instructions without supplying output or an
exit status. Prepared a read-only request-signature check and subject display.
This checks the signature against the request's included public key; it does
not validate an issued certificate or enable TLS. CSR existence/signature/name
remain pending output. SANs will also be inspected in the issued certificate;
CA issuance, trust installation and broker security remain pending.

2026-10-12 Kafka node-key consistency checkpoint (user-confirmed):
the user reported valid for the OpenSSL pkey check. Node-key consistency passes
alongside its confirmed root:root 600 metadata. Prepared a SHA-256-signed CSR
containing the node public key, descriptive CN and DNS/IP SANs for local TLS
connections. IP:::1 is the IP: prefix followed by IPv6 loopback ::1. Reviewed
OpenSSL 3.0 req/SAN syntax. The existing private key is retained; leaf CA/key-
usage constraints will be set explicitly during issuance. CSR creation/signature
verification, certificate issuance and Kafka TLS/authentication remain pending.

2026-10-12 Kafka node-key metadata checkpoint (user-confirmed):
the user confirmed the expected root:root 600 and nonzero-size stat result for
the corrected kafka-node.key path. File existence and intended ownership/mode
pass; the exact byte count was not supplied. Prepared a read-only OpenSSL key
consistency check with encoded key output suppressed. Key consistency, CSR/
certificate creation and Kafka runtime TLS/authentication remain pending.

2026-10-12 Kafka node-key rename handoff:
the user acknowledged the filename-correction instructions without supplying
output or metadata. Prepared a read-only stat of the intended .key path; do not
treat a quiet mv -n as proof of the result. Corrected-path existence/metadata
and cryptographic key consistency remain pending user evidence. No key
regeneration, certificate issuance or running broker change is proposed.

2026-10-12 Kafka node-key filename mismatch (user-supplied output):
the supplied genpkey command used -out /etc/sahha/kafka-pki/kafka-node.ke,
printed normal generation progress and returned to the prompt. Both subsequent
stat checks targeted kafka-node.key and reported No such file or directory.
The supplied filename mismatch explains the checks against the absent .key path.
Prepared a non-overwriting rename from .ke to .key, followed by metadata and
consistency verification. Source metadata/key validity and rename outcome remain
pending; do not regenerate the key or modify the CA/broker configuration.

2026-10-12 Kafka node-key generation handoff:
the user asked to continue after the separate node-key generation instructions
without supplying output or an exit status. Verify file existence, ownership,
mode and size before the key-consistency check and certificate-request step.
Generation/metadata are not yet verified; do not regenerate an existing key to
check it. CA verification remains passed; broker TLS/authentication is pending.

2026-10-12 Kafka CA verification checkpoint (user-confirmed):
the user confirmed the expected ca.crt: OK result from verify with check_ss_sig.
CA self-signature and current-time validation pass with the explicitly supplied
CA trust anchor. Prepared a separate RSA key for the combined Kafka broker/
controller; the CA signing key must not become Kafka's endpoint key. New node
material is initially staged in the root-only PKI directory. Only node runtime
material will later be installed for Kafka; ca.key stays root-only. Node-key
generation/metadata/validity, endpoint certificate issuance and Kafka TLS/SCRAM/
ACL configuration remain pending. No running broker change is made by this step.

2026-10-12 Kafka CA-certificate inspection checkpoint (user-supplied output):
ca.crt parses successfully. Subject and issuer are CN = Sahha Kafka Demo CA;
notBefore is 2026-10-12 02:08:19 GMT and notAfter is 2036-10-09 02:08:19 GMT.
Critical Basic Constraints show CA:TRUE, pathlen:0, and critical Key Usage shows
Certificate Sign, CRL Sign. Certificate creation and intended inspected settings
pass from this output. Prepared a read-only verify check with the certificate
explicitly trusted for this command and root self-signature verification enabled.
Reviewed OpenSSL 3.0 verification options. Self-signature/current-time validation,
endpoint certificates, client trust and Kafka TLS/SCRAM/ACL remain pending.

2026-10-12 Kafka CA-certificate generation handoff:
the user supplied the intended req command while asking to continue. Its explicit
CA settings match the plan, but no certificate output or generation exit status
was supplied. Prepared a read-only x509 inspection for the common name, issuer,
start/end dates, critical CA:TRUE/pathlen:0 constraints and critical signing usage.
Matching subject/issuer names alone do not prove the certificate's self-signature;
cryptographic verification follows inspection. Reviewed the OpenSSL 3.0 x509
reference. Certificate existence/settings and subsequent trust/TLS/auth work
remain pending user evidence; no key regeneration or broker edit is proposed.

2026-10-12 Kafka CA-key consistency checkpoint (user-confirmed):
the user confirmed OpenSSL's expected Key is valid result. The existing key
passes the consistency check; ownership/mode/nonzero-size checks also passed.
Prepared a self-signed CA certificate with SHA-256, a 3650-day validity period,
subject CN=Sahha Kafka Demo CA, critical CA:TRUE/pathlen:0 constraints and critical
keyCertSign/cRLSign usage. This CA directly issues endpoint certificates; no
subordinate CA is planned. Reviewed OpenSSL 3.0 req and X.509 extension references.
Certificate creation/inspection and explicit Kafka trust distribution remain
pending. No global OS trust, listener, credential or ACL changes are made here.

2026-10-12 Kafka CA-key metadata checkpoint (user-confirmed):
the user confirmed the expected stat result: root:root 600 and nonzero size for
/etc/sahha/kafka-pki/ca.key. File existence and access restrictions pass; the
exact byte count was not supplied. Prepared OpenSSL pkey -check -noout to check
the public/private components' consistency while suppressing key output.
Reviewed the OpenSSL 3.0 command reference. Key validity, CA certificate creation,
trust and all Kafka TLS/SCRAM/ACL changes remain pending.

2026-10-12 Kafka CA-key generation confirmation:
the user confirmed the expected completion after the missing-file recovery
command. Verify the resulting file's metadata next; ownership, permissions,
nonzero size and cryptographic key validity are not yet established. Do not
regenerate the key for verification. Certificates and broker security remain pending.

2026-10-12 Kafka CA-key missing-file result (user-supplied output):
sudo stat reported No such file or directory for /etc/sahha/kafka-pki/ca.key.
The requested key file is absent; no cause or successful prior generation is
established. Return to the RSA 4096-bit key-generation command and capture any
error before resuming metadata/cryptographic checks. The directory's previously
supplied root:root 700 empty listing remains the latest directory evidence.
CA key, certificates and all Kafka TLS/authentication work remain incomplete.

2026-10-12 Kafka CA-key generation handoff:
the user continued after genpkey instructions without supplying generation
output or exit status. Prepared a read-only stat check for root:root ownership,
mode 600 and nonzero file size. These metadata checks do not establish that the
key is cryptographically valid; a separate OpenSSL key check follows a successful
metadata result. Key creation/metadata and all certificates, trust and Kafka
TLS/SCRAM/ACL changes remain unverified. Do not regenerate the key to verify it.

2026-10-12 Kafka PKI directory checkpoint (user-supplied output):
sudo ls -la showed only . and .., both drwx------ root:root, with no key or
certificate files present. The private PKI directory is empty and its ownership/
700 mode pass. Prepared OpenSSL genpkey with RSA and rsa_keygen_bits:4096 to
write ca.key inside that protected directory. This local CA signing key will be
used to issue Kafka certificates; it is not an application credential. Reviewed
the OpenSSL 3.0 command reference. Key generation/metadata, certificates/trust
and Kafka TLS/SCRAM/ACL changes remain pending; no broker configuration changes.

2026-10-12 Kafka PKI directory handoff:
the user continued after the directory-creation instructions without supplying
output or metadata. Prepared a read-only listing to check the directory itself
is root:root 700 and whether any files already exist. Existing key material must
be inspected before generating a CA key; install -d retains directory contents.
Directory verification and all key/certificate/broker security work remain pending.

2026-10-12 OpenSSL tooling checkpoint (user-supplied output):
OpenSSL 3.0.13 30 Jan 2024 (Library: OpenSSL 3.0.13 30 Jan 2024) is available
on the VM. Prepared a root-only Kafka PKI directory under the already protected
/etc/sahha parent. Its future CA private key signs Kafka certificates and must
remain separate from the public CA certificate distributed to clients; neither
deployment-agent access nor global system trust is granted by directory creation.
Directory creation/metadata, key generation, certificates/trust and Kafka TLS/
SCRAM/ACL configuration remain pending. The existing broker is unchanged.

2026-10-12 Kafka backup-content checkpoint and TLS preparation:
the user confirmed the expected cmp result: no differences/errors between the
active server.properties and server.properties.before-auth. Backup existence
and byte-for-byte content match pass from that confirmation; backup ownership/
mode are not established by cmp. Reviewed Kafka 4.3 SASL/SCRAM and TLS guidance:
SCRAM authentication must use TLS encryption. Plan TLS-protected SCRAM identities
with service-specific ACLs; do not add credentials to the current cleartext
listener. Prepared openssl version as the next read-only tooling check. Tool
version, certificate generation/trust, credential provisioning, configuration
edits and authenticated/denied-client checks remain pending. No broker restart,
certificate, secret or storage-format change is made by the version check.

2026-10-12 Kafka configuration-backup handoff:
the user acknowledged the backup instructions without supplying copy output or
an exit status. The non-overwriting copy can retain an older existing backup,
so verify its contents against the current working configuration with cmp.
Prepared a read-only comparison that prints nothing for equal files and reports
differences or read errors. Backup-content verification and all Kafka security
changes remain pending. No active configuration edit or broker restart proposed.

2026-10-12 Agent basic-startup checkpoint (user-confirmed):
the user confirmed the expected Agent.Listener --version output, 5.279.0, under
sahha-deploy with the agent directory as working directory. Basic executable/
bundled-runtime startup passes from that confirmation; complete worker/native
dependency and network readiness are not established by this check. No agent
registration or systemd agent-service installation has occurred. Continue the
approved VM-first order: finish host/runtime prerequisites before registration
and full pipeline implementation. Resume the earlier unverified Kafka before-auth
backup, keeping the working broker configuration while preparing authentication
and service-specific ACLs. Backup creation/readback and all Kafka security edits
remain pending; no Kafka restart or data reset is proposed in this step.

2026-10-12 Extracted agent-file metadata checkpoint (user-confirmed):
the user confirmed the expected three stat lines: sahha-deploy:sahha-deploy
ownership, agent directory mode 700, config.sh and bin/Agent.Listener mode 755.
File presence and this post-extraction metadata pass from that confirmation.
Verified the pinned agent source handles --version by printing its package
version and returning success before registration or job execution. Prepared a
version-only startup check as the deployment identity with its agent directory
as the working directory. Runtime startup, full dependency/job readiness, Azure
DevOps registration and systemd agent-service installation remain pending.

2026-10-12 Agent extraction handoff:
the user requested the next step after tar instructions; no extraction output
or exit status was supplied. Prepared stat readback for the private agent root,
setup script and listener executable. Expect deployment-account ownership,
root-directory mode 700 and executable file modes (typically 755). File presence,
post-extraction metadata, native runtime startup and registration remain pending.
This check only reads metadata and does not start a listener or accept jobs.

2026-10-12 Agent archive integrity checkpoint (user-confirmed):
the user confirmed sha256sum returned the same published digest for agent.tgz:
7b57dcfb9aa3da9e5f45cef8072c918f4eeeccfa217fc48eeaa84faf53b3a4c5.
The archive hash matches Microsoft's pinned 5.279.0 Linux x64 pipelines-agent
release from that confirmation. Prepared extraction under sahha-deploy using
GNU tar --no-overwrite-dir so archived directory metadata does not replace the
existing agent directory's 700 permissions. Extraction, post-extraction metadata,
native runtime dependencies, agent execution and registration remain pending.
No root extraction, application release or pipeline registration is proposed.

2026-10-12 Agent archive download handoff (user-reported):
the user reported the curl step done. Transfer output and exit status were not
pasted; the archive's integrity has not been verified. Prepared sha256sum under
the deployment identity against the exact downloaded path, expecting Microsoft's
published 7b57dcfb9aa3da9e5f45cef8072c918f4eeeccfa217fc48eeaa84faf53b3a4c5.
Checksum match, extraction, native dependencies and registration remain pending.
No archive has been executed and no agent-runtime or deployment pass is claimed.

2026-10-12 Private agent-directory and package-selection checkpoint:
the user confirmed the expected stat output: sahha-deploy:sahha-deploy 700 on
/var/lib/sahha-deploy/agent. Directory metadata passes from that confirmation.
Checked Microsoft's current version-5 guidance (Ubuntu 24.04 x64 supported,
self-contained .NET 10) and official non-prerelease 5.279.0 release metadata.
Select pipelines-agent-linux-x64-5.279.0.tar.gz, omitting legacy Node 6/10 runners
which planned deployment tasks do not require. Official SHA-256:
7b57dcfb9aa3da9e5f45cef8072c918f4eeeccfa217fc48eeaa84faf53b3a4c5.
Prepared an HTTPS curl download to /var/lib/sahha-deploy/agent/agent.tgz under
the deployment identity. No archive is downloaded on the VM by the agent here;
user download, checksum match, extraction, native dependencies and registration
remain pending. The earlier generic 4.x documentation does not determine this
new installation; the current version-5 support guidance governs the selection.

2026-10-12 Private agent-directory handoff:
the user requested the next step after mkdir instructions without supplying
command output. Creation is acknowledged as a handoff, not a verified metadata
result. Prepared a read-only stat check expecting sahha-deploy:sahha-deploy 700
on /var/lib/sahha-deploy/agent. No permission adjustment, package download or
agent registration is performed by this check; those steps remain pending.

2026-10-12 Git-version checkpoint (user-supplied output):
git version 2.43.0 meets Microsoft's documented Linux-agent minimum of 2.9.0.
This prerequisite passes from the supplied VM output. Prepared a private agent
subdirectory under the verified deployment home, separate from artifact staging.
The agent will later store registration credentials here; owner-only access is
planned before those files exist. Directory creation, package selection/download,
native runtime dependencies and registration remain pending. No agent installation
or complete host-readiness pass is claimed, and service-local state stays deferred.

2026-10-12 Basic agent-tool availability checkpoint (user-confirmed):
the user confirmed the expected command -v output for curl, tar, gzip and git.
All four tools resolve in the SSH shell's command search path; no installation
was needed in this step. This establishes availability, not version/runtime or
network readiness. Microsoft's current Linux-agent documentation requires Git
2.9.0 or newer. Prepared git --version as the next read-only check; the installed
version, certificate trust, native agent dependencies and registration are pending.

2026-10-12 Deployment-directory metadata checkpoint (user-confirmed):
the user confirmed the expected stat results: deployment home and staging owned
by sahha-deploy:sahha-deploy, staging mode 750, home within the stated 700/750
expectation. The exact home mode was not pasted; do not assign a specific value.
Prepared a read-only lookup of download/archive/Git tools. Microsoft documents
Git as a Linux-agent prerequisite; version, native runtime dependencies and
certificate trust still require checks. No agent has been installed/registered
and no command lookup or complete agent-prerequisite pass is yet claimed.

2026-10-12 Deployment-account home and shell checkpoint (user-confirmed):
the user confirmed the expected getent passwd output for sahha-deploy: UID 997,
GID 987, home /var/lib/sahha-deploy and shell /usr/sbin/nologin. These account
fields pass from that confirmation. Home-directory ownership/mode and staging
ownership still require readback; staging mode 750 was previously confirmed.
Prepared a read-only stat command covering both directories. The agent is not
installed or registered; no permission change or deployment-readiness pass claimed.

2026-10-12 Service-local state directories deferred (user-directed):
the user explicitly chose to skip /var/lib/sahha after discussing the difference
between application state in existing infrastructure and local service files.
No persistent local-state requirement has been established for the Java services;
create writable service directories only when an actual runtime need is verified.
The earlier parent-directory creation instruction is superseded, with no VM
creation or deletion claimed. Dedicated application identities and protected
runtime configuration remain planned independently of local state directories.
Next inspect the existing sahha-deploy account's home and shell; UID/GID/group
membership were supplied previously, but these fields have not been read back.
The agent is not installed or registered and application integration is pending.

2026-10-12 Protected service-configuration directories checkpoint:
the user confirmed the expected stat output: root:root 700 on /etc/sahha and
/etc/sahha/services. These directory metadata checks pass from that confirmation;
no runtime configuration files or secrets have yet been created by these steps.
Prepared /var/lib/sahha as a root-owned parent, with service-owned subdirectories
to follow. Application accounts must not write another service's state directory.
Parent creation/metadata, application identities and per-service state-directory
permissions remain pending. Agent installation and application deployment are
still unconfigured; no overall VM-readiness pass is claimed.

2026-10-12 Release-directory checkpoint (user-confirmed expected output):
the user confirmed the requested stat results: root:root 755 for /opt/sahha
and /opt/sahha/releases. Both release-path metadata checks pass from that
confirmation; no artifacts or release helper have been installed. Prepared
/etc/sahha/services as root:root 700 to keep per-service runtime settings outside
release archives and inaccessible to the deployment account. Existing database
credentials under /etc/sahha/database remain separate. Directory creation,
runtime secret files, isolated application users and deployment execution remain
pending. Systemd will later read each service's root-managed configuration.

2026-10-12 Deployment staging permissions checkpoint (user-confirmed):
the user advanced after mkdir and then confirmed 750 from the requested stat
check. Staging permissions are confirmed from that report; owner/group values
were not separately pasted. Prepared /opt/sahha/releases as root:root 755,
containing only promoted non-secret JAR/frontend artifacts. Root ownership keeps
release promotion under the future controlled helper rather than direct agent
writes. Release-directory creation, metadata and helper implementation remain
pending. Runtime credentials remain outside releases under protected /etc/sahha.

2026-10-12 Deployment-account identity checkpoint (user-supplied id output):
uid=997(sahha-deploy), gid=987(sahha-deploy), groups=987(sahha-deploy).
The account exists with the intended primary group and no supplementary group
membership in the supplied output. Home-directory metadata and shell have not
been separately verified. Prepared staging-directory creation under the deploy
identity, without root file ownership or privileged deployment grants. Staging
creation/permissions and agent installation remain pending user evidence.

2026-10-12 Deployment-account command input correction:
the supplied useradd invocation placed backslashes before spaces on the same
line instead of immediately before newlines. useradd printed usage; no successful
creation is claimed. Replaced the next copyable command with a single line using
-rUm, -d and -s, preserving the intended account/group/home/non-login behavior.
Creation and identity verification remain pending user output.

2026-10-12 Deployment-account lookup checkpoint (user-confirmed):
the user reported no output from getent passwd sahha-deploy. No matching account
was returned by the configured account databases. Proceed with the already
prepared useradd command. Account creation, directory metadata, deployment
permissions and agent installation remain unverified.

2026-10-12 Deployment-account continuation checkpoint:
the user requested continuation without confirming execution of the earlier
useradd command. Inspect the account record first rather than assume creation
or repeat it. getent is read-only; account existence, home metadata and deployment
permissions remain unverified until the user supplies the result.

2026-10-12 CI/CD-compatible VM preparation decision (user-directed):
the user explicitly requested configuring this VM for the project and a CI/CD
pipeline. Continue the existing VM-first, Azure DevOps/GitHub, no-Docker scope
one explained command at a time. Inspected the Maven reactor (Java 21), React
build, platform/config-server profiles, storage settings and Phase 8 gates.
Prepare Microsoft-hosted CI for builds/tests and a dedicated deployment-only
agent registered as an Azure Pipelines Environment VM resource after host
prerequisites are ready. Agent transport and organization/project registration
remain unconfigured. The deployment account must not run application services,
receive all database secrets or have unrestricted sudo. Prepare versioned JAR/
frontend releases, a current-release pointer, root-managed per-service secrets,
isolated service users, controlled promotion/restart, health checks and rollback.
The first command creates only sahha-deploy and its home; no agent, pipeline,
sudo rule, application deployment or new Azure resource is installed/created.
The earlier Kafka authentication backup was proposed but not user-confirmed;
authentication/ACLs remain required, along with private storage, stable signing
keys, reviewed runtime settings and HTTPS. No VM/Phase 8 completion is claimed.

2026-10-12 Kafka cleanup and authentication preparation checkpoint:
the user confirmed no output from the exact-name filtered topic listing. The
temporary sahha.synthetic.probe.v1 topic is absent; cleanup is verified from
that report. Broker startup, local sockets, quorum, message roundtrip and
controlled restart persistence were verified previously. Client authentication,
ACLs and application integration remain open. Inspected existing service Kafka
properties: bootstrap endpoints and producer/consumer settings are present;
explicit SASL settings were not found in the inspected application properties.
Prepared a metadata-preserving, non-overwriting configuration backup as the next
single VM command. Backup creation and all authentication changes remain pending.

2026-10-11 Kafka probe-deletion handoff:
the user reported the targeted delete command done. Acknowledgement is recorded;
topic absence is not yet verified. Prepared a read-only exact-name filtered
topic listing. Kafka client authentication/ACLs, application topic provisioning
and application integration remain open after this infrastructure smoke test.

2026-10-11 Infrastructure-running and cleanup checkpoint:
the user reports Kafka, Redis and PostgreSQL running correctly. Kafka startup,
loopback sockets, quorum, message roundtrip and controlled restart persistence
have evidence above. Redis authentication/settings and PostgreSQL account
isolation were verified earlier; this latest statement is not a new integration
test. The user advanced after is-enabled instructions without supplying its
output; startup-link creation is confirmed but no VM reboot test is claimed.
Prepared exact-name deletion of only sahha.synthetic.probe.v1 and its synthetic
test message; no application topics or other service data are targeted. Cleanup
result remains pending. Kafka client authentication/ACLs and application runtime
integration are still required before considering the deployment complete.

2026-10-11 Kafka boot-link checkpoint (user-confirmed):
the user reported the expected Created symlink output for
/etc/systemd/system/multi-user.target.wants/kafka.service. Startup-link creation
is confirmed from that report. Explicit is-enabled output and a real VM reboot
test remain pending. This command did not restart the running broker.

2026-10-11 Kafka restart-persistence checkpoint (user-confirmed expected output):
the user confirmed the post-restart consumer again returned the original
sahha-kafka-check-20261011-01 marker and one processed message. No additional
producer command was instructed between the initial and subsequent reads.
Combined with new PID 5694 and the later start timestamp, this verifies the
record survived a controlled service restart. It does not establish power-loss
durability, redundancy or full application integration. Boot enablement and
probe-topic cleanup remain pending, as do application topics and client security.

2026-10-11 Kafka restart recovery checkpoint (user-supplied properties):
after the user acknowledged the restart, systemctl show reports MainPID=5694,
NRestarts=0, ExecMainStartTimestamp=Sun 2026-10-11 16:03:51 UTC,
ActiveState=active and SubState=running. The PID changed from 3440 and the
start timestamp advanced, verifying process replacement and running state.
No automatic restart is reported. Existing-message readback is still required
before claiming persistence across restart; do not produce another marker.

2026-10-11 Kafka message-roundtrip checkpoint (user-confirmed expected output):
the user confirmed the consumer output matches sahha-kafka-check-20261011-01
and Processed a total of 1 messages. The synthetic producer/consumer roundtrip
passes based on that confirmation. The marker remains in partition 0 of
sahha.synthetic.probe.v1 for a controlled restart check. Do not resend it before
post-restart readback. Restart persistence, boot enablement, probe cleanup,
application topic provisioning and client-security checks remain pending.

2026-10-11 Kafka producer handoff:
the user acknowledged the producer step and requested continuation without
supplying output or exit status. Prepared a consumer with explicit partition 0,
earliest offset, one-message limit and a 10000 ms no-message timeout. Message
delivery remains pending exact readback; acknowledgement alone is not counted
as a verified roundtrip. Restart persistence and boot enablement remain pending.

2026-10-11 Kafka probe-topic handoff:
the user requested the next step after topic creation instructions without
supplying the creation output. Prepared a single-line synthetic message sent
through stdin to the console producer with --sync and --request-required-acks all.
The producer exits after input EOF and waits for acknowledgement; with one
replica this is not redundant storage. Topic creation output, send result,
consumer readback and restart persistence remain unverified. No application
topic or profile is changed. Inspect any prior topic-creation error first.

2026-10-11 Kafka live quorum checkpoint (user-supplied output):
the broker endpoint returned cluster ID 8GgFebaBSvCO9YkQUXSiNg, leader 1,
leader epoch 1, high watermark 845, follower lag/time both zero and no observers.
Its single voter is node 1 with directory ID VlrLTBNKQYaDtb3NUabsWQ and endpoint
CONTROLLER://127.0.0.1:9093. Live protocol access and expected quorum identity
are verified. This single-node result does not prove redundant replication.
Prepared explicit creation of the existing repository probe-topic name for a
synthetic-only CLI message test. No application profile is activated. Topic
creation, message roundtrip, restart, boot enablement and client security remain
pending; test topic cleanup will follow the message/restart checks.

2026-10-11 Kafka loopback listener checkpoint (user-supplied ss output):
both 9092 and 9093 listen at [::ffff:127.0.0.1], owned by Java PID 3440 (file
descriptors 165 and 135 respectively). This is IPv4-mapped IPv6 loopback, not a
wildcard local bind. Peer Address *:* does not change the local bind restriction.
Socket isolation for the two configured listeners passes. Metadata-quorum query,
producer/consumer roundtrip, restart, boot enablement and client-security checks
remain pending; loopback binding alone does not authenticate local clients.

2026-10-11 Kafka first-start checkpoint (user-supplied status and logs):
kafka.service is loaded and active (running), started at 15:52:03 UTC with Java
PID 3440, still running 49 seconds later. Command line confirms -Xms256m -Xmx512m,
/var/log/kafka diagnostics and /etc/kafka/server.properties. Reported service
memory is 354.4M at that instant, not a sustained-load measurement. Logs show
broker 1 listening on 127.0.0.1:9092, transition STARTING to STARTED, Kafka 4.3.1
and Kafka Server started at 15:52:06 UTC. First broker startup is verified.
Boot enablement remains disabled despite preset: enabled. Independent socket
inspection, broker protocol/roundtrip, restart and client-security checks remain
pending. Startup output alone does not complete those gates.

2026-10-11 Kafka systemd reload handoff:
the user requested the next step after daemon-reload instructions without
supplying output or exit status. Prepared the first service-start command;
no start result, listener check or broker readiness is yet verified. Starting
the unit runs Kafka as kafka with the saved configuration and existing storage;
it does not format storage or enable startup at boot. Review any earlier
verification/reload errors before starting.

2026-10-11 Kafka unit verification handoff:
the user requested the next step after systemd-analyze verify instructions but
did not supply its output or exit status. Advancement is acknowledged; a captured
verification pass is not claimed. Prepared daemon-reload to load unit definitions;
it does not start or enable Kafka. Any verification diagnostics require review
before proceeding. Reload result and all runtime checks remain pending.

2026-10-11 Kafka unit cleanup checkpoint (user-confirmed):
the user reported no output from the targeted sed command removing EOF-only
lines. Command completion is acknowledged; post-edit contents and systemd
validation are not yet supplied. Next perform static unit verification, which
does not start the broker. Reload, start, enable and runtime checks remain pending.

2026-10-11 Kafka unit-file write checkpoint (user-supplied transcript):
the corrected tee heredoc completed after an unindented closing EOF and returned
to the normal prompt. Its printed contents include the intended service settings
plus an earlier indented EOF line that became literal file content. Prepared a
targeted sed edit deleting only lines consisting of EOF and optional whitespace.
File cleanup and systemd validation remain pending; no start/enable is claimed.

2026-10-11 Kafka service-file input recovery checkpoint (user-supplied transcript):
the tee command was entered without its heredoc opener on the same line, so tee
continued reading terminal input instead of stopping at the typed EOF. The user
confirmed Ctrl+C restored the normal prompt. The unit may contain literal
delimiter lines and is not validated. Prepared a shorter tee command with its
heredoc opener attached and visible output; it replaces only this incomplete
unit file. Storage metadata is unaffected; no service start or enable is claimed.

2026-10-11 Kafka metadata-readback checkpoint (user-supplied output):
storage info returned cluster.id=8GgFebaBSvCO9YkQUXSiNg, node.id=1,
directory.id=VlrLTBNKQYaDtb3NUabsWQ and version=1. The persisted cluster/node
identity matches the intended configuration. No reformat is needed.
Prepared a systemd unit using Type=exec, kafka:kafka, /var/lib/kafka working
directory, /var/log/kafka diagnostics and Java heap 256 MiB initial/512 MiB max.
This heap limit is not a total process-memory cap. Basic filesystem restrictions
allow persistent writes to Kafka data/log paths; local PLAINTEXT client security
remains a separate gate. Unit creation, verification, startup and broker readiness
remain pending VM evidence.

2026-10-11 Kafka initial-format checkpoint (user-supplied output):
the format command printed bootstrap feature metadata and reported formatting
the dynamic metadata voter directory /var/lib/kafka/data with metadata.version
4.3-IV0 (feature level 30). No error was included. Initial formatting is recorded
from this output; stored identity readback and broker runtime remain unverified.
Do not repeat format. Inspect the existing metadata next before supervision/startup.

2026-10-11 Kafka cluster-ID checkpoint (user-supplied output):
random-uuid returned 8GgFebaBSvCO9YkQUXSiNg. Recorded this non-secret identifier
for the first KRaft format. Configuration parsing and empty-directory inspection
are already verified above/below; format and broker startup remain unverified.
The prepared command uses /etc/kafka/server.properties, the kafka identity,
/var/lib/kafka working directory and /var/log/kafka diagnostic logs, without
--ignore-formatted. It writes initial Kafka metadata, not a filesystem format.

2026-10-11 Kafka empty-directory checkpoint (user-confirmed):
the initial find command reported failure restoring /home/azureuser because the
kafka account cannot access that directory. Repeating it with env
--chdir=/var/lib/kafka produced no output according to the user. The corrected
check lists immediate entries including hidden files in /var/lib/kafka/data;
this confirms the directory is empty and readable at inspection time. No home
permissions were changed. Storage remains unformatted; cluster ID generation,
formatting and broker startup have not yet been verified.

2026-10-11 Kafka configuration inspection checkpoint (user-supplied output):
after reconnecting and correcting a shell line-break error, kafka-storage.sh info
ran as kafka with /var/lib/kafka working directory and /var/log/kafka LOG_DIR.
It parsed the repaired configuration and reported the sole log directory
/var/lib/kafka/data as not formatted. The original protocol-map parse error is
resolved. This does not prove that the directory is empty or writable, and does
not establish broker readiness. No formatting or broker start has been performed.

2026-10-11 Kafka listener repair checkpoint (user-supplied output):
the initial storage inspection failed parsing listener.security.protocol.map.
After three sed repairs, grep confirms complete listeners and advertised.listeners
on loopback 9092/9093 and PLAINTEXT:PLAINTEXT,CONTROLLER:PLAINTEXT for the map.
Full parser validation remains pending. Leading whitespace explains the earlier
anchored search returning nothing; Java properties allow that whitespace.
Ubuntu announced power-off at 2026-10-10 17:27:40 UTC and SSH closed. The trigger
and Azure allocation state are unknown. No successful storage inspection,
empty-data check, formatting or broker start is claimed.

2026-10-10 Kafka configuration-file permissions checkpoint (user-confirmed):
after the editor, chown and chmod steps, the user confirmed root:kafka 750 on
/etc/kafka and root:kafka 640 on /etc/kafka/server.properties. This verifies the
reported metadata only; the exact saved contents and Kafka parser result are
not yet established. The next storage-info command constructs KafkaConfig and
inspects configured storage without formatting or starting a broker.
Expected for the new data directory: /var/lib/kafka/data exists but is not
formatted, reported as a problem with exit status 1. Only that specific result
is expected; configuration/permission/Java errors or existing cluster metadata
require review. Missing meta.properties alone does not prove an empty directory.
The tool runs without root service privileges and may emit diagnostic logging.
No parser, data-emptiness, KRaft formatting or runtime readiness pass is claimed.

2026-10-10 Kafka configuration preparation checkpoint:
the user advanced after the /etc/kafka creation command; creation success is
user-reported but directory metadata has not yet been separately supplied.
Prepared 25 settings for one combined KRaft broker/controller, explicit loopback
listeners/advertisements at 9092/9093, /var/lib/kafka/data, explicit topic creation,
single-partition/single-replica internal topics and finite event retention.
Retention defaults are seven days or 512 MiB per partition, with 64 MiB segments,
24-hour rolls and five-minute eligibility checks. These are segment-based policy
thresholds, not a total disk quota or a seven-day delivery guarantee; compacted
internal topics and overrides differ. The Windows indefinite-retention/disabled
cleaner overrides are not reused.
This is a local PLAINTEXT bootstrap with no Kafka authentication/encryption/ACL
isolation. Loopback alone does not authenticate local services; client security
remains a gate before application deployment, and 9092/9093 stay closed in the NSG.
The later file/permission confirmation is recorded above. No broker parse,
KRaft format, listener, topic or roundtrip pass is claimed. LOG_DIR=/var/log/kafka and bounded JVM heap belong to the later service
unit, not server.properties. Continue with one explained command at a time.

2026-10-10 Kafka runtime-directory checkpoint (user-confirmed):
the user confirmed all three expected stat results: kafka:kafka 750 for
/var/lib/kafka, /var/lib/kafka/data and /var/log/kafka. This verifies the named
directory ownership/mode checkpoint from the user's report. No data formatting
or broker launch is implied. Keep binaries root-owned, persistent event/KRaft
data under /var/lib/kafka/data, and diagnostic logs under /var/log/kafka.
The configuration directory must be root-owned and kafka-readable, without
write permission for the service group. The subsequent creation command was
acknowledged by the user; the later configuration-file metadata check is above,
while saved-content/runtime checks remain pending.

2026-10-10 Kafka program installation checkpoint (user-confirmed):
after archive extraction into /opt, the user confirmed the expected stat output:
root:root 755 for /opt/kafka_2.13-4.3.1 and its bin/kafka-server-start.sh.
This confirms those two ownership/mode checks from the user's response, not
a recursive permission audit or broker execution as kafka. Program installation
is recorded; the later data/log directory checkpoint is above. Protected
configuration, KRaft formatting, supervision and live broker checks remain pending.
The planned data path is /var/lib/kafka/data; operational logs use /var/log/kafka.
Later configuration must explicitly set log.dirs and LOG_DIR to those paths.

2026-10-10 Kafka service-account checkpoint (user-reported):
after useradd, the user reported UID 999, primary GID 988 and membership only in
GID 988 for kafka. They then confirmed getent passwd kafka matches the expected
record, including /var/lib/kafka and /usr/sbin/nologin. Different UID/GID numbers
are normal. This confirms the service identity from the user's responses, not
an agent-run VM check. The account has not yet been used to start Kafka and
/var/lib/kafka is now confirmed by the later directory checkpoint above.
Do not recreate or renumber the service account.

2026-10-10 Kafka extraction/CLI checkpoint (user-reported):
after the guarded extraction step, the user confirmed the CLI version is correct
for 4.3.1. This records successful extraction and CLI launch from the retained
staging directory based on the user's confirmation, not raw CLI output or an
agent-run VM session. The broker is not yet configured or running. The later
service-account checkpoint above supersedes the earlier pending account step.

2026-10-10 Kafka download/checksum checkpoint (user-supplied VM output):
the archive is /home/azureuser/sahha-kafka-4.3.1.aztWII/kafka_2.13-4.3.1.tgz.
Its supplied 128-character SHA-512 matches Apache's published 4.3.1 archive
checksum exactly, rechecked against the official HTTPS checksum file. This
verifies archive integrity from supplied terminal evidence, not an agent SSH
session or an independent signature check. Retain this directory and archive;
do not repeat the download. The later extraction/CLI confirmation is recorded
above; program installation is now user-confirmed, while broker configuration
and service startup remain unverified.

2026-10-10 recursive Kafka search checkpoint (user-supplied VM output):
the initial command was split after -iname and failed without changing files.
The corrected single-line command returned no matches and no displayed errors
across /opt, /usr/local, /home, /root, /etc, /var/lib, /tmp and /var/tmp. Together
with the initial inventory this found no existing Kafka installation in the
searched locations, but is not proof about all paths or renamed installations.
Proceed with isolated acquisition, preserving any unrelated files. The guide
now supplies three separately explained single-line commands and waits for
the archive hash before extraction. That earlier pending state is superseded
by the matching archive checksum recorded above.

2026-10-10 Kafka inventory checkpoint (user-supplied VM output):
systemctl returned 0 matching Kafka-named unit files; ss showed only its header
for TCP listeners on 9092/9093; the top-level /opt and /home/azureuser glob listing
printed no matches. The latter command suppressed errors. These checks do not
establish absence of Kafka elsewhere or under a different unit name/port.
The subsequent recursive search is recorded above; neither inventory step
performed installation, configuration, storage formatting or service startup.

User working preference: supply one command at a time and explain its purpose,
arguments/options, side effects and expected output. Wait for the user's result
before advancing to the next command.

2026-10-10 Redis authentication/memory checkpoint (user-supplied VM output):
after configuration and service restart, redis-server is active, an unauthenticated
PING returns NOAUTH and the hidden-password connection returns PONG. CONFIG GET
confirms bind 127.0.0.1 -::1, protected-mode yes, maxmemory 268435456, noeviction,
empty snapshot save schedules and appendonly no. Both listeners are loopback only.
Following the VM shutdown on October 9 and reconnection on October 10, the supplied
ss output again shows only IPv4/IPv6 loopback Redis listeners with a new PID.
The shutdown trigger is unknown; neither Azure auto-shutdown nor deallocation is
established by this transcript. Authentication/settings were checked after the
Redis restart, but not repeated after the later VM boot. Only this Redis host
configuration gate is complete; application credentials/integration remain open.

Kafka acquisition instructions now pin the existing native test baseline 4.3.1
and Apache's published archive checksum, verified against official sources on
October 10. The initial combined commands have been superseded by the explained
download/hash-only steps; extraction and CLI checks follow a matching checksum.
No broker startup, storage formatting, topic
creation or VM Kafka verification is claimed. Subsequent installation needs a
dedicated OS account, loopback broker/controller listeners, persistent KRaft data,
bounded retention, systemd supervision and producer/consumer/restart checks.
VM preparation still precedes Azure DevOps pipeline work.

2026-10-09 Redis installation/listener checkpoint (user-supplied VM output):
redis-server and redis-tools are both 5:7.0.15-1ubuntu0.24.04.5; redis-server is
active and loopback PING returns PONG. The final corrected ss command shows only
127.0.0.1:6379 and [::1]:6379 in the Local Address column. Wildcards in the Peer
Address column do not indicate public listening. Initial command typos were
corrected; no install or listener defect is indicated by the final output.
At this earlier checkpoint password enforcement, memory policy and restart
verification were pending; the October 10 evidence above supersedes that state.
The VM policy is 256 MiB with noeviction, preserving expiring rate-limit
counters rather than dropping them under memory pressure. Redis writes can fail
at that limit; inspected Auth code falls back to in-memory throttling and its
authoritative session store, and Communication cache errors use its database
lookup. No live cloud application/fallback verification is claimed. Snapshot/AOF
persistence is disabled for this disposable demo cache. This differs from
the older Windows allkeys-lru example and is not a hard cap on total process RSS.

2026-10-09 VM database provisioning verified through user-supplied command output:
the user ran azure_database.py init as sudo on sahha-demo-vm and supplied its PASS
summary: nine own-database logins, nine wrong-password denials, all 72 cross-service
connection denials, and restricted-role/schema checks. Credentials were reported
saved privately under /etc/sahha/database. This completes the one-time empty
service-database/account provisioning check on the VM, based on supplied terminal
evidence rather than an agent SSH session. No application tables, Flyway migrations,
app accounts or app services were created/started by that helper. Do not rerun init
or regenerate those credentials. Redis is next; its install, authentication,
memory settings and application integration are not yet verified. Full VM readiness
and CI/CD remain open, with VM preparation still preceding pipeline work.

2026-10-09 deployment sequencing decision: the user confirmed finishing VM
preparation first, then building the full CI/CD pipeline. Use Azure DevOps
Pipelines with the existing GitHub source repositories, superseding the earlier
GitHub Actions choice. VM preparation covers database isolation, native private
Redis/Kafka/file storage, protected runtime secrets, service supervision and
HTTPS/Gateway hosting prerequisites; no Docker. Build/test/artifact publication,
approved deployment and post-deployment health checks belong to the subsequent
pipeline task. No pipeline or VM-readiness completion is claimed by this decision.

2026-10-09 automatic database preparation (local verification only): the user
approved automatic credential/database provisioning followed by Flyway on service
startup. Added a self-contained Python 3 helper for the named Ubuntu demo VM and
PostgreSQL 18/main, plus docs/AZURE_DEMO_DEPLOYMENT.md. It creates only nine empty
databases and restricted owners, saves distinct generated credentials in root-only
/etc/sahha/database files before database writes, passes SCRAM verifiers rather
than clear passwords in role SQL, and revokes public database/schema access.
It rejects existing names/state instead of adopting, resetting or rotating them;
partial setup is retained for review. Verify checks cluster identity, private file
metadata, role/ownership/schema boundaries, nine valid logins, nine wrong-password
denials and all 72 cross-service connection denials. It never runs migrations,
seeds app users, changes PostgreSQL/HBA settings or starts application services.

Validation: 15 portable security/contract tests and one real disposable PostgreSQL
18 integration test pass (16/16, 36.655 seconds). Integration runs both complete
90-connection verification passes, proves repeat-init refusal and confirms zero
application tables. The first test attempt hit Windows pg_ctl inherited-pipe
blocking; the exact temporary cluster was stopped and the harness fixed to avoid
capturing a long-lived descendant's pipes. The fresh rerun passes, stops its own
cluster and removes only temporary test data; shared PostgreSQL and project app
services were untouched. Tracker/patch whitespace checks pass. Linux root/sudo,
peer authentication and actual VM execution remain unverified until the user
runs the uploaded helper; no Azure database setup or application release is
marked complete. Existing unrelated changes and open Phase 6/7/8 gates remain.

2026-10-09 Azure bootstrap checkpoint (user-reported, not remotely verified):
the user has explicitly started the on-demand Azure for Students demonstration
deployment, with a USD 100 credit budget, no Docker, and synthetic data only.
The VM is sahha-demo-vm in sahha-demo-rg, Spain Central: Standard D4s_v4,
Ubuntu 24.04 LTS x64, and a 64 GiB Standard SSD managed OS disk. The portal
quoted USD 0.214/hour for compute; disk, public IP and other charges are extra.
The final portal review includes a dedicated NSG and deletion of the NIC/public
IP with the VM. SSH was instructed to allow only the user's source IP; the
effective rules have not been independently inspected.

The user reports successful SSH access after matching the host fingerprint
against Azure Run Command, package updates/reboot, Java 21, four CPUs, roughly
15 GiB usable memory (14 GiB available), and a 61 GiB root filesystem (59 GiB
available). The user also reports the PostgreSQL 18/main checks are correct:
online cluster, version 18, and localhost-only listening. No agent-side remote
authentication, database permissions, migrations, or application tests have
been run. Separate service databases and credentials are not yet verified.

Auto-shutdown is unavailable according to the user's portal; manually stop and
confirm Stopped (deallocated) after each session. Budget alerts remain to be
configured and do not impose a spending cap. No app artifacts, cloud runtime
configuration, application secrets, or application services were deployed by
the agent. Existing local/synthetic profiles are not approved for public cloud
use. Earlier no-cloud checkpoints are historical: the user now authorises this
guided demo bootstrap, not a production release or a claim of full readiness.
The Phase 6 joint-treatment browser/history/document gate and all-ten-stage
acceptance rerun remain open, as do the other Phase 7/8 exit criteria; central
audit history remains explicitly deferred. Dashboard completion states are
unchanged.

2026-10-07 drawer repair verified: extended the existing page-containing-block
exception to ManagementDrawer in both workspace shells. Organisation creation,
departments, staff invitations and patient registration now use viewport-sized
drawers with reachable fields/actions, preserving the design, component markup,
API contracts and focus/scroll handlers. The new npm run test:management-drawers
command first reproduced the unfixed 1366x768 geometry, then passed all 28 real
Chromium scenarios: four forms at 1366x768, 1440x960, 1280x600, 390x844, 375x667,
800x480, plus reduced motion at 390x844. Checks include every field's actionability,
footer reachability before/after validation, horizontal fit, focus wrapping,
Escape/Cancel, focus return and body-scroll restoration. Synthetic API responses
are intercepted; unexpected requests or writes fail. This verifies frontend
layout/integration, not a fresh live-backend business-flow acceptance run.
All 364 frontend tests across 54 files and the TypeScript/production build pass.
Script syntax and git diff --check pass. Temporary browser/Vite stopped; all 24
project setup ports are closed. Backend services/databases were not started or
changed. No cloud provisioning, push or wider Phase 6/8 completion is claimed.

2026-10-07 initial diagnosis (before the verified repair above): the user reported seeing only part of an
organisation creation form. An isolated real-Chromium layout diagnostic with
intercepted synthetic API responses reproduced inaccessible bottom controls at
1366x768, 1280x600 and 390x844. ManagementDrawer is rendered inside the animated
page; its retained workspaceIn transform makes the fixed overlay page-bound,
while page overflow:hidden and the modal's body-scroll lock prevent recovery.
At 390x844, the panel is 1508px tall and cannot scroll internally; its footer
ends at y=1374. At 1366x768 the footer still ends at y=797 after panel scrolling.
An ephemeral browser-only style probe releasing the page transform/clipping
restored viewport-sized panels and reachable footer controls in all four tested
viewports (also 1440x960). No production CSS/component change was applied.
The existing live-workspace.css exception covers WorkflowDrawer only, not
ManagementDrawer. Department, staff-invitation and patient-registration forms
also use ManagementDrawer and require regression checks; their failure has not
yet been independently reproduced. Temporary Chromium/Vite were closed and all
24 project setup ports verified closed. This is a UI defect, not a backend login
or organisation-creation API failure; full acceptance/cloud readiness remain open.

2026-10-05 shutdown checkpoint: the user requested stopping everything after
manual testing. Verified the exact manual launcher identity, requested its
graceful stop and observed successful reverse-order cleanup. The frontend, all
twelve applications, synthetic PostgreSQL, Redis, Kafka and SeaweedFS are stopped.
All 24 setup ports are closed, the launcher exited, the generation lock is
released and no application ownership records remain. Data and account files
were retained. Shared PostgreSQL on 5432 remains running and was not changed.
No application fixes or acceptance completion are claimed by this shutdown.

2026-10-05 manual-testing checkpoint: at the user's request, started and left
running all twelve backend applications, the real-API frontend at
http://127.0.0.1:5173, and the existing isolated PostgreSQL, Redis, Kafka and
SeaweedFS dependencies. Read-only setup preflight passed with twelve fresh JARs;
all application liveness/readiness checks passed. Real browser login and workspace
entry passed for platform admin, organisation admin, both doctors, receptionist
and patient (including the patient's Continue action to /patient/overview).
Only temporary smoke browser sessions were logged out and closed. Retained
synthetic data and existing credentials were preserved; no reset, source changes,
Docker, cloud provisioning or full acceptance rerun. Email delivery is disabled
and file scan decisions remain synthetic-only, not production malware scanning.
This manual startup does not close Phase 6/8 or the outstanding mobile gate.

2026-09-29 resumed checkpoint: the latest retained-data run completed nine stages
and 351 assertions, including 103 referral-browser, 51 patient-browser/booking-
retry, and 23 attachment-browser checks. The shared-care recovery stage passed
20 checks. Both doctors' new treatment appointments reached finalised clinical
records and Kafka-completed appointments, but their stage then failed because
the test requested shared history with size=100 while Clinical permits at most
50. No corresponding application defect is established. All services/helpers
stopped and the report verified cleanup.
The test now uses the actual 50-item limit. Its journalled joint-treatment grant
is resumed and revoked before the old no-care denial stages, so valid continuing
care is never treated as a leak or silently revoked to satisfy another test.
Browser revocation has its own positive checkpoint; an API revocation alone
cannot mark an interrupted browser check complete. Validation is pending.
The latest full tooling run passes 173 tests (one optional skip). The subsequent
live run revalidated the first five stages, then passed Doctor A's desktop
history/PDF journey but timed out during Doctor B's mobile journey. It did not
revoke the active referral or fabricate browser completion; all services/helpers
stopped with cleanup verified. Four additional real Gateway reads separately
proved both doctors can read both new finalised records through shared-care,
including exact synthetic contents, ownership/context and current authority.
Added per-action browser diagnostics and private synthetic failure screenshots
to isolate the mobile timeout; application code remains unchanged.
The existing intercepted shared-care browser-contract scenario passes at both
1440px and 375px. This is not live-backend proof. The next native run records
the failing action and redacted API error statuses without response payloads.
No release/cloud readiness claim.

2026-09-29: the user resumed testing after the verified two-repository push.
The previous Kafka cleanup failure is traced to Windows parent-PID reuse: an
unrelated browser helper predates the retained Kafka process record by hours.
Native-helper cleanup now checks creation times without adopting/stopping older
processes; genuine unknown children and missing ownership evidence still refuse
shutdown. The acceptance runner now checkpoints safe original stage diagnostics
before cleanup and separately records cleanup failure. All 19 focused tests and
166 tooling tests pass (one optional skip). The resumed native run failed at
Kafka startup before any application stage; cleanup verification passed.
The obsolete offset-zero KRaft checkpoint has a Windows read-only flag, causing
Kafka's obsolete-snapshot deletion to fail. With the broker stopped, backed up
both exact checkpoints under the private generation's
`kafka/recovery-backup-20260929`, verified SHA-256 equality, and cleared only the
obsolete checkpoint's read-only attribute. Both contents and the current
checkpoint's attributes remain unchanged. Kafka restart/cluster identity, nine-topic
roundtrip and owned shutdown pass. Kafka removed the obsolete checkpoint during
normal recovery; its exact backup is retained.
The next live attempt passed the same five stages/154 assertions, then failed
inside referral client setup/cleanup; all helpers stopped with cleanup verified.
Its combined fixture creates 27 logins before the six shared-care client logins,
exceeding the normal 30-per-IP/15-minute budget. Partial-login cleanup wrongly
attempted logout with CSRF-only cookies and hid the original error. The helper
now preserves primary failures and only logs out authenticated clients. Full
acceptance alone gets a finite 120-login synthetic allowance; throttling remains
enabled, other limits/windows and normal/production configuration are unchanged.
New regression tests and the next live run are pending. All 364 frontend tests
and the production build pass again on 2026-09-29.
No application feature changes, reset, Docker, cloud provisioning or additional
push is included.

2026-09-28 publication checkpoint: the user requested publishing the current
frontend and backend source. Use the existing backend
`origin/feature/organisation-service` branch and frontend-only export to
`frontend-origin/main`; do not force-push or merge unrelated remote branches.
Source, tests, migrations, native tooling and documentation are included; local
credentials, synthetic databases/journals, logs, dependencies and build output
remain excluded. Both destination branches matched their local counterparts
after fetching. Publication is a source checkpoint, not release acceptance.

The 2026-09-27 native report is FAILED after five completed stages (154 assertions):
registry/scheduling/patient visibility, Clinical/corrections/Kafka completion,
two private-file stages and messaging/Kafka/isolation. Later shared-care/browser/
joint-treatment stages are not verified by that run. Its final cleanup check
reported occupied Kafka ports 19092/19093 and did not record cleanup completion.
A fresh 2026-09-28 check finds zero project listeners; the remaining project-linked
Java process is an unrelated IntelliJ build helper and is left untouched.
The recorded automated baseline below remains valid; full-app/cloud readiness
is still unverified. No application changes or new full-suite run in this
publication task.

2026-09-27: the user authorised full-application testing. Phase 6 exit verification
and the Phase 8 acceptance gate are now active; earlier pause notes are historical.
Use only synthetic fixtures, preserve retained data and record actual outcomes.
Do not add Audit history, Docker or cloud resources. Shut down owned helpers and
services after tests; shared PostgreSQL and unrelated IDE processes stay untouched.
No full-app completion or cloud-readiness claim yet.
Baseline progress: all 364 frontend tests and the production build pass. The
existing tools command passed 151 tests (one optional infrastructure skip), but
omitted the attachment runner contracts; added those four to the normal command.
The full backend reactor is running. Added five booking-retry regression cases
to explicitly test staff/patient original requests and conflicting substituted
requests after rescheduling. No production booking fix has been made yet.
The tools rerun passes 155 tests (one optional skip). The backend reached Scheduling
after the earlier modules passed; corrected a missing import in the newly added
regression test. Running that reproducer independently before continuing the reactor.
The reproducer confirmed the production bug: original staff/patient requests
conflict after rescheduling, and substituting the new time is wrongly treated
as the original command. Booking now compares the existing append-only BOOKED
snapshot (bound to organisation, appointment and actor/type), never mutable time.
No migration, historical rewrite or cross-service data write is needed. Added
HTTP/database coverage for reschedule/retry identity and no duplicate audit/events.
Validation of the correction is in progress; the full-app gate is not complete.
Scheduling now passes all 85 tests and packaging, including the five red/green
retry cases and real HTTP/database regression. Added a journalled joint-treatment
acceptance helper for each doctor's own new encounter, immutable finalisation,
Kafka completion and real browser shared-history/PDF access and revocation.
The new live helper is unverified; completing the remaining backend modules
and the single-session acceptance runner is next.
Added the single-session acceptance runner, reusing existing retained-data gates
without replacing fixtures or restarting the entire platform for every feature.
It covers registry/scheduling, Clinical/Kafka, private files, messages, referral
and patient browser inbox recovery, attachments and new two-doctor treatment.
Patient recovery now explicitly replays original bookings after rescheduling.
The runner labels retained WebSocket evidence as recovery, not new live delivery.
Runner contracts and native execution remain pending.
Automated baseline verified: 1,046 backend tests pass across all twelve apps and
shared-session, with one optional legacy native-storage skip; every application
packages successfully. Coverage used the initial reactor's completed modules,
the corrected Scheduling module and the remaining-module package run. All 364
frontend tests/build and 159 tooling tests pass (one optional tooling skip).
The real browser/Gateway/Kafka/storage acceptance was started; its failed-run
result is recorded in the 2026-09-28 checkpoint above. No full-app or
cloud-readiness completion claim yet.

2026-09-26 verified checkpoint: secure NEW-UPLOAD message attachments are complete
for the synthetic internship V1 workflow. Up to five PDF/PNG/JPEG files accompany
a text message in the existing doctor messenger. File V5 owns private bytes,
upload identity, quarantine, immutable scan decisions, audit and one-use grants;
Communication V5 owns immutable message references and fresh original-participant
authority. Exact send retries preserve both body and file IDs. Attachment history,
upload, send, metadata, grant and byte reads enforce their required authority;
messaging grants no patient-record access and cannot reuse clinical documents.
File IDs and filenames are not added to Kafka events.

Verification: 239 affected backend tests pass (109 Communication, 103 File,
27 shared-session), with executable packages. One optional legacy native-storage
test is skipped; actual private storage is verified by the new native gate.
All 26 focused messenger/attachment frontend tests and the production build pass.
Four attachment runner contract tests pass. The 45 retained migrations have zero
pending, and migration prerequisites pass 101 database-isolation assertions.

The attachment-only real React/Gateway/private-storage gate passes 29 assertions:
browser upload and scan-gated send, unsent/quarantined denial, recipient PDF
download with exact byte comparison, reload and mobile fit, exact/conflicting
send retries, role/tenant/unrelated-user denials and actor-bound single-use tokens.
No mocked API responses or new patient-record grants. Interrupted runs journal
immutable commands privately; recovery reuses their IDs and never fabricates
positive browser evidence. Full-application testing and Kafka were not started.

The clean decision uses the explicitly enabled synthetic scan hook, not a real
malware scanner. Production scan integration and abandoned-upload retention
remain deployment hardening; never enable the synthetic hook in production.

Cleanup verified: all twelve project apps DOWN, no project listeners, owned
browser/frontend/Redis/storage/isolated PostgreSQL stopped. Shared PostgreSQL
5432 and unrelated IDE helpers were left untouched. Phase 6/8 and cloud readiness
remain open pending the separately authorised combined acceptance gate.

2026-09-26 verified checkpoint: patient in-app/WebSocket appointment notifications
are complete. The inbox uses fresh own-active-registration access from Patient,
separate patient/org persistence and socket principals, and session/ownership
checks on every incoming/outgoing frame. Approved patient authentication does not
grant staff membership or relax staff inbox restrictions. All nine appointment
event types have projection coverage; historical consumed events are not re-notified.

Verification: 241 affected backend tests and executable packages pass (144
Notification, 70 Gateway, 27 shared-session; no skips). All 350 frontend tests and
the production build pass after the final UI fix. All 151 tooling tests pass
(one optional infrastructure skip); 43 retained migrations and 101 database
isolation checks were verified. Four real-Chromium layout regressions pass.

The real React/Gateway/Kafka patient gate passes 49 assertions, covering six
durable alerts across five lifecycle types, five journalled live deliveries and
one explicit offline REST recovery. Earlier interrupted runs supplied the retained
live evidence; retries preserve appointment/command/notification IDs and do not
misrepresent recovered events as fresh frames. Role/resource/CSRF denials,
read/reload/mark-all recovery and desktop/mobile checks pass without mocked APIs.

The native gate exposed a real soft-shell dropdown stacking bug: main content
intercepted alert clicks on desktop and mobile. A red/green browser regression
confirmed the cause; only an open notification menu raises the topbar layer.
The existing design, closed-header behavior and authorisation rules are preserved.
Retained-run recovery also now reads progressed appointments by their known ID.
Scheduling's original-booking retry after rescheduling remains an explicit
full-app acceptance item, not a silently fixed production behavior.

Cleanup: all twelve project apps DOWN, zero project listeners; owned native
helpers and browser/frontend stopped. Shared PostgreSQL 5432 is retained.
The remaining older Java match is IntelliJ's JPS build helper (idea64 parent),
not a Sahha service or test runtime; it was identified and left untouched.
Message attachments, combined referral/shared-care/new-treatment acceptance and
full-app/security checks remain open. No Docker or Azure provisioning was done;
cloud readiness is not claimed.

2026-09-24 verified checkpoint: six-event referral notification consumer, private
frontend alerts and Notification V4 persistence are complete. The expanded backend
package passed 147 tests (120 Notification + 27 shared-session); all 339 frontend
tests/build passed; the tools command passed 147 tests with one optional
infrastructure skip. All 42 retained-generation migrations and 101 isolation
checks passed. The real React/Gateway/Kafka gate passed 103 assertions covering
all six lifecycle types: nine observed WebSocket deliveries and one interrupted-
run REST recovery, plus read/reload recovery and user/organisation isolation.
The Windows Kafka retention file-lock failure was repaired using a separate
synthetic-only retained config, without resetting data or duplicating the pending
referral. All twelve apps are DOWN; zero project listeners/owned runtimes remain.
Shared PostgreSQL 5432 is untouched. See Phase 6F5.

Earlier verified checkpoint (2026-09-21): shared-treatment creation is integrated
into the existing referral composer with explicit scope/consent acknowledgement
and retry-safe immutable commands. All 319 frontend tests, the production build,
and eight intercepted-Gateway desktop/mobile creation cases passed. The native
shared-treatment gate passed 112 real Gateway assertions across Communication,
Clinical and File, including both doctors' finalised history/private PDF access,
pending/role/org/patient denials, revocation of an outstanding token, independent
grants, recipient completion and expiry. All 41 service migrations applied with
zero pending; 101 database-isolation checks passed. The tooling suite passed
142 tests, with one optional infrastructure test skipped. See Phase 6F4.

The earlier Clinical/File owner-boundary suites passed 214 backend tests (one
optional native-storage test skipped); they were not rerun in this frontend/
acceptance slice. The live gate verifies native private storage with synthetic
scan status, not a production malware scanner. Referral notifications are now
verified separately in Phase 6F5. Each doctor's new treatment appointment/
consultation journey and the combined browser referral/history/file exit journey
remain for full-app acceptance. Message attachments are still open; Phase 6 is
not complete and no cloud readiness is claimed.
Cleanup verified all twelve project apps DOWN, zero project listeners and zero
owned native/application runtimes. Shared PostgreSQL 5432 remains untouched.

The user approved a feature-first release scope on 2026-09-20: finish referrals,
patient in-app/WebSocket notifications, and new-upload message attachments, then
run full application acceptance and fix critical/security-blocking bugs before
Azure deployment planning. Central Audit ingestion/history/query work is deferred;
existing service-local audit controls remain mandatory. Each doctor records their
own treatment through their own appointment/consultation. Fresh-checkout/empty-data
verification moves to the final release gate; it no longer blocks these features.

Previously verified foundation evidence (not completion of the new scope):
The installed-machine ordered retained-data gate is COMPLETE: all 16 stages pass
after repairing Windows recycled-parent-PID cleanup. Fresh-checkout/empty-data and
clean-machine acceptance remain open for the final gate. Live browser messaging
now passes 48 delivery and 45 complete
restart-recovery assertions through Gateway/Kafka, preserving one message and its
private notification. All 113 affected backend, 226 frontend and 136 tooling tests
pass, with production frontend/executable-JAR builds. The final audit finds zero
project listeners/owned synthetic runtimes; shared PostgreSQL 5432 is retained. The
post-finalisation explicit-source handoff and selected Clinical/File acceptance
now pass 81 native assertions in three serial batches (28/29/24), including
expiry, revocation and an outstanding download-token denial. No ongoing care or
patient-wide access is inferred. Messaging recovery/repeat passes 51/51 checks after
the verified Notification cookie-setting repair. Primary-file recovery/repeat
passes 22/20, fresh second-file upload/repeat passes 24/20, and original-file
preservation after the second upload passes another 20. Clinical recovery/repeat
passes 31/31; patient/appointment gates and all four application smoke batches
pass. Fresh empty-generation and clean-machine acceptance remain open.
The user requested completion of all in-scope
pre-cloud work on 2026-09-14. Work toward that gate without provisioning Azure;
use small temporary verification batches and stop every owned helper afterward.
Health/readiness is verified across all twelve applications: 154 policy tests
and 108 packaged smoke assertions. Cross-service API conventions now pass full
regression: 888 backend tests passed, one optional storage test skipped; all 14
reactor projects and twelve executable JARs succeeded. Sixteen tooling tests pass.
Earlier recipient selected-content previews passed 216 frontend tests and 32
synthetic browser checks; the source-selector follow-up passed 225/34. The latest
226-test suite and real messaging 48/45 gate above supersede those messaging
verification gaps, not the remaining full referral/shared-care journey. Temporary
helpers are stopped after each verification batch; shared PostgreSQL is retained
for its other databases. See `docs/HEALTH_READINESS.md` and `docs/API_CONVENTIONS.md`.
2026-09-15 database foundation: 34 tooling tests and the native migration/reset/
recovery gate pass (101 isolation checks per matrix run, 45 lifecycle assertions).
All nine service migrations apply and revalidate under their own logins. Reset
preserves old generations. Eight synthetic identities, two organisations, two
departments, eight memberships, six staff invitations/placements and four doctor
profiles are now seeded through guarded Auth tooling and real Gateway APIs.
The live role/repeat/refusal gate passed in 288 seconds (57 initial/51 repeat
Gateway assertions); 201 Auth/session tests and 49 tooling tests pass. Phase 2
V1 exit criteria are complete; public organisation onboarding stays deferred.
Temporary applications, PostgreSQL and Redis stop after each batch. The isolated
Redis authentication/TTL/key-cleanup probe passes. Auth's enum adds two synthetic
bootstrap audit event types; no frontend source changed in this slice. See
`docs/SYNTHETIC_BOOTSTRAP.md`. Later patient/Clinical/File/messaging seed slices
are verified below. The complete ordered retained-data demo now passes; fresh
empty-generation acceptance remains a carry-over.
2026-09-16: 53 tooling tests and the 148-second native infrastructure gate pass.
Redis, Kafka and SeaweedFS restart with retained identities/data; all eleven
listeners are verified against their exact owning processes and loopback allowlist.
Occupied ports, changed configs and injected failure cleanup are covered. The
unused SeaweedFS Iceberg endpoint is explicitly disabled. Temporary helpers stop.
Cloud readiness is NOT achieved: older foundation/bootstrap work, remaining
Phase 6 workflows/attachments, security hardening and pre-cloud acceptance
remain required. Deferred production onboarding and extra patient document
visibility do not become V1 scope merely because the user asked to finish V1.
Audit's owned PostgreSQL/Flyway foundation is verified; central ingestion and query
APIs are now deferred, not complete. Audit business HTTP stays denied.
Earlier backlog-first sequencing is superseded by the approved feature-first scope.
See `docs/APP_REVIEW_2026-09-11.md`.
Do not enable deferred healthcare modules or provision Azure resources.

## 3. Phase 0 — Context and baseline

Status: `COMPLETE`

Completed:

- [x] Capture the internship product definition, users, workflows, constraints,
      technologies, boundaries, and success criteria.
- [x] Inspect the Sahha backend scaffold.
- [x] Inspect the existing frontend source and its integration contract.
- [x] Identify the mismatch between the broad frontend and focused internship
      scope.
- [x] Establish the existing frontend as the approved UX baseline.
- [x] Create durable repository guidance and a living implementation plan.
- [x] Record the planned service boundaries and cross-service rules.

Validation evidence:

- Sahha contains only four generated Spring modules and no functional domain
  implementation.
- The external frontend contains role-aware routes, mock workflows, partial
  REST adapters, typed contracts, and tests.
- No application source was changed.

## 4. Phase 1 — Repository and platform foundation

Status: `IN PROGRESS` (core foundation delivered; carry-over tasks remain).

Goal: produce a reproducible local platform on which vertical slices can be
built safely.

Tasks:

- [x] Initialise or confirm the Sahha Git repository and add an appropriate
      `.gitignore`.
- [x] Flatten or standardise the generated nested module layout.
- [x] Decide and document Maven structure: aggregator parent plus independently
      deployable services.
- [x] Define and create the standard source, resource, and test package
      structure for all current services.
- [x] Verify Java 21 and the selected Spring Boot/Spring Cloud versions by
      resolving dependencies and running the current module context tests.
- [x] Migrate the frontend from `C:\Users\LENOVO\Desktop\codex` into
      `sahha/frontend`, excluding generated/dependency/repository files.
- [x] Preserve a working mock-mode frontend before any API integration.
- [x] Rebrand runtime names and visible Aegis identity to Sahha.
- [x] Feature-flag or remove deferred modules from V1 navigation without
      discarding reusable UI assets.
- [x] Add Config Server as an infrastructure component.
- [x] Enable and configure Eureka Server.
- [x] Configure Gateway discovery, Auth/JWKS routing, request IDs, safe CORS,
      stateless browser-cookie forwarding, baseline security headers, and
      RS256 access-cookie validation at the edge.
- [x] Add `/api/v1` routes for every implemented domain slice. Central Audit
      routing belongs with its unimplemented Phase 7 query API.
- [x] Create service skeletons for Organisation, Scheduling, Clinical,
      Communication, Notification, File, and Audit.
- [x] Add one shared IntelliJ run configuration per application plus
      infrastructure and all-service compound configurations.
- [x] Implement explicit local health/readiness policies, public probe isolation,
      redaction and failure/recovery tests across all twelve applications.
- [x] Finish packaged-service health smoke verification for all twelve
      applications: 108 assertions; final Gateway/Audit checks passed 2026-09-14.
- [x] Add baseline logging, Problem Details, OpenAPI, and resource-server
      conventions. Verified 2026-09-14: safe protocol-error handlers in eight
      APIs, edge-generated Gateway errors, conjunctive documented cookie/CSRF/
      file credentials, correlation/error schemas and safe logging defaults.
      All 177 new API regression tests and the full backend build pass. Existing
      session/permission/resource checks remain enforced. Phase 7 structured
      observability and comprehensive log/privacy acceptance remain separate.
      See `docs/API_CONVENTIONS.md`; sixteen tooling tests pass.
- [ ] Document and verify reproducible native local startup and Azure-ready
      service configuration. Docker Compose is no longer required (user decision
      2026-09-10); Azure deployment execution belongs to Phase 8.
- [x] Provision separate local PostgreSQL databases, restricted login owners,
      and credentials for every stateful internship service.
- [x] Configure each stateful service to use its owned database and validate
      its schema through Flyway.
- [x] Complete Audit's owned metadata-only Flyway V1, append-only/duplicate
      constraints, guarded isolated-schema tests and closed business HTTP policy.
- [x] Connect Auth Service to `sahha_auth`, validate its schema through Flyway,
      and give automated tests an isolated guarded `sahha_auth_test` database.
- [x] Establish the initial Flyway convention in Auth Service.
- [x] Establish the initial transactional-outbox template in Auth Service.
- [x] Add root native build/test/start/stop/status/dependency-inspection commands
      and operational documentation, with scoped process ownership checks.
- [ ] Add safe deterministic synthetic seed/reset and fresh-machine infrastructure
      bootstrap commands. Current native launcher intentionally does not reset data.
      Account/role, dependency and Clinical/demo slices are verified, including
      the ordered retained-data sequence. Fresh-checkout/empty-generation and
      full clean-machine acceptance remain open; verified slices follow.
- [x] Add an independent native synthetic PostgreSQL generation, restricted
      database owners, service settings, migration verification and recoverable
      reset. Verified 2026-09-15 on Windows: 34 tooling tests; 101 database-isolation
      checks per native matrix; 45 migration/repeat/reset/recovery assertions.
      All nine services apply and revalidate their own existing Flyway scripts.
      Exact identity/process/path guards and private credentials are enforced;
      old data survives reset and development PostgreSQL is never adopted.
      See `docs/SYNTHETIC_BOOTSTRAP.md`. This is not the complete demo seed.
- [x] Add isolated native Redis/Kafka/SeaweedFS bootstrap/protocol/restart checks.
      Verified 2026-09-16: exact process/listener ownership, password/signature and
      anonymous-denial checks, Kafka delivery, retained cluster/object identities,
      occupied-port/edited-config refusals and failure cleanup. Existing global
      services/data are untouched; all eleven helper ports stop. Installation is
      explicit/manual and full clean-machine workflow acceptance remains open.
- [x] Verify generation-scoped application batches covering all twelve services,
      consumed Config markers and live Gateway role checks (2026-09-16/17).
      Foundation, Clinical/File and collaboration pass 63 operational assertions
      each; Audit passes 54 (243 across 27 service starts). Kafka-enabled startup
      caught missing Boot Kafka starters in Auth/Organisation/Patient; fixed and
      verified with eight targeted context assertions. Full workflow remains open.

- [x] Add and verify one guarded, ordered native setup/demo command on the installed
      machine. Verified 2026-09-20: all 16 retained-data stages pass in 43 minutes,
      preserving 58 identifiers and the active generation, with stable source/JAR
      fingerprints and cleanup between batches. All 136 default tooling tests pass;
      the opt-in native refusal/failure-cleanup test also passes. A Windows recycled
      parent-PID cleanup defect is fixed and has regression/live evidence. No
      fresh installation, renewed share or duplicate message is inferred.

Exit criteria:

- [ ] A new developer can start the infrastructure from documented commands.
- [x] Gateway, Eureka, Config Server, Auth, Organisation, and Patient services
      report healthy.
- [x] Foundation clients register with Eureka and receive non-secret externalised
      configuration; verified via `native-v1` registration metadata on 2026-09-11.
- [x] The migrated frontend runs in mock mode from `sahha/frontend`.
- [x] Baseline backend tests and frontend typecheck/tests/build/browser checks
      pass.
- [x] Documented native service readiness/dependency checks pass across all
      twelve applications (108 packaged assertions, 2026-09-14).
- [ ] Verify Azure health when the authorised deployment is provisioned in
      Phase 8; local health checks do not prove cloud deployment readiness.

Validation evidence:

- Git repository initialised on `main`; no commit was created.
- Audit foundation (2026-09-13): 50 Audit tests and 12 native-runner tests pass.
  Native JAR startup applies V1 to owned `sahha_audit`; repeat startup validates
  it without reset. Audit registers in Eureka with Config `native-v1`; health,
  readiness and liveness are UP. Business requests are denied without session
  cookies. See the dated change log and `docs/AUDIT_PERSISTENCE.md` for scope.
- Four nested generated modules were flattened without discarding their files.
- Root Maven parent/aggregator and Maven Wrapper cover 12 independently
  runnable applications: Discovery, Config, Gateway, Auth, Organisation,
  Patient, Scheduling, Clinical, Communication, Notification, File, and Audit.
- The generated Windows Maven Wrapper was patched to handle a normal
  non-symbolic-link Maven home path in Windows PowerShell.
- Java `21.0.12`, Maven Wrapper `3.9.16`, Spring Boot `4.1.0`, and Spring Cloud
  `2025.1.2` resolved successfully.
- `.\mvnw.cmd test`: `BUILD SUCCESS`; all 13 reactor projects succeeded and
  12 application-context tests passed.
- `.\mvnw.cmd package -DskipTests`: `BUILD SUCCESS`; all 12 applications were
  repackaged as executable Spring Boot JARs.
- Startup smoke checks: all 12 packaged applications reached their Spring
  Boot `Started` state and all temporary test ports were released.
- IntelliJ now imports the root `pom.xml` instead of the removed nested Auth
  POM and targets Java language level 21.
- Fourteen valid shared run configuration files exist: 12 individual
  applications and two compound configurations.
- PostgreSQL `18.1` is running locally on port `5432`.
- Nine service-owned databases and nine restricted login owners were created
  for Auth, Organisation, Patient, Scheduling, Clinical, Communication,
  Notification, File, and Audit.
- All nine roles connected successfully to their own databases; all nine
  cross-service connection checks were denied.
- All service roles are non-superusers without database, role, or replication
  creation privileges, and public database access is revoked.
- Generated local database credentials are stored only in the gitignored
  `.env.database.local`; the PostgreSQL administrator credential is not stored
  in the repository.
- Auth Service uses environment-backed local/test datasource configuration,
  Flyway migrations, `ddl-auto=validate`, UTC JDBC timestamps, and disabled
  Open EntityManager in View.
- `sahha_auth_test` and its restricted login are isolated from
  `sahha_auth`; its test suite refuses to clean any other database.
- Auth Flyway migrations `V1__create_user_accounts.sql`,
  `V2__create_platform_roles.sql`, and
  `V3__create_user_sessions_and_refresh_tokens.sql`, and
  `V4__create_verification_tokens.sql`, and
  `V5__create_security_events_and_auth_outbox.sql`, and
  `V6__index_session_retention.sql`, and
  `V7__add_active_organisation_context.sql` applied successfully; the test
  schema reports version `7` and development advances on the next Auth start.
- Auth now contains `UserAccount`, `AccountStatus`,
  `UserAccountRepository`, and `EmailNormalizer`, with UUID identity,
  normalized-email uniqueness, state/lock/credential fields, UTC timestamps,
  database checks, indexes, and optimistic locking.
- Auth also contains `PlatformRole`, `UserPlatformRole`, and their
  repositories. Flyway seeds only `PLATFORM_ADMIN`; assignment uniqueness,
  lifecycle consistency, optional assigner attribution, and optimistic locking
  are enforced without storing organisation roles in Auth.
- Auth now contains `UserSession`, `SessionStatus`, `RefreshToken`, and their
  repositories. Session IDs are token-family IDs; raw tokens are absent;
  same-user/same-family lineage, unique hashes, one active token per family,
  expiration/revocation consistency, and optimistic/pessimistic concurrency
  foundations are enforced.
- Auth now contains `VerificationToken`, purpose-scoped issuance/consumption,
  secure token generation and hash-only persistence, configurable BCrypt and
  password policy, registration/verification/reset services, account-state
  enforcement, failed-login counting, and timed locking.
- Auth now applies Redis-backed, SHA-256-address-keyed throttling to sensitive
  public authentication flows. A bounded local fallback protects a single
  instance during Redis outages while account lock state remains authoritative
  in PostgreSQL.
- Authenticated accounts can list safe active-session metadata, revoke one
  owned session, change their password after proving the current password, and
  revoke every device session through that change.
- Persisted `PLATFORM_ADMIN` authority protects suspension, reactivation, and
  disablement hooks. The service rechecks the database role, denies
  self-targeting, advances credential state, and immediately revokes target
  sessions for suspension or disablement.
- Authentication activity is stored in append-only `security_event` rows with
  one same-transaction `auth_outbox_event`. The conditional Kafka publisher
  marks rows only after broker acknowledgement and retains failed rows with
  bounded retry metadata; event/outbox payloads exclude passwords and raw
  tokens.
- Auth account, verification-token, and email services are grouped under
  `useraccountservice`, `verificationtokenservice`, and `emailservice`.
- Public `/api/v1/auth` endpoints now cover registration, email confirmation
  and resend, password-reset request and confirmation, validated DTOs, safe
  Problem Details, request IDs, generic accepted responses, and two-minute
  request cooldowns.
- Spring Mail provides a provider-independent asynchronous adapter configured
  for Brevo SMTP with plain-text/HTML authentication templates. The ignored
  local configuration now contains the supplied SMTP settings, enabled
  configuration fails fast when either credential is absent, and one live
  registration verification email was confirmed in the user's inbox.
- A controlled local-account reset proved that dependent verification/session
  data can be removed without changing the seeded `PLATFORM_ADMIN` definition,
  schema, Flyway history, or application code.
- Auth-focused verification: 115 tests passed with no failures, errors, or
  skips.
- Full `.\mvnw.cmd test`: all 13 reactor projects succeeded; 138 tests passed
  with no failures, errors, or skips.
- Gateway-focused verification: 19 tests cover cookie-only token resolution,
  JWT/JWKS validation, global-role conversion, discovery-aware routing,
  request-context sanitisation, CORS, safe errors, response cookies, and
  downstream cookie isolation.
- A real three-process smoke test routed Auth and its public JWKS through
  Eureka and Gateway, preserved exactly one canonical request ID, kept two
  independent browser cookie jars isolated, and rejected an unauthenticated
  protected request at the edge.
- Local Auth smoke verification returned `UP`, published one RS256 public JWK
  with no private key component, issued the `XSRF-TOKEN` cookie, and returned a
  CSRF response over HTTP `200`.
- A real local-profile request to
  `POST /api/v1/auth/password-resets/request` returned generic `202 Accepted`,
  preserved `X-Request-ID`, and left the development database unchanged.
- Auth started successfully with the real `local` profile after migrating its
  owned development database.
- 55 source-controlled package placeholders created across Gateway, Discovery,
  Auth, and Patient, with responsibilities documented in
  `docs/BACKEND_PACKAGE_STRUCTURE.md`.
- The empty misspelled Auth `sevice` directory was replaced by the tracked
  `service` package.
- 49 approved frontend files matched the original source by SHA-256 after
  migration; excluded dependency, build, log, generated, and repository files
  were absent.
- `npm ci`: dependencies installed from the lockfile.
- `npm run typecheck`: passed after the real Auth integration.
- `npm test`: 4 test files and 16 tests passed, including 11 focused real-Auth
  service/page tests.
- `npm run build`: passed; production assets emitted to ignored `frontend/dist`.
- `npm run validate:ui`: passed 11 prepared role/viewport checks, including
  mobile patient registration, with no
  document-level horizontal overflow and with keyboard/drawer checks.

Historical foundation limitations (superseded by the current review):

The bullets below record the early foundation state, not the current app.
Current open items are native provisioning/seed/reset, central Audit Phase 7 work,
remaining service conventions and deployment verification. See
`docs/APP_REVIEW_2026-09-11.md`; implemented domain routes, JWT verification,
Sahha branding and Patient persistence are no longer missing.

- Patient still uses a temporary database-free local/test profile until its
  vertical slice begins.
- Native Memurai is the selected local Redis-compatible server so Docker
  Desktop and WSL do not consume development RAM. Redis tests use this server
  and clean only the Sahha Auth key prefix; PostgreSQL tests use the separately
  credentialed `sahha_auth_test` database. Container-backed CI remains a later
  portability gate.
- Gateway now routes Auth and its public JWKS through Eureka, validates RS256
  access cookies, forwards browser cookies without retaining shared client
  state, strips untrusted identity/forwarding headers, and applies safe CORS,
  request-ID, trusted client-IP, error, and security-header policies. Auth
  endpoint throttling is complete; general edge throttling, remaining domain
  routes, and each domain service's own resource-server checks are pending.
- The new domain-service modules are executable foundations only. Persistence,
  security, Kafka, OpenAPI, and their business APIs are added in their owning
  vertical slices.
- Other stateful service databases are provisioned but are not connected until
  their owning vertical slices begin.
- The migrated frontend intentionally remains Aegis-branded until the next
  isolated task.
- Frontend Auth is real while unfinished domain data remains mocked. Until
  Organisation Service supplies scoped memberships and profiles, a signed
  `PLATFORM_ADMIN` claim maps to the platform workspace and every other
  verified Auth account maps to the patient workspace. Display name/email
  metadata is a non-authoritative UI convenience; backend permissions never
  depend on it.
- The latest stable React Router is retained. The remaining npm audit advisory
  applies to React Server Components action handling, which this Vite
  `BrowserRouter` SPA does not use; PostCSS is overridden to its patched
  release.

## 5. Phase 2 — Identity, organisations, and authorisation

Status: `COMPLETE` for the agreed V1 scope (2026-09-15); public applicant
registration and regulatory verification remain explicitly deferred.

Goal: authenticate users and enforce role/membership rules in an active
organisation.

Tasks:

- [x] Define the Auth Service ownership boundary, persistence model,
      `UserSession` token-family design, Redis cache contract, security
      workflows, implementation milestones, and test gates in
      `docs/AUTH_IMPLEMENTATION_PLAN.md`.
- [x] Define canonical roles: `PLATFORM_ADMIN`, `ORGANIZATION_ADMIN`, `DOCTOR`,
      `RECEPTIONIST`, and `PATIENT`.
- [x] Define service-owned backend operation permissions separately from roles
      and enforce explicit role bundles at HTTP/WebSocket entry points. Verified
      scoped conversion, multi-role unions, forged-claim/administrative denials,
      and the full native backend suite on 2026-09-12. Resource-level checks remain
      mandatory; see `docs/BACKEND_PERMISSIONS.md`.
- [x] Support genuinely assigned multi-role memberships in frontend workspace/
      permission mapping. The default landing role no longer blocks other assigned
      workspaces; admin-only membership remains non-clinical. Verified REST/route/
      context-isolation tests and desktop/mobile contract checks on 2026-09-12.
- [x] Enforce authoritative session/account invalidation after local JWT checks
      at Gateway and every implemented resource service. Verified captured-token
      denials, stale Redis projections, direct-service requests and already-open
      WebSocket delivery. See `docs/SESSION_SECURITY.md` and the 2026-09-11 log;
      load testing and full live Phase 6 acceptance remain separate gates.
- [x] Model global users, account status, credentials, and verified contact
      fields in Auth Service.
- [x] Persist the global `PLATFORM_ADMIN` role and user-platform-role
      assignments in Auth without introducing organisation-scoped roles.
- [x] Establish PostgreSQL persistence for per-device `UserSession`
      token-family aggregates and same-family hashed refresh-token lineage.
- [x] Establish BCrypt credentials, purpose-scoped single-use verification and
      reset tokens, account-state checks, failed-login counting, and timed
      account locking.
- [x] Add validated registration, email-verification/resend, and
      password-reset request/confirm HTTP contracts.
- [x] Add safe Problem Details, request IDs, secret-free responses, generic
      enumeration-safe acceptance, and per-account request cooldowns.
- [x] Add provider-independent Spring Mail delivery configured for Brevo SMTP
      with asynchronous plain-text/HTML authentication emails.
- [x] Model the core organisation profile, type, active/suspended status,
      contact/address metadata, audit metadata, and optimistic locking in
      Organisation Service.
- [x] Allow only a global `PLATFORM_ADMIN` to create an immediately active
      organisation and to list or read organisations.
- [x] Model organisation memberships, membership status, independently
      assignable organisation roles, identity snapshots, and uniqueness rules.
- [x] Model departments with organisation-scoped identity, status, audit
      metadata, uniqueness, and optimistic locking.
- [x] Model invitations and doctor/receptionist affiliation.
- [x] Model authoritative active-organisation selection and scoped role
      snapshots without copying organisation membership ownership into Auth.
- [x] Allow only a global `PLATFORM_ADMIN` to resolve an exact Auth identity
      and assign an active verified user as `ORGANIZATION_ADMIN` for one
      organisation.
- [ ] Implement applicant registration, documentary verification, and
      approve/reject processing after the internship's direct platform-create
      workflow is complete; this is currently deferred.
- [x] Allow an organisation administrator to invite, assign, suspend, or
      remove doctors and receptionists only inside an organisation where that
      administrator has an active admin membership.
- [x] Complete IP-aware authentication throttling and
      account-administration workflows.
- [x] Add owned-session listing/revocation and authenticated password change.
- [x] Add non-rotating current-session restoration and refresh only after
      access rejection or near access-token expiry.
- [x] Coordinate refresh across browser tabs with an exclusive Web Lock and
      an after-lock current-session recheck.
- [x] Purge expired refresh-token lineage in bounded batches after absolute
      session expiry plus retention while preserving audit-linked sessions.
- [x] Implement short-lived RS256 JWT access tokens and rotating refresh-token
      families in scoped HttpOnly cookies, with Redis/PostgreSQL-bound access
      validation and a public-only JWKS document.
- [x] Persist one `UserSession` per login/device and use its ID as the
      refresh-token family identifier.
- [x] Implement PostgreSQL-authoritative initial refresh-token issuance,
      atomic rotation, reuse compromise, current/global logout, device
      isolation, expiration, and password-reset session revocation.
- [x] Cache only a minimal, versioned session projection in Redis with bounded
      TTL, revocation tombstones, and PostgreSQL fallback.
- [x] Add SPA CSRF cookie/header protection and rotate the CSRF token after
      login, refresh, and logout.
- [x] Route Auth and its public JWKS through Eureka-aware API Gateway routing;
      validate RS256 access cookies at the edge with issuer, audience,
      token-type, session-ID, credential-version, and global-role checks.
- [x] Route Platform Administrator organisation APIs through Gateway and
      enforce `PLATFORM_ADMIN` at both Gateway and Organisation Service.
- [x] Validate Auth JWT issuer, audience, access-token claims, and global role
      again inside Organisation Service, with explicit CSRF enforcement for
      unsafe cookie-authenticated requests.
- [x] Implement active-organisation selection and renew the authenticated
      token/session context after a selection change.
- [x] Validate tokens again in every implemented domain API before resource-level
      authorisation. Audit denies all business HTTP; add its resource-server,
      permission and resource-level policy before Phase 7 exposure.
- [x] Prevent arbitrary organisation IDs from overriding the authenticated
      token/session context; Organisation Service resolves membership from the
      authenticated subject before Auth can persist or sign the selection.
- [x] Implement platform-controlled Organisation Administrator assignment and
      membership list/read APIs.
- [x] Implement organisation-scoped department create, list, read, update,
      activate, and deactivate APIs for an active `ORGANIZATION_ADMIN`.
- [x] Complete and verify invitation-driven doctor/receptionist membership
      onboarding APIs.
- [x] Implement doctor professional profiles and doctor/receptionist
      membership suspension/removal management APIs.
- [x] Map the implemented frontend organisation roles/routes to canonical V1
      `ORGANIZATION_ADMIN`, `DOCTOR`, and `RECEPTIONIST` roles.
- [x] Integrate patient registration, email verification, login, session-first
      startup restoration, cross-tab renewal, logout, safe errors, and
      cookie/CSRF handling through Gateway in the React application.
- [x] Integrate the Platform Administrator organisation directory, details,
      and creation screen with the real Organisation Service contracts through
      Gateway.
- [x] Integrate Organisation Administrator assignment/list/read into the
      Platform Administrator organisation screen.
- [x] Integrate active-organisation discovery and selection into the React
      login/session flow, with cross-tab context restoration.
- [x] Integrate the Organisation Administrator department screen with the real
      Organisation Service through Gateway and organisation-keyed TanStack
      Query caching.
- [x] Integrate organisation-admin invitation management and invited-user
      accept/reject onboarding with the real Gateway contracts.
- [x] Integrate the Organisation Administrator staff/clinician directory,
      department placement, suspension/reactivation/removal controls, and the
      doctor-owned professional-profile form with the real Gateway contracts.
- [x] Seed synthetic platform admin, organisation admins, doctors, receptionists
      and a patient Auth identity. Verified 2026-09-15 by the real Gateway seed,
      repeat-preservation/refusal gate; no clinical records or patient registration
      are implied. See `docs/SYNTHETIC_BOOTSTRAP.md`.
- [x] Emit and record Auth security events through an append-only local record
      and transactional Kafka outbox.
- [x] Persist organisation creation, its append-only audit record, and a
      minimal secret-free Kafka outbox intent in one transaction.
- [x] Document the Organisation Service organisation, administrator
      membership, and department contracts with OpenAPI/Swagger and validate
      them with database, HTTP, security, client, Gateway, and frontend tests.
- [x] Document the staff lifecycle and doctor-profile contracts in
      OpenAPI/Swagger and cover them with database, HTTP, security, Gateway,
      and frontend tests.

Security tests:

- [x] A non-platform user cannot create, list, or read platform-managed
      organisations.
- [x] A non-platform user cannot assign an Organisation Administrator, and an
      inactive or unverified account is rejected before persistence.
- [x] A Platform Administrator does not receive organisation staff-management
      or clinical access merely from the global platform role.
- [x] An Organisation Administrator cannot add or modify staff in another
      organisation.
- [x] Cross-organisation department access is hidden and denied.
- [x] Suspended memberships are denied even when an older access token still
      carries the organisation-administrator role.
- [x] An organisation administrator cannot read clinical records by role alone.
      Existing author/shared Clinical HTTP tests cover administrative roles and
      forged clinical permission claims; full regression passes 2026-09-14.
- [x] A user with multiple memberships receives the permissions of only the
      active context. New Auth browser-session HTTP regression switches between
      Doctor and Receptionist memberships in two organisations, checks exact
      session/JWT roles and scope, and rejects all pre-switch access tokens.
      Auth uses its isolated database; the authoritative Organisation directory
      boundary is mocked here. The additional 2026-09-15 native Gateway seed
      verifies real two-organisation role switching and stale-session rejection.
- [x] Refresh-token reuse revokes the affected token family.
- [x] Clearing or disabling Redis does not lose authoritative session or
      revocation state.
- [x] A token issued before an active-organisation change is rejected after
      the session context changes, and selection does not rotate the refresh
      token family.
- [x] Revoking one device session does not revoke an unrelated device session.

Current milestone validation state:

- The fresh 2026-08-05 unrestricted Maven run passed all 22 Gateway tests and
  all 36 Organisation tests with zero failures, errors, or skips.
- The passing Organisation suite covers Flyway version 6 and all seven
  migration resources, OpenAPI, staff invitations, doctor/receptionist
  affiliation, tenant hiding, department placement, membership lifecycle,
  doctor-profile ownership, CSRF, optimistic versions, audit, and outbox data
  minimisation.
- Frontend typecheck, all 45 Vitest tests, and the Vite production build pass.
- All 119 Organisation production sources compile successfully.

Exit criteria:

- [x] Only a Platform Administrator can directly create an active
      organisation, and the creation is audited without exposing contact data
      in the outbox event.
- [x] Only a Platform Administrator can assign an eligible existing user as
      that organisation's administrator, and the target-aware audit/outbox
      records exclude identity display data.
- [x] The designated Organisation Administrator can configure that
      organisation and its departments and add a doctor and receptionist.
- [x] The doctor and receptionist authenticate in the correct organisation.
      Native Gateway/Auth/Organisation verification passes with separate role
      contexts, no role union, denied administrative/tenant access and stale-token
      rejection. Temporary apps stop and all demo login sessions are logged out.
- [x] Role and tenant denial tests pass at controller, service, and integration
      levels.

## 6. Phase 3 — Administrative patient registry

Status: `COMPLETE`

Goal: allow authorised administrative registration and search without exposing
clinical data.

Tasks:

- [x] Model the global patient identity and organisation-specific registration
      or medical-record number.
- [x] Define administrative patient create, update, list, detail, and search
      DTOs.
- [x] Store national identifier/passport safely and define masking rules.
- [x] Implement exact duplicate checks for strong identifiers.
- [x] Implement candidate duplicate scoring for phone, email, and
      name/date-of-birth combinations.
- [x] Require an authorised decision when a possible duplicate is found.
- [x] Add optimistic locking and audit history for administrative edits.
- [x] Ensure receptionist responses contain no diagnoses, notes, allergies,
      prescriptions, or other clinical fields.
- [x] Split the frontend's current combined `Patient` model into role-safe
      administrative and clinical projections.
- [x] Integrate receptionist patient registration, directory, search, and
      administrative profile screens.
- [x] Add synthetic patient fixtures only.

Verified implementation:

- Patient Service Flyway version 1 defines global stable identity,
  organisation-specific administrative registration/contact data,
  organisation-local medical-record numbers, append-only audit, and outbox
  tables in the service-owned database.
- Cookie JWT validation, CSRF, role checks, active organisation extraction, and
  live Organisation Service context revalidation protect every Patient API.
- Create, duplicate-check, list/search, detail, update, and administrative
  history contracts are implemented under `/api/v1/patients` and documented by
  Springdoc.
- Strong identifiers use deterministic HMAC-SHA-256 fingerprints scoped by
  identifier type and issuing country; only the last four characters are
  retained for masking. Phone, email, and name/date-of-birth matches receive
  deterministic weighted reasons.
- Possible duplicates return masked candidates and require `LINK_EXISTING` or
  an audited `CREATE_NEW` reason. Exact strong-identifier matches cannot be
  overridden into a new identity.
- Gateway routing and negative tenant/role/CSRF/clinical-field tests pass. The
  fresh local Maven run verified 10 Patient Service tests and 23 Gateway tests
  with zero failures, errors, or skips.

Verified frontend evidence:

- Added a separate administrative patient contract and real Gateway REST
  adapter; the legacy clinical/mock presentation type is not used by the
  receptionist screens.
- Replaced the receptionist directory and registration routes with TanStack
  Query, React Hook Form, and Zod screens covering search, detail, masked
  duplicate review, explicit linking, and reviewed distinct-patient creation.
- `npm.cmd run typecheck`, the full 50-test Vitest suite, and the Vite production
  build pass. The five new patient REST/component tests are included in those
  totals.

Exit criteria:

- [x] A receptionist can register and find a patient.
- [x] Duplicate candidates are presented safely and do not create silent
      duplicates.
- [x] Receptionist clinical-data denial and response-serialization tests pass.
- [x] A different organisation cannot browse the patient registration.

## 7. Phase 4 — Scheduling and appointment notifications

Status: `COMPLETE` (acceptance recorded 2026-08-24; heading reconciled 2026-09-10).

Goal: complete availability, appointment, confirmation, and check-in across
administrator/receptionist, doctor, and patient-facing projections.

Tasks:

- [x] Model organisation-specific doctor availability, breaks, locations,
      absences, holidays, slot duration, and timezone.
- [x] Implement deterministic slot calculation.
- [x] Model appointment status and an explicit transition matrix.
- [x] Enforce actor-specific transition permissions.
- [x] Prevent overlaps with database constraints, transactions, and optimistic
      locking.
- [x] Implement create, confirm, reject, reschedule, and cancel commands.
- [x] Implement check-in, start, complete, and no-show commands.
- [x] Require rejection, cancellation, and reschedule reasons.
- [x] Publish minimal appointment domain events through the outbox.
- [x] Consume appointment events in Notification Service.
- [x] Expose authenticated, active-organisation-scoped REST inbox recovery and
      read-state commands through Gateway.
- [x] Deliver authenticated in-app WebSocket notifications.
- [x] Integrate doctor availability and receptionist scheduling UI.
- [x] Integrate receptionist check-in UI.
- [x] Integrate the doctor appointment board.
- [x] Integrate doctor notifications.
- [x] Integrate the limited patient appointment request/status view.
- [x] Add concurrency tests for two users attempting the same slot.

Current Phase 4A implementation state:

- Scheduling Service now owns the doctor availability aggregate, weekly
  windows, breaks, dated time off, location, timezone, appointment duration,
  minimum lead time, booking horizon, audit metadata, and optimistic version.
- Flyway version 1 creates only Scheduling-owned tables and constraints;
  external organisation, membership, and user identifiers remain references,
  not cross-service foreign keys.
- Authenticated doctors can read and replace only their own schedule. Doctors,
  receptionists, and Organisation Administrators can read slots according to
  their live active Organisation membership; a doctor cannot browse another
  doctor's slots.
- Slots are calculated deterministically from weekly rules and subtract
  breaks and time off while enforcing lead time, timezone, booking horizon,
  and a bounded query range. Empty slots are not persisted.
- Gateway routing and OpenAPI descriptions expose the availability contracts
  through the browser entry point.
- [x] The approved React frontend uses the real Gateway API for the doctor
  availability editor and a read-only receptionist slot browser. The focused
  service/page tests, all 56 frontend tests, TypeScript check, and production
  build pass.
- [x] The fresh unrestricted Maven reactor run passed all 7 Scheduling tests
  and all 24 Gateway tests with no failures, errors, or skips. This verifies
  Flyway and Hibernate schema validation, persistence, application startup,
  slot rules, doctor/receptionist role boundaries, CSRF, stale-version
  conflicts, Organisation-context checks, and Gateway forwarding.

Current Phase 4B implementation state:

- Flyway version 2 adds the Scheduling-owned appointment aggregate, immutable
  booking request identifier, appointment status, doctor/patient references,
  availability/location/timezone snapshots, audit attribution, optimistic
  version, and append-only local booking audit event.
- PostgreSQL is the final double-booking authority through a GiST exclusion
  constraint over organisation, doctor, and the half-open appointment time
  range. A pre-check provides a friendly conflict, while the constraint still
  resolves simultaneous transactions safely.
- `POST /api/v1/appointments` derives the appointment end, timezone, and
  location from an exact currently-calculated slot. A repeated identical
  booking request is idempotent; reuse for different details is rejected.
- Receptionists and Organisation Administrators are the only initial booking
  actors. Scheduling revalidates their live context, resolves a minimal active
  doctor through Organisation Service, and resolves an active tenant patient
  registration through Patient Service before persistence. Doctor and patient
  booking remain deferred until their own minimum-necessary patient reference
  contracts exist.
- Booked intervals are subtracted from later available-slot responses. No
  Kafka event is emitted yet; the transactional outbox follows only after the
  booking command passes its backend gate.
- [x] The receptionist slot browser now selects an active patient and submits
  the real booking command through Gateway. All 21 frontend test files and 58
  tests, TypeScript checking, and the production build pass.
- [x] The fresh unrestricted Maven run passed all 38 Organisation, 10
  Scheduling, and 25 Gateway tests with no failures, errors, or skips. This
  verifies Flyway version 2 and Hibernate validation, the minimum doctor
  directory, role/CSRF boundaries, idempotent booking, local audit, occupied
  slot subtraction, and the real two-transaction exclusion-constraint race.

Current Phase 4C implementation state:

- Flyway version 3 adds the current transition reason plus append-only command
  identifiers, prior/new appointment times, transition reasons, and event
  types for confirmation, rejection, rescheduling, and cancellation. The
  organisation-scoped command identifier is unique and existing booking audit
  rows are backfilled from their booking request identifiers.
- The explicit matrix permits requested/rescheduled appointments to be
  confirmed, rejected, rescheduled, or cancelled and confirmed appointments
  to be rescheduled or cancelled. Rejected and cancelled states are terminal
  in this slice; check-in and consultation states remain the next lifecycle
  extension.
- Only the appointment's active doctor can confirm or reject it. The owning
  doctor, receptionist, or Organisation Administrator may reschedule or
  cancel. Organisation Service permits a doctor to resolve only their own
  active scheduling directory record while operational roles retain their
  bounded directory access.
- `GET /api/v1/appointments` accepts a positive range of at most 31 days.
  Operational roles receive the tenant schedule; doctors receive only their
  own appointments. The resource query and every command remain scoped by the
  active organisation.
- Confirm, reject, reschedule, and cancel use an explicit optimistic version
  and idempotent command UUID. Reject, reschedule, and cancel require a bounded
  reason. Rescheduling accepts only an exact currently published slot,
  excludes the current appointment from its own overlap check, and still
  relies on PostgreSQL's exclusion constraint as the final race authority.
- The approved doctor and receptionist appointment routes now use the real
  Gateway contracts. Reception can book, reschedule, or cancel but cannot see
  confirm/reject controls; doctors receive only the actions allowed by their
  current appointment state. Reschedule choices come from live published
  availability rather than an arbitrary timestamp input.
- [x] Frontend TypeScript checking, all 61 tests in 22 files, and the Vite
  production build pass. `git diff --check` also passes.
- [x] The fresh unrestricted Maven run produced 38 passing Organisation tests,
  15 passing Scheduling tests, and 25 passing Gateway tests with zero failures,
  errors, or skips. Flyway version 3, Hibernate schema validation, lifecycle
  policy/security, scoped reads, command idempotency, optimistic versions,
  mandatory reasons, exact-slot rescheduling, audit history, and routing are
  covered.

Current Phase 4D implementation state:

- Flyway version 4 adds a Scheduling-owned appointment outbox linked one-to-one
  with each append-only appointment audit event. It tracks stable event IDs,
  aggregate versions, publication attempts, bounded retry state, and expiring
  publisher claims. Historical audit rows are deliberately not backfilled;
  events are produced for commands committed after this migration.
- Booking and confirm/reject/reschedule/cancel persistence now create their
  audit row and outbox row in the same database transaction. Idempotent command
  replay returns the existing result without creating a duplicate audit or
  event; rolled-back commands cannot leave a publishable event behind.
- Schema-version-1 payloads contain only the identifiers and operational
  appointment snapshot required by Notification Service. Registration and
  membership identifiers, reasons, patient contact details, and clinical data
  are excluded.
- The publisher sends to `sahha.scheduling.appointments.v1`, keyed by
  appointment ID to preserve per-appointment partition ordering. Kafka producer
  acknowledgements and idempotence are enabled.
- Ready rows are claimed in short PostgreSQL transactions with
  `FOR UPDATE SKIP LOCKED`; Kafka I/O occurs after the claim transaction closes.
  Claims expire for crash recovery, retry delay is exponentially bounded, and
  publication acknowledgement requires the current claim token.
- Delivery is intentionally at least once. A failure between Kafka acknowledgement
  and the database publication update can resend the same stable event ID, so
  the future Notification consumer must persistently deduplicate by event ID.
- The publisher remains disabled by default until Kafka and the Notification
  consumer are started deliberately. No Notification Service consumer or
  WebSocket behavior is claimed in this slice.
- Added mapper minimisation, outbox lifecycle/configuration, publisher success
  and failure, transactional HTTP persistence, idempotency, and real
  PostgreSQL lease-expiry recovery coverage. The Scheduling source now contains
  22 test methods across 12 test classes.
- [x] The fresh unrestricted 2026-08-10 run passed all 22 Scheduling tests with
  zero failures, errors, or skips. It verifies Flyway version 4, Hibernate
  validation, same-transaction event persistence, minimized payloads, command
  idempotency, leased claim recovery, and publisher success/retry behavior.

Current Phase 4E implementation state:

- Notification Service now has its first owned PostgreSQL/Flyway model:
  consumed appointment-event receipts, rejected-message receipts, a
  per-appointment resource-version cursor, and doctor in-app notifications.
  No service reads or writes the Scheduling database.
- A conditional Kafka consumer reads
  `sahha.scheduling.appointments.v1` with a stable consumer group, record-level
  acknowledgement, disabled auto-commit, and `read_committed` isolation. It is
  disabled by default until local Kafka is deliberately enabled.
- The schema-version-1 decoder validates every required identifier, event/status
  pairing, appointment period, timezone, resource version, transition snapshot,
  and the Kafka appointment key before persistence.
- Event IDs are durably unique. Duplicate delivery returns without creating a
  second inbox row, while the per-appointment cursor records the highest
  resource version and safely consumes older events as stale.
- Invalid records do not block their Kafka partition or enter application logs
  with their payload. Notification stores only topic/partition/offset, a safe
  reason code, and a lowercase SHA-256 payload fingerprint. The exact Kafka
  coordinate remains available for the later replay procedure.
- The doctor receives an inbox projection for externally authored requested,
  rescheduled, and cancelled appointments. The projection contains the doctor,
  organisation, appointment, status, schedule/location, event, and version
  identifiers required for navigation, but no patient ID, actor ID, request ID,
  reason, contact information, or clinical content.
- Doctor-authored decisions are consumed without notifying the same doctor.
  Confirm/reject currently have no eligible patient-account recipient because
  the Scheduling `patientId` is not an Auth user ID; no unsafe identity linkage
  is inferred.
- REST inbox recovery, read/unread commands, authenticated WebSocket delivery,
  frontend notification integration, and patient-account notification routing
  remain explicitly outside this slice.
- Added 11 Notification test methods covering application startup, Flyway
  version 1, event decoding/rejection, Kafka key/source forwarding, persistent
  event-ID deduplication, stale-version suppression, minimum projection data,
  no invented recipient, and fingerprint-only rejection receipts.
- Static checks pass: the POM is valid XML, Scheduling/Notification source has
  no trailing whitespace, and the inbox entity has no prohibited patient,
  actor, request, reason, contact, or clinical field.
- The first unrestricted Notification run reached all 11 tests: ten passed and
  the stale-version test exposed a fixture error, not a production error. Its
  two events accidentally used different random organisation IDs, correctly
  triggering the tenant immutability guard. All event helper calls now pass an
  explicit organisation ID in the correct position.
- [x] The fresh unrestricted `clean verify` run on 2026-08-11 passed all 22
  Scheduling and 11 Notification tests with zero failures, errors, or skips.
  Both executable JARs were packaged, Flyway versions 4 and 1 were present in
  their compiled resources, and the appointment consumer milestone is now
  verified.

Current Phase 4F implementation state:

- Notification Service now validates the signed access cookie independently,
  requires a paired active-organisation context and organisation role, applies
  cookie/header CSRF protection to read-state commands, and revalidates the
  live membership through Organisation Service before every inbox operation.
- `GET /api/v1/notifications` exposes newest-first bounded pagination and
  `GET /api/v1/notifications/unread-count` exposes the current user's unread
  total. Neither request accepts a browser-supplied user or organisation ID.
- `POST /api/v1/notifications/{notificationId}/read` is owner/tenant scoped,
  hidden as `404` outside that scope, row-locked, and idempotent.
  `POST /api/v1/notifications/read-all` performs one scoped monotonic update
  and increments optimistic versions only for previously unread rows.
- REST DTOs omit source event, organisation, and recipient identifiers as well
  as all patient, actor, request, reason, contact, and clinical fields. Every
  response is non-cacheable and failures use request-correlated safe Problem
  Details.
- Springdoc documents cookie and CSRF security. Gateway now has an
  authenticated load-balanced Notification route; the browser still never
  calls the internal service or Kafka directly.
- Added seven focused Notification test methods and one Gateway routing test,
  bringing the source totals to 18 Notification and 26 Gateway test methods.
  Coverage includes authentication, live membership failure, pagination,
  recipient/tenant hiding, response minimisation, CSRF, idempotent mark-one,
  scoped mark-all, access-token claim validation, OpenAPI, and forwarding.
- Static validation passes: `git diff --check`, Notification POM XML parsing,
  route discovery, and source test discovery. The managed Maven run still
  cannot access the external Maven cache, so unrestricted result inspection is
  used for the backend gate.
- The first unrestricted gate compiled both modules and passed all 26 Gateway
  tests. Its one Notification test-only Mockito restubbing error was corrected
  with non-invoking `doThrow(...).when(...)` exception stubs.
- [x] The fresh unrestricted Notification `clean verify` run on 2026-08-11 at
  19:56 passed all 18 tests with zero failures, errors, or skips. The packaged
  executable JAR contains the Notification controller, resource-server
  configuration, OpenAPI configuration, and inbox service, so Phase 4F is now
  verified.
- No WebSocket/STOMP endpoint, frontend notification adapter, patient-account
  routing, email/SMS delivery, or new Notification database migration was
  added in this slice.

Current Phase 4G implementation state (verified):

- Notification Service now exposes native STOMP at
  `/api/v1/notifications/ws`; clients may subscribe only to
  `/user/queue/notifications`. It does not expose SockJS or a client-send
  application destination.
- The HTTP WebSocket upgrade reuses the signed access cookie and revalidates
  active membership through Organisation Service. STOMP `CONNECT` also
  requires the cookie-bound `X-XSRF-TOKEN`, and exact frontend origins are
  configured rather than wildcard credentialed origins.
- A WebSocket principal combines the authenticated user ID and active
  organisation ID. Two tabs for the same user in different organisations are
  therefore separate realtime recipients rather than sharing a user-only
  queue.
- Notification creation raises an in-process event inside the Kafka-consumer
  database transaction. Delivery runs only after commit, reloads the row by
  notification, organisation, and recipient, and sends the same minimum REST
  DTO through the organisation-bound user destination.
- Realtime delivery is deliberately best effort: a WebSocket failure cannot
  roll back or retry already-committed Kafka processing. The authenticated
  REST inbox and unread-count endpoints remain the recovery source after
  reconnect.
- Gateway was migrated from Server MVC to Server WebFlux because the installed
  MVC Gateway runtime has no WebSocket proxy handler. Existing REST route,
  cookie authentication, platform-role, CORS, safe Problem Details, timeout,
  request-ID, and edge-header contracts were preserved, and an authenticated
  `lb:ws://notification-service` route was added before the Notification HTTP
  route.
- Existing Gateway tests were migrated from MockMvc to WebTestClient. New
  focused tests cover organisation-bound principals, active/inactive
  handshake membership, post-commit delivery targeting/failure isolation,
  required STOMP CSRF, same-user cross-organisation isolation, and an actual
  WebSocket upgrade through Gateway.
- Static `git diff --check` passes. The managed Maven environment cannot access
  the Spring Boot 4.1 parent POM or external Maven network, so backend evidence
  comes from the captured unrestricted clean verification gate.
- The first unrestricted gate stopped in Gateway production compilation
  because Spring 7 removed the `HttpHeaders.FORWARDED` Java constant. The
  sanitised standard header remains `Forwarded`; using that literal restored
  source compatibility without changing edge-header behavior.
- The next unrestricted gate compiled, packaged, and passed all 27 Gateway
  tests, then reached all 28 Notification tests with one active STOMP
  connection error. Spring Security 7.1 installed its XOR-masked messaging
  CSRF interceptor while Sahha deliberately exposes and echoes the raw
  cookie-backed token used by every REST client.
- Notification messaging security now supplies the plain constant-time CSRF
  channel interceptor under Spring Security's expected bean name. The
  duplicate manually registered handshake interceptor was removed because
  `@EnableWebSocketSecurity` already prepends the framework handshake bridge.
  The raw-token success path and missing-token rejection are covered by the
  passing real WebSocket integration tests.
- The following gate proved that raw-token STOMP `CONNECT` now succeeds. Its
  only failure moved to a five-second wait for a client-requested SUBSCRIBE
  receipt, which is not the delivery contract and was not returned by the
  in-memory simple broker. The integration test now waits on
  `SimpUserRegistry` until the exact organisation-bound principal and
  `/user/queue/notifications` subscription are registered, directly verifying
  the required server state without relying on optional receipt behavior.
- The fresh unrestricted clean gate completed successfully on 2026-08-12:
  all 27 Gateway tests and all 28 Notification tests passed with zero failures,
  errors, or skips, and both executable JARs were packaged. This verifies the
  real Gateway WebSocket upgrade, authenticated CONNECT, raw CSRF acceptance,
  missing-CSRF rejection, live membership checks, post-commit delivery,
  failure isolation, and same-user cross-organisation recipient isolation.

Current Phase 4H implementation state (verified frontend boundary):

- The approved doctor header now contains a real private notification inbox.
  Typed Gateway adapters cover newest-first recovery, unread count, mark-one
  read, and mark-all read; unsafe commands reuse the shared cookie-bound CSRF
  client and never accept a browser-supplied user or organisation ID.
- A focused native STOMP-over-WebSocket adapter connects only through
  `/api/v1/notifications/ws`, sends the shared `X-XSRF-TOKEN` on `CONNECT`,
  subscribes only to `/user/queue/notifications`, validates the minimum
  realtime envelope before exposing it to React, and does not add a new
  external frontend dependency.
- The realtime adapter implements negotiated heartbeats, exponential bounded
  reconnect, malformed-message isolation, and clean `DISCONNECT` teardown.
  Every successful initial connection or reconnect invalidates the REST inbox
  and unread-count queries, so persisted REST state remains authoritative over
  best-effort WebSocket delivery.
- The component lifecycle is keyed by authenticated user and active
  organisation. Switching organisation stops the old socket, uses separate
  TanStack Query keys, and opens a new connection only after the new session
  context is visible. The static role-preview mode performs no private REST or
  WebSocket calls.
- Valid realtime appointment messages are deduplicated in the inbox cache,
  update the unread badge, and invalidate only the active organisation's
  appointment query. Selecting one marks it read and navigates to the real
  doctor appointment board; mark-all-read updates the scoped cache
  monotonically.
- Added eight focused tests across the REST adapter, STOMP protocol client,
  and React component. They cover CSRF, private subscription, payload
  validation, reconnect, teardown, REST recovery, active-organisation change,
  unread merging, read-state mutation, and appointment navigation.
- Frontend validation passes: all 69 tests in 25 files, TypeScript and the Vite
  production build, `git diff --check`, and the complete responsive browser
  regression. The browser check now opens the notification panel at 375 px,
  verifies its bounds, and captures it without horizontal overflow.
- The full live-stack browser path remains an exit-level manual integration
  check: Gateway, Auth, Organisation, Scheduling, Notification, PostgreSQL,
  Kafka, and the real frontend must be running together before claiming that a
  human doctor received a newly booked appointment in real time.

Current Phase 4I implementation state (verified):

- Scheduling's explicit transition matrix now permits only
  `CONFIRMED -> CHECKED_IN -> IN_PROGRESS -> COMPLETED` and
  `CONFIRMED -> NO_SHOW`. Completed and no-show appointments are terminal;
  requested or merely rescheduled appointments must still be confirmed first.
- Receptionists and Organisation Administrators may check in a patient. Only
  the appointment's owning active doctor may start or complete it. The owning
  doctor, receptionist, or Organisation Administrator may record no-show, but
  never before the scheduled start instant. These checks occur after live
  active-organisation resolution and remain resource scoped.
- Four CSRF-protected Gateway-routed Scheduling commands are available:
  `POST /api/v1/appointments/{id}/check-in`, `/start`, `/complete`, and
  `/no-show`. Each command requires a UUID command identifier and the current
  optimistic version, returns safe `403`/`409` failures, and is documented by
  Springdoc through the controller contract.
- Every successful transition updates the aggregate and writes one append-only
  actor/membership/request-attributed audit event plus one minimized outbox
  event in the same transaction. Command replay creates no duplicate audit or
  outbox row; stale versions and command-ID reuse remain conflicts.
- Scheduling Flyway version 5 expands only owned audit/outbox event-type
  constraints. The existing appointment status and status-reason constraints
  already supported the four states, so no unrelated schema or cross-service
  ownership was introduced.
- Notification Service accepts the four new schema-version-1 events through
  Flyway version 2 and exact event/status validation. A receptionist-authored
  check-in creates one minimum `PATIENT_CHECKED_IN` doctor notification;
  doctor-authored start/complete events are consumed without self-notifying,
  and no patient recipient is inferred from the Scheduling patient ID.
- The doctor notification frontend contract now validates and renders the
  `PATIENT_CHECKED_IN` projection. No receptionist/doctor lifecycle controls
  were added to React in this backend slice.
- The first clean gate compiled successfully and applied Scheduling migration
  5, then exposed a test-fixture-only PostgreSQL precision problem: storing
  `LocalTime.MAX` rounded the synthetic window into equal start/end values.
  Restoring the established 09:00-11:00 fixture window corrected the test
  without changing production behavior.
- The fresh clean reactor verification passed all 27 Scheduling tests and all
  31 Notification tests with zero failures, errors, or skips. It validated
  both migrations against PostgreSQL, Hibernate schema validation, role and
  resource boundaries, the no-show time guard, idempotency, optimistic
  versions, audit/outbox atomicity, event decoding/projection, REST inbox,
  WebSocket delivery, security, and packaged both executable JARs.
- All 69 frontend tests in 25 files, TypeScript checking, the Vite production
  build, POM XML parsing, and whitespace validation pass.

Current Phase 4J implementation state (verified frontend boundary):

- The typed appointment Gateway adapter now exposes check-in, start, complete,
  and no-show commands. Every request uses the shared cookie/CSRF client and
  carries only a generated command UUID plus the appointment's current
  optimistic version.
- The real appointment board derives controls from both role scope and current
  state. Reception may check in a confirmed patient; the doctor may start a
  checked-in appointment and complete one in progress. Reception and doctor
  no-show controls are offered only after the scheduled start, while the
  backend remains the final clock and authorisation authority.
- Reception now has a non-clinical waiting projection containing only the
  organisation-scoped registration reference, owning doctor reference,
  location, and check-in update time. It does not resolve a patient clinical
  record or grant reception any clinical action.
- Successful commands replace only the matching versioned appointment in the
  active organisation's TanStack Query cache and invalidate relevant slot
  queries. Existing realtime check-in notification handling invalidates the
  same organisation-scoped appointment query for the doctor.
- Added three focused component tests and expanded the REST adapter test. They
  cover reception check-in/waiting, doctor start/complete, no-show temporal
  visibility, command paths, CSRF reuse, UUID commands, and optimistic
  versions.
- Added a reduced-motion-safe shared hover treatment to primary, secondary,
  icon, text, and back-button primitives. This supplies a visible interaction
  response to existing shared controls without replacing the approved visual
  language or changing disabled behavior.
- The complete frontend gate passes: all 72 tests in 25 files, TypeScript and
  the Vite production build, plus 11 phone/tablet/desktop browser captures
  with no document-level horizontal overflow. The browser gallery covers the
  established role surfaces; the real live lifecycle route still requires the
  full-stack Phase 4 acceptance run.
- The frontend consistency audit found three competing form systems: inline
  `order-composer` cards (including Add organization), right-side
  `management-form` drawers, and `workflow-form` drawers/settings forms. They
  differ in label/input sizing, spacing, footer placement, focus behavior, and
  whether opening the form shifts the page. It also found remaining Aegis
  branding, mixed organization/organisation terminology, very small 7-9 px
  support text in older surfaces, and domain-specific unclassed buttons that
  do not all have an explicit hover state. These require a focused shared-form
  and interaction consolidation, not a design regeneration.
- No backend, schema, Kafka, Redis, or database behavior changed in this
  frontend slice. Live role enforcement and event delivery remain covered by
  the previously verified backend tests until the complete stack is exercised.

Current Phase 4K implementation state (verified patient boundary):

- Patient Service Flyway version 3 adds a durable one-to-one account link for
  an Auth user and stable patient identity. Linking requires an authenticated
  unscoped account, authoritative active and email-verified Auth state, an
  active organisation registration, matching organisation/medical-record
  number/date of birth, and an exact match between the registration email and
  authoritative account email. An identical retry is idempotent; conflicting
  links are rejected.
- The account-link audit and outbox record is committed with the link and
  excludes email, date of birth, medical-record number, contact data, and
  clinical data. Patient self-service reads resolve registrations from the
  durable link on every request rather than accepting an arbitrary patient ID
  or inferring ownership from email alone.
- Patient and Scheduling token validators now accept only internally
  consistent identity modes: patient accounts may use a genuinely unscoped
  token with neither active organisation nor organisation roles, while staff
  requests retain paired organisation and role claims. Mixed or partial claim
  sets remain invalid.
- Organisation Service exposes a minimum authenticated patient scheduling
  doctor projection only for an active organisation and an active doctor
  membership. Its existing staff directory endpoint keeps the original live
  membership and tenant restrictions.
- Scheduling Flyway version 6 records whether a booking actor is `STAFF` or
  `PATIENT` and permits a null membership reference only for a patient actor.
  Patient-owned endpoints list real doctors and slots, create idempotent
  requests, and list status history after resolving the selected registration
  through Patient Service. The patient response excludes patient, membership,
  booking-request, actor, and audit identifiers.
- The approved patient visits route now uses these Gateway APIs. It provides a
  one-time verified record link, registration/doctor/date selectors, published
  slots, transactional appointment requests, and a 31-day status view. It
  does not invent a clinical reason field or expose the old mock booking
  drawer. Service outages are not presented as a request to relink an account.
- Added focused Patient account-link/negative-ownership/token tests,
  Organisation minimum-directory tests, Scheduling patient booking/query/token
  tests, frontend REST contract tests, and patient-page behavior/error tests.
  The full affected backend reactor passed 38 Organisation, 12 Patient, and 29
  Scheduling tests with zero failures, errors, or skips. The complete frontend
  suite passed all 77 tests in 26 files and the TypeScript/Vite production
  build succeeded. `git diff --check` passes.
- The production build reports a non-blocking existing optimisation signal:
  the main JavaScript chunk is approximately 504 kB after minification. Route
  code splitting must be measured in the pre-Phase-5 performance pass rather
  than changed speculatively.
- Live cross-service browser acceptance, patient-side realtime status delivery,
  operational measurements, and the consolidated test guide are not claimed
  by this automated slice. Patient status currently recovers through its real
  REST query/refresh path.

Current Phase 4L documentation state (verified guide, live evidence pending):

- Added `docs/PHASE_4_WORKFLOW_AND_OBSERVABILITY_GUIDE.md` as the consolidated
  Phase 4 learning and evidence guide. It maps the actual React-to-Gateway,
  service/database, outbox/Kafka, Notification/WebSocket, and REST-recovery
  workflow without treating Kafka as a browser-facing integration.
- Explained the measured Vite optimisation warning: the main application
  chunk is 503.73 kB minified and 120.18 kB gzip because `App.tsx` statically
  imports most role pages. The guide distinguishes transfer, parse/execution,
  cache, and unused-role-code costs and proposes measured route-level lazy
  loading instead of merely raising the warning limit.
- Defined provisional Sahha local percentile budgets separately from public
  browser responsiveness guidance. They are engineering investigation
  thresholds, not healthcare regulations, production SLAs, or claims about
  current Sahha performance.
- Documented the complete synthetic Phase 4 role workflow, expected state and
  denial checks, browser and PowerShell Gateway timing, Kafka topic and
  consumer-lag inspection, safe Memurai key/TTL/latency inspection,
  PostgreSQL `pg_stat_statements` and `EXPLAIN (ANALYZE, BUFFERS)` use, and a
  single correlation/evidence worksheet.
- The observed local baseline is recorded honestly: PostgreSQL 18.1 and
  Memurai respond locally, all Sahha application ports were stopped, Kafka is
  not installed/listening on port 9092, and `pg_stat_statements` is not yet
  installed in the inspected service databases. No live event or response
  percentile is therefore claimed.
- The subsequent native Windows setup is user-verified: Apache Kafka 4.3.1
  KRaft storage was formatted successfully and the broker is running on local
  port 9092. A short `SUBST` drive avoids the Windows batch classpath limit,
  explicit Log4j paths avoid malformed drive-letter URLs, and an explicit
  256-512 MiB development heap bypasses Kafka's obsolete `wmic` probe. Topic,
  producer/consumer, and end-to-end event evidence remain pending.
- Scheduling and Notification now use Spring Boot 4's
  `spring-boot-starter-kafka` rather than only the Spring Kafka library, so
  Boot creates the required `KafkaTemplate` and listener-container beans.
  Their local IntelliJ configurations explicitly enable the outbox publisher
  and appointment consumer against `localhost:9092`.
- Live verification confirms both `/actuator/health` endpoints are `UP`, topic
  `sahha.scheduling.appointments.v1` has one partition with broker 1 as leader
  and in-sync replica, and consumer group
  `sahha-notification-appointments-v1` is actively assigned. Its log end is
  zero, so no application event or offset has yet been claimed.
- The affected Maven reactor passes all 29 Scheduling tests and all 31
  Notification tests with zero failures, errors, or skips. The runtime topic
  and consumer evidence plus `git diff --check` also pass.
- A fresh 2026-08-16 preflight confirms PostgreSQL accepts connections,
  Memurai returns `PONG`, and the Kafka appointment topic still has broker 1 as
  its leader and in-sync replica. All required Sahha application ports,
  Eureka, and the frontend were stopped during the check, so readiness is not
  yet claimed. Kafka reports no durable Notification consumer group while the
  consumer is stopped and no offset has been committed; this is an expected
  empty-topic state, not evidence of a broker failure.
- The 2026-08-17 backend readiness rerun passes: Auth, Organisation, Patient,
  Scheduling, Notification, and Gateway report `UP`; Eureka reports all six as
  `UP`; and the Notification consumer is actively assigned to partition 0 of
  the appointment topic. Its current offset remains unset because the topic
  log end is zero. The React frontend is not listening on port 5173, so the
  complete readiness gate remains open and no appointment test data was
  created.
- The frontend subsequently passed with HTTP 200 at
  `http://localhost:5173`. Vite is bound to IPv6 loopback (`::1`) in this run,
  so `127.0.0.1:5173` is not an equivalent reachability check. The full Phase
  4 infrastructure/application readiness gate now passes.
- Read-only fixture inspection confirms five active, verified Auth accounts,
  one active synthetic clinic, active Organisation Administrator/doctor/
  receptionist memberships, two active departments, and a completed doctor
  profile. Scheduling contains no availability, appointment, or outbox rows,
  providing a clean baseline for the correlated event test.
- The existing unlinked patient registration has a different email from the
  verified patient Auth account. The test must therefore create a fresh
  synthetic registration using the exact verified patient email before linking;
  it must not bypass Patient Service ownership or edit the database directly.
- The doctor published the first live schedule through the React application.
  Read-only Scheduling verification confirms the expected clinic, doctor and
  membership ownership, `Africa/Tunis`, 30-minute duration, zero lead time,
  30-day horizon, location `Cardiology Room A`, and Tuesday/Wednesday
  `08:00–11:00` weekly windows. There are still zero appointments and zero
  appointment outbox events.
- The receptionist created a fresh active synthetic registration through the
  React application with the exact verified patient Auth email. Read-only
  Patient Service verification confirms its clinic ownership, generated
  registration and identity IDs, medical-record number, date of birth, and
  expected unlinked state. The previous differently addressed registration
  remains untouched.
- The patient completed the one-time link through the React application.
  Read-only Patient Service verification confirms the link belongs to the
  expected patient identity and the authenticated verified patient user; the
  link actor equals the linked user. Scheduling remains at zero appointments
  and zero outbox events immediately before the receptionist booking.
- The receptionist created appointment
  `ae686935-5244-4854-bc38-0e38a0d28bf6`; the doctor received its realtime
  request notification and then confirmed it. Scheduling records the correct
  receptionist booking attribution, doctor confirmation attribution, final
  `CONFIRMED` status, and version 1.
- The requested and confirmed outbox rows each published exactly once without
  error. Kafka partition 0 contains them at offsets 0 and 1 with the appointment
  ID as the key, and the Notification group has committed offset 2 with zero
  lag. Notification recorded both source offsets, created exactly one doctor
  inbox row for the request, advanced its cursor to resource version 1, and has
  zero rejected events. Confirmation has `NO_ELIGIBLE_RECIPIENT`, as expected
  because the confirming doctor is not sent another notification.
- Observed pipeline timestamps, distinct from HTTP response time, were about
  2.45 seconds from requested-event creation to outbox publication and 0.26
  seconds from publication to Notification processing; confirmation measured
  about 0.64 seconds and 0.01 seconds respectively. Browser delivery was
  manually confirmed, but an instrumented WebSocket arrival timestamp is not
  claimed.
- Manual reload verification confirms the previously delivered doctor
  notification remains available through the authenticated REST inbox after
  realtime delivery. The linked patient page also recovers the same appointment
  as `CONFIRMED`, proving the minimum patient-owned status projection without
  an organisation membership.
- The linked patient requested a second slot without an organisation membership.
  The doctor received the request in realtime, reception recovered it, and the
  doctor rejected it with a required reason. Scheduling attributes booking to
  the patient user with no staff membership, attributes rejection to the doctor
  membership, persists the same nonblank reason in current state and append-only
  audit, and ends at `REJECTED` version 1.
- The second request/rejection outbox rows each published once without error at
  Kafka partition 0 offsets 2 and 3. Notification consumed both, created exactly
  one unread doctor request notification, advanced the appointment cursor to
  version 1, rejected no events, and reports group offset 4/log end 4/lag 0.
  Rejection has no eligible in-app recipient because the patient projection
  currently uses authenticated REST recovery.
- Observed second-path pipeline timestamps were about 0.34 seconds from request
  event creation to publication and 0.01 seconds from publication to consumer
  persistence; rejection measured about 0.71 seconds and 0.01 seconds
  respectively. These are event-pipeline observations, not HTTP percentiles.
- Manual REST recovery confirms both the linked patient and receptionist views
  expose the second appointment as `REJECTED` with its recorded reason. The
  first appointment remains `CONFIRMED` for the time-gated check-in path.
- A linked-patient request using another real but unlinked registration ID is
  concealed as `404` and returns no foreign patient or appointment data. After
  returning to the portal, only the correct linked patient projection is shown.
- Two receptionist attempts against the doctor-only confirmation command were
  denied with `403`: one omitted CSRF and one supplied a valid CSRF token but
  lacked doctor authority. Read-only verification confirms the protected
  appointment remains `CONFIRMED` version 1 and the aggregate audit/outbox
  counts remain unchanged at four each.
- The owning doctor's tampered start request against the terminal rejected
  appointment returned the expected `409`. Read-only verification confirms it
  remains `REJECTED` version 1 with the original reason, while total audit and
  outbox counts remain four. At 00:01 Africa/Tunis, the first appointment's
  09:30 positive check-in path is still correctly time-gated.
- The owning doctor's pre-start no-show request also returned the expected
  `409`. The first appointment remains `CONFIRMED` version 1 with its original
  update timestamp, and aggregate audit/outbox counts remain four, proving the
  temporal denial is side-effect free.
- On 2026-08-19 the receptionist created a third disposable appointment,
  `0c225e46-8208-45f9-9213-e176eb22da57`, for 2026-08-25 10:30
  Africa/Tunis. Scheduling persists it as `REQUESTED` version 0 with `STAFF`
  booking attribution, and the doctor manually confirmed realtime receipt.
- Its request outbox row published once, Notification persisted
  `NOTIFICATION_CREATED` from Kafka partition 0 offset 4, and the consumer
  group committed offset 5 with log end 5 and zero lag.
- Read-only verification confirms all three live-test appointments still exist.
  The receptionist board displays only two because its rolling lower bound is
  the exact current instant minus one day; the 2026-08-18 09:30 confirmed
  appointment is older than that cutoff. This is a frontend history/filter
  limitation, not data loss, and remains to be resolved explicitly.
- The receptionist rescheduled the third appointment from 2026-08-25 10:30 to
  2026-08-26 09:00 Africa/Tunis with the required reason. Scheduling records
  `RESCHEDULED` version 1, while the append-only audit preserves both times,
  `REQUESTED -> RESCHEDULED`, the reason, and `STAFF` attribution.
- The reschedule outbox row published exactly once. Notification consumed it
  from Kafka partition 0 offset 5, created exactly one
  `APPOINTMENT_RESCHEDULED` inbox row, and the consumer group committed offset
  6 with log end 6 and zero lag. The doctor manually confirmed that this
  reschedule notification arrived without a page refresh.
- The receptionist then cancelled the rescheduled appointment with a required
  reason. Scheduling records `CANCELLED` version 2 and an append-only
  `RESCHEDULED -> CANCELLED` staff-authored audit row without changing the
  rescheduled appointment time.
- Its cancellation outbox row published once at Kafka partition 0 offset 6.
  Notification consumed it, created exactly one cancellation inbox row, and
  reports no rejected events; the consumer group committed offset 7 with log
  end 7 and zero lag. The doctor manually confirmed that the cancellation
  notification also arrived without a page refresh.
- All 22 PowerShell examples in the guide pass PowerShell parser validation,
  Markdown fences are balanced, and `git diff --check` passes. No application
  code, runtime configuration, database schema, or credentials changed in
  this documentation slice.

Current Phase 4M frontend refinement state (verified automated boundary):

- The doctor and receptionist appointment board now exposes explicit
  `Upcoming` and `History` controls. Each query is exactly 31 days or less,
  the windows meet at the local start of today without overlap, and the older
  confirmed appointment is no longer silently inaccessible.
- Opening an unread appointment notification now updates its cached read state
  and decrements the bell badge immediately. A failed read command restores
  both the inbox and unread-count snapshots; the successful server response
  remains authoritative.
- Added one reusable accessible management drawer with unique labelling,
  focus trapping, focus restoration, Escape/scrim close, scroll locking, and
  responsive standard/wide variants. Platform organisation creation,
  department create/edit, staff invitations, patient registration, and the
  existing management drawers now share this frame and field system.
- Preserved the existing approved typography, palette, responsive layout, and
  shared reduced-motion-safe button hover/press behavior. Added consistent
  keyboard focus visibility for selects and invalid-field styling without a
  new frontend dependency.
- Focused coverage passed 25 tests across seven changed files. The complete
  frontend gate passed 81 tests in 27 files, TypeScript checking, the Vite
  production build, and `git diff --check`.
- The responsive browser regression passed all 11 existing phone, tablet, and
  desktop captures with no document-level horizontal overflow; the private
  notification panel remains bounded at 375 px. The main chunk warning remains
  non-blocking at 504.90 kB minified and 120.85 kB gzip and is still reserved
  for the measured optimisation pass.
- Live authenticated verification passed. History exposed appointment
  `ae686935-5244-4854-bc38-0e38a0d28bf6`; the receptionist checked it in, the
  doctor received `PATIENT_CHECKED_IN` in realtime, and opening the notification
  decremented the badge and persisted its `read_at` value.
- The doctor then started and completed the appointment. Scheduling persisted
  the exact `CONFIRMED -> CHECKED_IN -> IN_PROGRESS -> COMPLETED` sequence at
  versions 1 through 4 with append-only audit records and one-attempt outbox
  publication for each transition.
- Notification consumed Kafka partition 0 offsets 7, 8, and 9. Check-in created
  the intended doctor notification; doctor-authored start and completion were
  recorded as `NO_ELIGIBLE_RECIPIENT` to avoid self-notification. The consumer
  group reached offset 10 of 10 with zero lag and the rejected-event table
  remains empty.

Current Phase 4N performance-baseline tooling state (verified boundary):

- Added `scripts/performance/Measure-SahhaGateway.ps1`, a Windows PowerShell
  5.1-compatible sequential Gateway sampler for the five implemented roles.
- The sampler accepts passwords only through a masked secure prompt, keeps
  authentication cookies in memory, logs out the temporary session, and writes
  a sanitized JSON report under the user's temporary directory without email,
  password, cookies, CSRF values, or JWTs.
- It records a first request separately, performs one unrecorded warm-up, then
  calculates nearest-rank p50, p95, p99, maximum, errors, and target result over
  30 warm requests by default. A first request is labelled cold only through an
  explicit switch after a deliberate service restart.
- The live unauthenticated probe passed through Gateway in 60.39 ms without
  creating a login session. PowerShell AST parsing also passed. This probe is a
  tool validation result, not an authenticated Phase 4 performance baseline.
- The guide now uses the compatible `New-Object` web-session construction and
  documents the preferred secure sampler command.
- The authenticated receptionist sampler subsequently completed at 16:20
  Africa/Tunis against the real local Gateway and active synthetic organisation.
  Auth session, organisation memberships, patient directory, available-doctor
  directory, and appointment history each received 30 sequential warm samples.
- All 150 recorded requests and all five first observations returned without an
  error. Warm p95 values were 52.65, 66.43, 104.82, 65.07, and 80.75 ms
  respectively; every result passed its 250 or 500 ms local target.
- Services were already warm, so the separately recorded first observations are
  not claimed as cold measurements.
- The authenticated doctor sampler then completed at 16:31 Africa/Tunis using
  the same local Gateway, organisation, and 30-sample method. Session,
  memberships, doctor availability, appointment history, and notification inbox
  produced warm p95 values of 56.44, 42.35, 89.87, 61.72, and 79.06 ms.
- All five doctor first observations returned `200`, all 150 measured requests
  completed without errors, and every p95 passed its local 250 or 500 ms target.
  That initial doctor run did not claim cold evidence because the services were
  already warm.
- A controlled restart then produced the explicit cold-stack first pass at
  16:40 Africa/Tunis. All five first observations returned `200`; Auth session,
  memberships, availability, appointment history, and notification inbox took
  49.97, 53.91, 793.09, 96.40, and 842.09 ms respectively.
- The 150 following warm samples again had zero errors and p95 values of 63.17,
  69.88, 103.49, 76.27, and 87.62 ms, all within their local targets. The larger
  first Scheduling and Notification readings are recorded as first-use
  initialization evidence, not production cold-start SLAs.
- The Gateway safe-read warm/cold baseline is recorded without an identified
  optimisation candidate.
- The 2026-08-21 Memurai baseline passed. A five-second native sample reported
  0/2/0.48 ms minimum/maximum/average over 322 samples; 500 persistent-connection
  PINGs produced p50 0.0242 ms, p95 0.1133 ms, p99 0.1449 ms, and maximum 0.2496
  ms against the 5 ms p95 target.
- Memurai used 1.41 MB of its 256 MB limit with fragmentation ratio 1.00,
  `allkeys-lru`, zero evictions, zero rejected connections, zero blocked clients,
  and an empty slow log. The cumulative hit ratio was 67.92% from 1,122 hits and
  530 misses and is recorded as context rather than a target.
- Safe metadata-only scans found 19 expiring string session entries using 10,296
  bytes, all long-TTL tombstone candidates after sampler logout; no active
  30-second projection or rate-limit key existed at that instant. No cached
  session value was read or recorded.
- The latency monitor remains deliberately disabled, so `LATENCY DOCTOR` had no
  diagnosis. The Memurai inspection and measurement gate is complete without an
  identified optimisation candidate.
- The 2026-08-21 read-only PostgreSQL preflight verified PostgreSQL 18.1 on port
  5432 and located its active configuration. `shared_preload_libraries` is
  empty, query IDs are `auto`, I/O timing is off, and no setting has a pending
  restart.
- `pg_stat_statements` 1.12 is available but not installed in any of the ten
  `sahha_*` databases. No configuration, extension, statistics, or service state
  changed during the preflight.
- All active service databases are approximately 8–10 MB with cumulative
  buffer-hit ratios of at least 99.92%, zero temporary files, and zero deadlocks.
  Reported I/O times are zero because tracking is disabled.
- Small-table estimates and scan counters were recorded without interpreting
  them as bottlenecks. Scheduling outbox polling is visible through a high
  cumulative index-scan count, but no query, index, or polling change is justified
  until statement-level timing is enabled and measured.
- On 2026-08-22 `ALTER SYSTEM` wrote the statement preload, explicit query IDs,
  and query I/O timing. Configuration reload activated `compute_query_id=on`
  and `track_io_timing=on`; the preload is valid and correctly awaits restart.
- The attempted Windows service restart was rejected because the process did
  not have Service Control elevation. PostgreSQL remained running on port 5432,
  no application interruption occurred, and no extension was created at that
  point.
- On 2026-08-24 the Administrator restart completed. The statement preload,
  explicit query IDs, and query I/O timing are all active with no pending
  restart; the default statement capacity is 5,000 with top-level tracking and
  persistence enabled.
- `pg_stat_statements` 1.12 is installed and queryable only in Auth,
  Organisation, Patient, Scheduling, and Notification. Future-service and test
  databases remain untouched, and no service-account role grants changed.
- The shared collector reset at 19:39:43 Africa/Tunis. No application database
  connections were active during verification, so controlled Gateway workload
  generation and statement/plan capture are the exact next measurement task.
- On 2026-08-24 the native Windows Kafka broker was recovered without
  reformatting its KRaft storage. A hidden newline in `KAFKA_LOG4J_OPTS` caused
  the initial batch syntax error; 158 already-tombstoned files and 51 retained
  checkpoints had a Windows read-only attribute that blocked KRaft recovery.
  Only those attributes were cleared and Kafka performed its own cleanup.
- Kafka subsequently exposed a Windows file-move conflict while compacting
  `__consumer_offsets`. For this synthetic local run only, the broker was
  started with `--override log.cleaner.enable=false`; port 9092 is verified.
  This bounded workaround is not a production or Azure configuration.
- The same readiness check found Memurai stopped and Auth plus Organisation
  absent from Eureka. Gateway, Audit, Patient, Scheduling, Notification,
  Discovery, PostgreSQL, and Kafka are available, so workload capture remains
  pending until the three missing local components are started.
- The subsequent 2026-08-24 readiness check passed: PostgreSQL, Memurai,
  Gateway, Auth, Organisation, Patient, Scheduling, Notification, Audit,
  Discovery, and Kafka all accepted connections; every application health
  endpoint returned `UP`, and all seven application services registered `UP`
  in Eureka.
- A call-count snapshot was captured across 112 existing query IDs before 30
  warm samples for each receptionist and doctor endpoint. All 300 measured
  Gateway requests completed without errors. Doctor p95 values ranged from
  50.25 to 59.20 ms; receptionist p95 values ranged from 50.44 to 67.33 ms.
- Forty-eight PostgreSQL statements changed during the controlled interval.
  The frequent Scheduling outbox poll ran 463 times at a cumulative mean of
  0.0298 ms; representative patient-directory, appointment, availability,
  membership, and notification reads averaged 0.0233-0.0565 ms. No statement
  used temporary blocks.
- Representative `EXPLAIN (ANALYZE, BUFFERS)` reads executed in 0.056-0.206 ms
  across Organisation, Patient, Scheduling, and Notification. The Auth plan
  took 1.594 ms after one physical page read. Existing indexes supported the
  key lookups, including `ix_user_platform_role_active_user`,
  `ix_membership_user_status`,
  `uq_patient_registration_organisation_patient`,
  `ix_appointment_outbox_ready`, and
  `ix_in_app_notification_recipient_history`. No index or query change is
  justified by this small synthetic baseline.
- Post-test verification kept every application health endpoint `UP`, Memurai
  returned `PONG`, and Kafka remained reachable. The appointment topic has one
  partition with broker 1 as leader and in-sync replica; Notification is at
  offset 10 of 10 with zero consumer lag.

Current Phase 4O frontend consistency state (verified boundary):

- Replaced remaining visible Aegis identity in the landing, authentication,
  shared portal, staff, legal, browser-title, metadata, and error-boundary
  surfaces with Sahha. Legacy CSS selectors, asset paths, and browser storage
  keys remain unchanged intentionally so the approved design and saved local
  demo state stay compatible.
- Normalised the real Platform Administrator organisation directory and form to
  the project's `organisation` terminology, including headings, labels, states,
  errors, accessible names, and component tests. The platform navigation and
  organisation portal label now use the same terminology.
- Added Sahha identity and document-title assertions to the prepared 11-route
  browser gallery and retained its keyboard, drawer, notification-panel, and
  document-level overflow checks.
- Added `frontend/scripts/role-live-smoke.mjs` plus
  `scripts/performance/Test-SahhaFrontendRoles.ps1`. The secure wrapper prompts
  for synthetic doctor and receptionist passwords, stores no credentials,
  checks six real Gateway-backed routes across phone/tablet/desktop widths,
  detects failed API responses, verifies the notification panel, writes only
  sanitized screenshots, and logs both temporary sessions out.
- `npm.cmd run typecheck`, 9 focused tests, all 27 frontend test files and 81
  tests, the production build, and all 11 prepared browser checks passed. The
  existing approximately 505 kB legacy main-chunk advisory remains recorded and
  is not a regression from these changes.
- PowerShell AST parsing and Node syntax checks pass. After the backend stack
  became available, Vite was started on port 5173 and `npm.cmd run smoke:auth`
  passed against the real Gateway: real-auth mode was active, CSRF was issued,
  an unknown user returned `401` with a request ID and no access cookie, and the
  375 px registration route had no horizontal overflow.
- The developer then ran the secure credentialed role gate. All six real
  Gateway-backed scenarios passed: doctor appointments at 1440 px, doctor
  availability at 1024 px, doctor overview and notification panel at 375 px,
  receptionist patients at 1440 and 375 px, and receptionist appointments at
  1024 px. Every document/body width matched its viewport, every title ended in
  `| Sahha`, all six exposed Sahha branding, and the aggregate API-error count
  was zero. The wrapper logged both sessions out and printed no credential.

Mandatory Phase 4-to-Phase 5 acceptance and optimisation gate:

- [x] Complete the limited patient appointment request/status projection with
      explicit account-to-patient linkage and negative authorisation tests.
- [x] Run the entire live Phase 4 journey through Gateway with Platform
      Administrator, Organisation Administrator, receptionist, doctor, and
      patient roles, including the principal denial cases.
- [x] Produce one step-by-step guide for starting the local stack and testing
      every implemented application part, including exact accounts, expected
      HTTP states, UI evidence, Swagger checks, and recovery checks.
- [x] Include a repeatable Gateway response-time baseline in that guide using
      browser Network timing and command-line samples, then record warm/cold
      results and percentile targets before attempting optimisation.
- [x] Include Kafka inspection instructions for topic records, keys, headers,
      partitions, consumer-group lag, outbox publication, duplicate handling,
      and verification that event payloads remain minimal.
- [x] Include Memurai/Redis inspection instructions for safe key discovery,
      types, TTLs, session projections, revocation tombstones, and rate-limit
      counters without exposing reusable credentials.
- [x] Include PostgreSQL query-time instructions using synthetic data,
      `pg_stat_statements`, and `EXPLAIN (ANALYZE, BUFFERS)` for selected slow
      requests, with before/after index evidence and no speculative tuning.
- [x] Consolidate V1 creation/edit forms around one shared form/drawer system,
      finish explicit hover/focus states, normalize visible Sahha terminology,
      and extend browser coverage to the real Phase 4 role workflow.
- [x] Do not start Phase 5 until the guide, measurements, live acceptance,
      security denials, and targeted UI consistency pass are recorded and
      verified.

Exit criteria:

- [x] The doctor configures availability.
- [x] The receptionist books an available slot and cannot double book it.
- [x] The doctor receives a real-time notification and confirms/reschedules.
- [x] The receptionist checks the patient in.
- [x] Invalid state transitions and stale versions return safe conflicts.

## 8. Phase 5 — Clinical record and protected files

Status: `COMPLETE`

Goal: conduct, finalise, and safely correct a basic consultation with protected
medical documents.

Milestone sequence:

### Phase 5A — Authorised draft consultation foundation

Status: `COMPLETE`

- Connect Clinical Service to its restricted `sahha_clinical` database and an
  isolated test database using Flyway, JPA schema validation, and the existing
  local secret-loading convention.
- Add resource-server JWT validation, cookie/CSRF enforcement, request IDs,
  safe Problem Details, OpenAPI, Gateway routing, and Eureka-aware internal
  clients using the established service patterns.
- Add a minimal Scheduling clinical-context decision endpoint. Scheduling
  remains authoritative for appointment state and returns only appointment,
  organisation, patient-registration/patient, doctor, status, time, and version
  data after validating the active organisation and treating doctor.
- Create a consultation only from the authenticated doctor's own
  `IN_PROGRESS` appointment. The browser supplies only the appointment ID;
  Clinical copies all other ownership identifiers from Scheduling's decision.
- Make draft creation retry-safe with one consultation per appointment. Support
  authorised consultation read and versioned draft update with stale-write
  `409` handling.
- Persist append-only Clinical audit and minimal transactional outbox rows in
  the same transaction as each draft command.
- Prove receptionist, unrelated-doctor, wrong-organisation, wrong-status,
  malformed-token, stale-version, duplicate-request, and unavailable-
  Scheduling behavior before expanding the aggregate.

Phase 5A proposed decisions for review:

- The appointment is the initial explicit care relationship. A separate broad
  doctor-patient grant is not invented in Phase 5; referrals and selected
  sharing remain owned by Communication Service in Phase 6.
- Starting an appointment remains a Scheduling command. Consultation creation
  is a retry-safe Clinical command immediately afterward, avoiding a distributed
  transaction while preventing forged clinical ownership.
- An authoring doctor may read their own consultation in the same active
  organisation. Access to another doctor's same-organisation history requires
  a current confirmed/checked-in/in-progress appointment decision and returns a
  minimum-necessary summary rather than raw consultation aggregates.
- The first migration contains the consultation root, local audit, and outbox.
  Structured symptoms, vitals, diagnoses, medication, and prescription child
  tables are added in Phase 5B so the foundation stays reviewable.
- Clinical events contain identifiers, event type, occurred-at time, actor,
  organisation, appointment/consultation IDs, and resource version only. Notes,
  diagnoses, medication, and other clinical content never enter Kafka or audit
  payloads.

Phase 5A exit criteria:

- [x] A doctor can create, read, and version-update one draft consultation from
      their own in-progress appointment through Gateway.
- [x] Retrying creation returns the same consultation and creates no duplicate.
- [x] Receptionist, unrelated doctor, cross-organisation context, and invalid
      appointment states receive safe denials without clinical serialization.
- [x] Concurrent draft updates preserve one winner and return a safe conflict
      for stale versions.
- [x] PostgreSQL integration, HTTP security, client-contract, audit/outbox,
      Gateway routing, and frontend service-adapter tests pass.

Verified Phase 5A evidence:

- Clinical owns `sahha_clinical`; Flyway created and Hibernate validated the
  isolated `clinical_test` schema. The first migration contains only the draft
  consultation root, append-only local audit, and transactional outbox.
- Scheduling exposes a doctor-only internal clinical-context decision that
  validates the live organisation membership and exact appointment doctor,
  then returns only the minimum appointment identifiers, status, times, and
  version. Its internal route is not exposed by Gateway.
- The public create contract accepts only `appointmentId`. Clinical forwards
  the signed access cookie, derives organisation/patient/doctor ownership from
  Scheduling, and requires `IN_PROGRESS`; browser-supplied ownership fields do
  not exist in the request model.
- PostgreSQL `ON CONFLICT` creation enforces one consultation per appointment
  and returns the existing aggregate on retry without a second audit/outbox
  command. Draft updates take a short pessimistic row lock, compare the
  explicit version, and return `409` for a stale writer.
- Clinical uses cookie JWT validation, doctor role enforcement, double-submit
  CSRF for commands, request IDs, no-store responses, safe Problem Details,
  OpenAPI, Eureka-aware Scheduling discovery, and the Gateway consultation
  route. The frontend now has typed consultation contracts and a tested REST
  adapter; no Phase 5 UI was claimed complete.
- `scheduling-service` passed 31 tests, including minimal-context and negative
  role/ownership cases. `clinical-service` passed 6 tests covering client
  forwarding/mapping, migration/context startup, retry-safe create, authorised
  read, draft update, stale version, CSRF, receptionist/unrelated-doctor,
  wrong organisation/status, and unavailable Scheduling.
- `api-gateway` passed 28 routing/security/WebSocket tests. The complete
  frontend passed 82 tests in 28 files and its TypeScript/Vite production build.
  The existing approximately 505 kB main-chunk advisory remains non-blocking.

### Phase 5B — Structured clinical content and record integrity

Status: `COMPLETE`

- Add relational symptoms, history, vitals, examination findings, diagnoses,
  medication/basic prescription items, assessment, treatment, follow-up, and
  notes with JSONB only for genuinely variable specialty measurements.
- Finalise/sign a complete draft using an optimistic version and make the
  original record immutable.
- Store corrections as append-only field-level records with server-derived old
  value, new value, author, timestamp, reason, and consultation version. Build
  the effective view without overwriting the signed source value.
- Publish minimal `consultation.finalised.v1` and
  `consultation.corrected.v1` events through the outbox.

Phase 5B exit criteria:

- [x] The owning doctor can replace one complete structured draft under an
      explicit optimistic version.
- [x] Finalisation rejects incomplete records and makes the persisted source
      root and children immutable at both service and database levels.
- [x] Corrections are append-only, attributable, reasoned, versioned, and
      produce an effective view without changing the signed source value.
- [x] Clinical audit/outbox rows contain no notes, diagnoses, symptoms, vital
      values, medication, or other clinical payload.
- [x] The Clinical schema, HTTP/security behavior, event publication boundary,
      frontend TypeScript contract, automated tests, and production build pass.

Verified Phase 5B evidence:

- Flyway V2 added relational symptoms, history, vital signs, examination
  findings, diagnoses, medication/basic prescription items, corrections, and
  finalisation fields. JSONB is limited to bounded primitive specialty
  measurements. Flyway V3 added expiring outbox claims and tightened the signed
  root trigger to protect its identifier and creation timestamp as well.
- Whole-draft replacement locks the owned consultation briefly, validates the
  supplied version, replaces the child aggregate, and returns the new effective
  record. Finalisation requires a reason, assessment, follow-up, symptom,
  examination finding, active diagnosis, and treatment or complete prescribed
  medication instructions.
- PostgreSQL triggers reject silent changes to a finalised root or child row and
  reject updates/deletes to correction rows. A correction stores the
  server-derived previous effective value, new value, field/target, actor,
  reason, timestamp, and consultation version; reads overlay corrections while
  leaving the signed source untouched.
- The Clinical event mapper emits schema-versioned identifier-only envelopes.
  The outbox publisher claims rows in a short transaction, waits for Kafka
  outside that transaction, acknowledges by claim token, and releases failures
  with bounded exponential backoff. Finalisation and correction wire names are
  `consultation.finalised.v1` and `consultation.corrected.v1` on
  `sahha.clinical.consultations.v1`.
- Clinical Service passed all 11 tests with zero failures or errors, including
  Flyway V3/Hibernate validation, HTTP authorization, completeness, optimistic
  conflicts, source-tamper rejection, payload minimisation, and Kafka
  acknowledgement/failure behavior. The frontend passed all 83 tests in 28
  files and its TypeScript/Vite production build; the existing approximately
  505 kB main-chunk advisory remains non-blocking.

### Phase 5C — Clinical summary and appointment completion

Status: `COMPLETE`

- Expose a role-safe, minimum-necessary same-organisation patient summary only
  after a live Clinical/Scheduling access decision.
- Allow the author to read their own finalised consultation while preventing a
  receptionist or unrelated doctor from resolving its existence.
- Consume consultation-finalised events idempotently in Scheduling to move the
  matching `IN_PROGRESS` appointment to `COMPLETED`, with REST recovery and
  conflict evidence rather than a cross-database transaction.
- Complete read/write/finalisation/correction audit coverage and notification
  projections without clinical payloads in events.

Phase 5C exit criteria:

- [x] A doctor with a live confirmed, checked-in, or in-progress appointment can
      read only the bounded finalised summary for that organisation and patient.
- [x] An unrelated doctor receives resource hiding and a receptionist receives
      role denial; granted and care-relationship-denied summary reads are
      append-only audited.
- [x] A finalisation event completes its matching in-progress appointment once,
      and duplicate delivery is idempotent.
- [x] Completion mismatches create durable conflict evidence, while an owning
      doctor can invoke the version-checked REST recovery path.
- [x] The completion projection remains compatible with Notification Service
      and contains no consultation content.
- [x] Gateway routing, PostgreSQL migrations, backend tests, frontend contracts,
      the frontend test suite, and the production build pass.

Verified Phase 5C evidence:

- Scheduling owns the live patient-care decision and exposes it only on an
  internal doctor-only route. Clinical rechecks exact organisation, actor,
  patient registration, and patient identifiers before assembling at most 20
  finalised encounters containing only reason, diagnoses, medication summary,
  and allergy history.
- Clinical Flyway V4 added append-only access audit rows. Scheduling Flyway V7
  added the idempotent consumed-event ledger with Kafka/REST source metadata,
  applied/idempotent/conflict outcomes, appointment versions, and safe conflict
  codes—never clinical content.
- `consultation.finalised.v1` is decoded with a bounded schema and key check.
  Scheduling locks the appointment, changes only `IN_PROGRESS` to `COMPLETED`,
  emits the existing `APPOINTMENT_COMPLETED` outbox projection, and records
  duplicates or conflicts without a cross-service database transaction.
- The public Clinical recovery endpoint reuses the stored finalisation outbox
  identity and version; its internal Scheduling call forwards the authenticated
  cookie and already validated double-submit CSRF context. Internal recovery is
  not routed through Gateway.
- IntelliJ local profiles now enable the Clinical outbox publisher and
  Scheduling clinical consumer against `localhost:9092`; test profiles keep
  external Kafka listeners disabled.
- Gateway, Scheduling, and Clinical passed 29, 36, and 14 tests respectively.
  The frontend passed all 84 tests in 28 files and its TypeScript/Vite build.
  `git diff --check` passed apart from the pre-existing line-ending advisory;
  the approximately 505 kB main-chunk advisory remains non-blocking.

### Phase 5D — Protected file storage

Status: `COMPLETE`

Phase 5D delivery slices:

- [x] File Service persistence and private object-storage foundation.
- [x] Clinical attachment decision, security, upload negotiation, and streaming.
- [x] Pending-scan workflow, explicit synthetic local clean hook, and rejection.
- [x] Short-lived authorised download grants, download streaming, audit/outbox,
      Gateway/frontend contracts, and acceptance tests.

- Connect File Service to `sahha_file` and SeaweedFS with independently owned
  metadata, upload state, checksum, content type/size, scan status, and external
  consultation/patient/organisation references.
- Negotiate a short-lived upload ticket, then stream bytes through Gateway and
  File Service to SeaweedFS with bounded size/type/checksum validation. The
  browser does not connect directly to SeaweedFS and file bytes never pass
  through Kafka.
- Keep new objects unavailable while scan status is pending; expose a scanner
  hook and an explicitly synthetic local clean-path, not a production malware-
  scanning claim.
- Ask Clinical Service for a live minimum-necessary attachment access decision.
  Issue short-lived opaque Gateway download grants and never permanent public
  object URLs.
- Audit upload, availability, download-grant, download, denial, and expiry, and
  publish only minimal file-availability metadata through an outbox.

Verified Phase 5D upload-slice evidence:

- SeaweedFS `4.41` was downloaded from its official release, MD5-verified, and
  installed natively at `C:\Users\LENOVO\seaweedfs\4.41\weed.exe`. The local
  master, filer, S3 gateway, and volume endpoints run on loopback only; local
  setup and lifecycle commands are documented in `docs/LOCAL_SEAWEEDFS.md`.
- File Service now uses the AWS S3-compatible client with endpoint override and
  path-style access for SeaweedFS. The bucket is private and lazily created;
  PostgreSQL remains authoritative for ownership, lifecycle, digests, audit,
  and later access grants.
- Clinical exposes one doctor-only minimum attachment decision. It derives the
  actor and active organisation from the access token, uses an exact scoped
  consultation query, returns no notes or clinical content, hides resources
  from unrelated doctors, and rejects receptionists.
- File Service validates the cookie JWT and organisation role, requires
  double-submit CSRF for commands, revalidates exact consultation ownership
  through Clinical, persists only the SHA-256 digest of a 256-bit one-time
  upload ticket, and streams bounded bytes through File Service. The browser
  receives no SeaweedFS address, credentials, bucket, or storage key.
- Upload declaration and streaming enforce the type allowlist, exact content
  length, maximum size, optional expected SHA-256, server-computed SHA-256,
  single ticket use, random identifier-only storage keys, failure cleanup, and
  `PENDING` scan state. Stored bytes remain unavailable until the next scan
  slice marks them clean.
- Gateway now routes `/api/v1/files/**` to File Service and allows the
  `X-Upload-Token` CORS header while retaining credentialed-origin policy.
- File Service passed 11 ordinary tests with zero failures/errors and its
  separately enabled real SeaweedFS adapter round trip passed 1/1. The targeted
  Gateway routing/CORS suite passed 19/19 and the Clinical consultation/access
  suite passed 4/4. These tests cover role denial, resource hiding, CSRF,
  mismatched downstream identity, one-time use, MIME canonicalisation,
  checksum failure cleanup, append-only audit counts, and private storage.
- The follow-on scan slice adds a local-profile-only explicit synthetic
  `CLEAN`/`REJECTED` decision. It is disabled by default outside the local
  profile and is explicitly documented as a development aid, not a malware
  scanner or production security control.
- Clean decisions first verify that private bytes still exist and then commit
  the state change, append-only audit, and minimal `medical-file.available.v1`
  outbox row atomically. Rejected decisions commit an unavailable state plus
  audit/minimal `medical-file.rejected.v1` outbox row before removing bytes;
  an idempotent retry can repeat cleanup without duplicating evidence.
- File Service passed 15 ordinary tests with zero failures/errors after the
  scan slice; its one additional live SeaweedFS adapter test remains explicitly
  opt-in. Coverage proves pending files are unavailable, clean decisions retain
  bytes, rejected decisions remove bytes, repeats are idempotent, pre-upload
  decisions conflict, receptionists are denied, and the synthetic controller
  is absent when its production-default feature flag is false.
- The final slice exposes only bounded consultation-file metadata after a live
  Clinical ownership decision. Grant issuance revalidates the exact doctor,
  active organisation, consultation, patient registration, and patient before
  creating a 256-bit two-minute grant whose digest—not bearer value—is stored.
- Downloads use the Gateway path plus `X-Download-Token`, keeping the bearer
  secret out of URLs, browser history, and ordinary proxy logs. The exact
  doctor/organisation/file binding is consumed once under a pessimistic lock;
  only `STORED` + `CLEAN` files stream, and responses use `no-store`, bounded
  content metadata, and an attachment disposition without exposing SeaweedFS.
- Grant issuance, successful stream authorization, replay, invalid token,
  expiry, revoked clinical relationship, unavailable state, and object-store
  failure produce append-only audit evidence. Object I/O remains outside the
  database transaction; a missing object consumes the fail-safe one-time grant
  and adds a failure audit rather than weakening access.
- The File outbox now claims availability/rejection rows with `SKIP LOCKED`,
  publishes identifier-only events to `sahha.file.medical-files.v1` keyed by
  medical-file ID, waits for Kafka acknowledgement outside the database
  transaction, and records publication or bounded retry state by claim token.
  Filename, checksum, storage key, token, and clinical content remain absent.
- Gateway forwards the one-time download header and permits it only through the
  configured credentialed CORS origin. The frontend has typed listing,
  negotiation, raw streaming, grant, and Blob-download contracts; returned
  versioned Gateway paths are normalized without allowing direct storage calls.
- Final verification passed 33/33 Gateway tests and 24/24 ordinary File tests
  (plus one intentionally skipped opt-in live test), packaged both services,
  and passed the explicit live SeaweedFS round trip 1/1. The frontend passed
  87/87 tests with four workers and its TypeScript/Vite production build; the
  existing approximately 506 kB main-chunk advisory remains non-blocking.

### Phase 5E — React integration and Phase 5 acceptance

Status: `COMPLETE`

- Replace the doctor consultation/summary/file mocks with typed Gateway REST
  services, TanStack Query state, React Hook Form/Zod validation, explicit
  optimistic versions, and the approved responsive UI components.
- Run the complete checked-in → in-progress appointment → draft consultation →
  clinical content → file upload → finalisation → appointment completion →
  correction journey with receptionist/unrelated-doctor denial cases.
- Record automated, browser, PostgreSQL, SeaweedFS, Kafka/outbox, audit, security,
  and response-time evidence before Phase 6.

Verified frontend integration slice:

- The doctor appointment lifecycle no longer offers direct manual completion
  for an in-progress visit. Starting a checked-in appointment now creates the
  retry-safe Clinical consultation and opens it; an already in-progress row
  exposes the same safe recovery entry point. Consultation finalisation remains
  the source of appointment completion through the existing Kafka/recovery
  workflow.
- The former doctor clinical mock route now loads a real Gateway-backed work
  queue and consultation workspace. TanStack Query owns appointment,
  consultation, minimum-necessary patient-summary, and protected-file server
  state; the browser never calls an internal service or object-storage URL.
- React Hook Form and Zod cover narrative fields, symptoms, history/allergies,
  vitals, examination, diagnoses, medication, treatment, and follow-up. Valid
  drafts autosave after a bounded pause, manual save remains available, every
  command carries the latest server version, and finalisation applies the
  stricter backend-aligned completeness policy.
- Finalised records render read-only and the workspace exposes append-only
  consultation-field corrections with the required new value and reason. The
  correction history retains old/new values, actor-backed server evidence,
  time, and consultation version.
- The protected-file panel negotiates and streams uploads through Gateway,
  lists safe metadata, exposes the local synthetic clean decision only in the
  Vite development build, and downloads clean files through a one-time opaque
  header-bound grant. No SeaweedFS endpoint, bucket, key, or credential enters
  the UI contract.
- The clinical route is lazy loaded as a separate approximately 39.03 kB
  minified chunk. This reduced the main JavaScript chunk from the initial
  post-integration 534.58 kB result to 496.09 kB and removed the build's
  greater-than-500-kB warning.
- Focused clinical/scheduling/file tests pass 17/17. The complete frontend
  suite passes 95/95, TypeScript compilation passes, the production build
  succeeds, and targeted diff checks report no whitespace errors. Live
  multi-service/browser/storage/event/audit/performance acceptance is not yet
  claimed because the local stack was not running during this slice.

Tasks:

- [x] Define the care relationship that authorises consultation access.
- [x] Model consultation drafts, history, symptoms, vitals, examination,
      diagnoses, assessment, treatment, medication, follow-up, and notes.
- [x] Keep basic prescription items inside Clinical Service for V1.
- [x] Start consultations only from an authorised appointment or explicit care
      relationship.
- [x] Implement draft autosave with explicit versions.
- [x] Implement finalisation/signing and immutable final records.
- [x] Implement append-only corrections with old/new values, author, time, and
      reason.
- [x] Create role-safe patient medical-summary projections.
- [x] Model file metadata and consultation/patient/organisation links.
- [x] Implement authorised upload negotiation, size/type/checksum validation,
      SeaweedFS storage, scan-status hooks, and short-lived download access.
      Upload, scan decisions, rejection, and one-time downloads are verified.
- [x] Audit clinical reads, writes, finalisation, correction, upload, and
      download.
- [x] Integrate the doctor patient summary, consultation workspace, diagnosis,
      medication, follow-up, and file UI.
- [x] Keep receptionist endpoints unable to resolve clinical or file content.

Exit criteria:

- [x] The checked-in appointment can become an in-progress consultation.
- [x] The doctor records and finalises the consultation.
- [x] The final record cannot be overwritten.
- [x] A correction preserves both values and its reason.
- [x] An authorised doctor can access a short-lived Gateway file path with an
      opaque header-bound grant.
- [x] A receptionist and unrelated doctor cannot access clinical data or files.

## 9. Phase 6 — Messaging, referral, and selected sharing

Status: `IN PROGRESS`

Goal: support selected-information second opinions and explicit same-organisation
shared treatment, without granting implicit or cross-organisation patient access.

Tasks:

- [x] Model authorised direct-doctor conversations, participants, and immutable
      messages.
- [x] Add protected message attachments through File Service.
  - [x] Communication references/context and immutable retry identity.
  - [x] File-owned new upload, quarantine, participant-only one-use download.
  - [x] Messenger upload/send/download UI, failure and retry recovery.
  - [x] Feature-specific backend, frontend, security and live integration checks.
        Full-application testing stays paused per the latest user instruction.
        Verified 2026-09-26: 239 affected backend tests (one optional legacy storage
        skip), 26 focused frontend tests/build, four runner contracts and 29 real
        browser/Gateway/private-storage assertions. Synthetic scan decisions only;
        production malware scanning is not claimed. See the checkpoint above.
- [x] Ensure a patient mention stores context but grants no clinical access.
- [x] Support explicit author-owned finalised-source collaboration after encounter
      completion without inferring ongoing care: immutable/idempotency-bound source,
      live original-author membership checks and the existing referral/messaging UI.
      Verified 2026-09-18/19: 186 backend tests, 225 frontend tests, production build,
      81 native selected-sharing assertions and 34 intercepted browser checks.
- [x] Model immutable second-opinion/shared-treatment referral types and separate
      accepted-care participation for both doctors at the Communication boundary.
      Verified 2026-09-20: 125 affected backend tests, 227 frontend tests and builds.
      Old referrals stay second opinions. Creation and synchronous live
      Clinical/File acceptance are now verified in Phase 6F4 below.
- [x] Implement Clinical-owned same-organisation finalised-history discovery and
      read-only records/corrections under fresh shared-care decisions, with a
      protected referral-drawer history preview. Verified automated API/UI slice
      2026-09-21: 123 backend tests, 266 frontend tests/builds and two browser cases.
- [x] Implement protected encounter document discovery/metadata and one-time
      downloads under fresh shared-care plus Clinical-owned finality/patient checks.
      Read-only document UI integrated. Verified automated API/UI slice 2026-09-21:
      214 backend tests passed (one optional native-storage skip), 309 frontend
      tests, both builds and two intercepted browser cases. See Phase 6F3.
- [x] Authorise shared-treatment access to the patient's finalised clinical
      history and protected documents inside the same organisation, with consent,
      expiry/revocation and immutable originals. Verified 2026-09-21: native
      Gateway/Communication/Clinical/File gate passed 112 assertions. Creation
      UI passed 319 frontend tests/build and eight browser contract cases.
      Notifications are now verified in Phase 6F5. The complete live browser/
      new-treatment journey remains exit work; this is not completion of Phase 6.
- [x] Model referral draft, sent, accepted, rejected, active, completed,
      revoked, and expired states.
- [x] Model selected share items rather than a whole-record boolean.
- [x] Record consent type, evidence/reference, purpose, and access duration.
- [x] Implement recipient validation and minimum-necessary sharing at the
      Communication ownership boundary.
- [x] Expose a share-access decision API owned by Communication Service.
- [x] Require Clinical and File services to validate grants before returning
      externally shared resources.
- [x] Use only short bounded Redis caching for decisions and invalidate it on
      grant changes.
- [x] Publish referral/share lifecycle events and generate real-time notifications.
      Verified 2026-09-24: all six types through native Gateway/Kafka and real React
      WebSockets, with private routing and REST recovery. See Phase 6F5.
- [x] Implement scheduled expiry and immediate revocation.
- [ ] Integrate doctor messages, referral creation, incoming requests, selected
      data preview, acceptance/rejection, and revocation UI.
- [ ] Audit message attachments, referrals, decisions, grant use, revocation,
      expiry, and denied access.

### Phase 6F1 - typed referrals and accepted shared-care authority

Status: `COMPLETE` for the Communication-owned model, decision API and typed UI
wording only. This does not complete shared-treatment history/files or Phase 6.

- Forward-only V4 migration defaults old rows to SECOND_OPINION and prevents scope
  mutation. Omitted API types remain selected-only; retry identity includes type.
- SHARED_TREATMENT can carry no selected items because its separate consent scope
  is finalised same-organisation care history. Second opinions still require at
  least one selection. Consent/evidence, duration and sender patient authority
  remain required for both types.
- Acceptance atomically creates two immutable care-participation records bound to
  the existing live sharing grant, local audits and referral outbox event.
  Drafts, sent requests, rejection and second opinions create no care participation.
- GET `/api/v1/sharing/care-access-decisions?patientRegistrationId=...` uses the
  authenticated doctor's JWT organisation/identity, both original live doctor
  memberships and active unexpired referral/grant state. The response is no-store,
  contains no clinical data and is not an edit permission. Both participants are
  eligible; denial returns no grant/patient identifiers. No Redis authority cache.
- Revocation, completion and expiry end this grant's authority but retain its
  participation history. Independent valid grants are unaffected. The selected-
  resource decision endpoint remains exact-selection-only, even for shared care.
- React displays referral type/responsibility and distinct acceptance wording;
  its composer remains SECOND_OPINION until the wider viewer is integrated.
- Verification: Communication/shared-session `package` passed (98 + 27 tests,
  no skips); full frontend production build and 227 tests across 44 files passed.
  The backend includes real PostgreSQL HTTP/SQL tests and an actual V1-to-V4
  active-legacy-grant upgrade in a unique transaction-rolled-back schema. Native
  Redis cache regressions passed with temporary ownership-checked Redis, then it
  stopped. No full-stack shared-care acceptance or cloud readiness is claimed.
- Focused migration/care follow-up passed all 12 tests, including the canonical
  ORGANIZATION_ADMIN denial and the recipient's own replacement membership.
- Final resource audit: all twelve project applications DOWN, zero owned native/
  application runtimes; Redis/Kafka/SeaweedFS project listeners absent. Shared
  PostgreSQL and an unrelated Apache httpd listener on 8080 were left untouched.
  `git diff --check` passed (only pre-existing line-ending conversion warnings).
- Next task: Clinical finalised-history consumer with resource-owner checks.
  File metadata/download checks (including outstanding tokens), creation/viewer
  UI, referral notifications and live two-doctor acceptance follow within referrals.

### Phase 6F2 - protected Clinical shared-care history

Status: `COMPLETE` for the implemented Clinical API and read-only React slice with
automated owner-boundary integration checks. The combined live Clinical/Communication/
File referral journey remains pending and Phase 6 is not complete.

- Added Doctor-only GET `/api/v1/clinical/shared-care/{patientRegistrationId}/consultations`
  and `/{consultationId}`. Gateway's existing Clinical route covers both. The list
  is paginated metadata only (default 20, maximum 50); every detail read requests
  a new live Communication decision and returns effective finalised content with
  attributable corrections. No author/draft/write/appointment path is widened.
- Communication responses must bind to the JWT organisation/doctor and requested
  registration, carry grant/referral IDs and a future expiry. Malformed/outage
  responses fail closed; denied/expired grants conceal protected data. Clinical's
  own queries independently require the same organisation/patient and FINALIZED.
- Local success/denial audit remains mandatory. Clinical V6 adds CARE_HISTORY to
  the allowed audit metadata categories, retaining old rows and append-only guards.
  The initial test exposed this missing DB category; the forward migration fixed it.
- The existing referral drawer now offers on-demand history for either active
  shared-care participant, not second opinions. Reuses the approved read-only
  renderer; no edit/download controls or author/file queries. Payloads stay only
  in component state. Five-second rechecks, server/referral expiry and identity/
  version/lifecycle changes clear content; late requests cannot repopulate it.
- At this checkpoint shared-treatment creation and document browsing were
  unavailable. Document browsing is now implemented and verified in Phase 6F3;
  shared-treatment creation remains the next task.
- Verification: `mvnw.cmd -pl clinical-service -am package` passed all 123 tests
  (96 Clinical + 27 shared-session), zero skips. Real PostgreSQL HTTP tests cover
  finality, org/patient/role boundaries, multiple authors, correction integrity,
  paging, denial/expiry/outage rechecks and no author-write permission escalation.
  Downstream transport tests cover context binding and malformed/expired responses.
- Frontend production build and all 266 tests across 46 files passed. Chromium
  intercepted-Gateway checks passed at 1440 and 375 pixels: explicit opening,
  correction provenance, denied recheck/retry, completion cleanup, no file/author
  reads and viewport fit. These two browser cases are not live backend acceptance.
- Browser and owned Vite server closed in finally; all twelve project applications
  are DOWN, project listener count and owned native/application runtime count are
  zero. Shared PostgreSQL/other unrelated processes were not stopped. Retained
  synthetic application data was not reset or migrated; V6 ran only in test schema.
- Next task: shared-care File enforcement, including outstanding-token revocation.

### Phase 6F3 - protected shared-care documents

Status: COMPLETE for the implemented Clinical/File API and read-only React slice
with automated owner-boundary integration checks. The combined live
Communication/Clinical/File journey is still pending; Phase 6 remains IN PROGRESS.

- Clinical exposes a minimal, no-store attachment context for one finalised
  encounter, binding organisation, registration, global patient, consultation,
  actor and expiry. It requests a fresh Communication care decision every time;
  it returns no narratives and never substitutes for the author/upload context.
- File offers paginated (20 default, 50 maximum) clean-document discovery by
  encounter, individual metadata, download grants and byte retrieval under
  /api/v1/files/shared-care/{patientRegistrationId}. All browser calls use the
  existing Gateway route. File independently binds its immutable patient and
  consultation identifiers; drafts, other patients/organisations and unsafe files
  are not exposed. Dependency failure never falls back to author or selected access.
- Every token issuance and actual byte request rechecks Clinical/live care.
  Tokens are actor/file/organisation bound, one-time and bounded by care expiry.
  File V4 adds immutable OWN/SELECTED/SHARED_CARE scopes: a token cannot cross
  access routes. Existing pre-migration tokens stay LEGACY and fail closed until
  reissued. Old migrations, file identities and append-only audit guards remain.
- Encounter-list success/denial (including empty lists), metadata reads and
  download decisions are recorded locally. No central Audit history work added.
- The permission catalogue records the explicit Doctor-only
  file:read:shared-care authority and unchanged upload/author-write boundaries.
- React reuses the existing history/drawer and workflow components. Documents
  open only on request, page without sample data, recheck every five seconds and
  clear on denial/expiry/context/lifecycle changes. In-flight downloads cannot
  create browser URLs after access/context becomes stale. Tokens stay in request
  headers, not URLs/storage; short-lived blob URLs are revoked. Downloaded copies
  cannot be recalled by subsequent revocation.
- Verification: mvnw.cmd -pl clinical-service,file-service -am package passed
  214 tests (98 Clinical, 89 File, 27 shared-session); the one optional
  SeaweedFsLiveStorageIntegrationTests case was skipped because its native runtime
  was not started. Security/HTTP tests use real PostgreSQL test schemas with
  isolated authority/storage dependencies; transport contracts are tested
  separately. Clinical and File executable JAR packaging passed.
- Coverage includes finality, org/registration/global-patient isolation, denied
  and unavailable authority, expiry/revocation after issuance, unconsumed denied
  tokens, replay/theft/cross-route use, immutable scope, roles/CSRF and unchanged
  author uploads. Initial Java compile/test-version failures were corrected;
  all final affected tests passed.
- Frontend: all 309 tests across 48 files and TypeScript/Vite production build
  passed. Real Chromium at 1440/375 pixels passed explicit document opening,
  header-token download, denied-poll clearing/retry, lifecycle cleanup and
  viewport assertions using intercepted synthetic Gateway contracts. These
  browser cases are not live multi-service acceptance or production scanner tests.
- Cleanup: browser/Vite closed in finally. All 12 project apps are DOWN; zero
  project listeners and owned native/application runtimes remain. Shared
  PostgreSQL and unrelated processes were retained. Only test schemas migrated;
  retained synthetic application data was not reset or migrated in this slice.
- Next task: explicit shared-treatment creation in the existing referral composer.

### Phase 6F4 - explicit creation and live shared-care access

Status: COMPLETE for referral creation and the synchronous, native shared-care
access gate. Notification delivery, new treatment encounters and the full live
browser/Kafka referral journey are not included in this completion.

- Reused the approved composer, source/recipient discovery and review layout.
  Second opinion stays the default and requires explicit selected information.
  Shared treatment requires a separate acknowledgement that both doctors remain
  responsible and authorised finalised same-organisation history/documents are
  accessible until termination, including subsequently finalised encounters.
- Changing type clears selections, purpose, consent basis/evidence/time and review
  acknowledgements. Shared treatment submits no selected resource IDs and does
  not depend on selected-file availability. Source, recipient, current author and
  source-version preflight remain mandatory. Identity/org changes remount the form.
- The confirmed type, consent, request ID and command are frozen for ambiguous
  retries. Creation still grants no care access before recipient acceptance.
  Review and list cards describe care scope, rather than displaying zero selections.
- Frontend validation: 41 focused tests and typecheck passed; all 319 tests across
  48 files and the TypeScript/Vite production build passed. Real Chromium passed
  eight intercepted-Gateway cases: second opinion/shared treatment, draft/send,
  at 1440/375 pixels, with consent, command, reload and viewport checks. An exact
  accessible-name failure was fixed with an explicit label before the passing run.
  These are browser contract checks, not browser-to-live-service acceptance.
- Added scripts/synthetic-shared-care.mjs with a private, validated recovery
  journal and four synthetic consent-labelled referrals. Commands/expiry are
  preserved across interruption; no automatic data reset or expiry extension.
  An outstanding token remains private only until revocation denial is verified.
  Reused Gateway-only identity/session and protected-binary helpers.
- Tooling validation: 26 focused tests passed; the complete tools suite passed
  142 tests with one optional infrastructure test skipped. Communication packaged
  successfully with tests explicitly skipped for that packaging command; no new
  backend regression-suite result is inferred from packaging.
- Migrated the retained isolated synthetic generation: all 41 migrations across
  nine service-owned databases applied, zero pending, and 101 isolation checks
  passed. Communication V4, Clinical V6 and File V4 now run in the native gate,
  not only isolated test schemas. Existing records/files were preserved.
- Native live result: 112 Gateway assertions passed using eight applications,
  isolated PostgreSQL/Redis and private SeaweedFS. Verified pending denial for
  both doctors; accepted history/corrections and exact bytes of both clean PDFs;
  one-time token replay/theft denial; unrelated doctor/admin/receptionist/patient,
  organisation and patient isolation; no author-write/upload or selected-route
  escalation; revocation of a pre-issued token; independent care surviving one
  recipient completion; final termination and immediate expiry denial followed
  by scheduled EXPIRED state. The original clinical record and author's own
  file access remain intact. Synthetic scan status is not production scanning.
- Kafka/Notification were deliberately not started in this synchronous access
  gate. No claim is made for referral notifications or Doctor B creating a new
  appointment/consultation; those remain tracked delivery/final acceptance work.
- Cleanup: browser/Vite and all owned native helpers/apps stopped. Final audit:
  twelve applications DOWN, zero project listeners and zero owned runtime count.
  Shared PostgreSQL 5432 and unrelated processes were not stopped.
- Next task: referral lifecycle notifications through in-app/WebSocket delivery.

### Phase 6F5 - referral lifecycle notifications

Status: COMPLETE for referral lifecycle in-app/WebSocket notifications, including
automated and real React/Gateway/Kafka acceptance. This is not all of Phase 6.

- Added a separate opt-in consumer for the existing referral topic and unchanged
  six lifecycle event contracts. It validates version, lifecycle status, Kafka
  referral key, actor and bounded distinct recipients; rejects extra/private fields.
  Drafts never produce alerts. Sent targets the recipient, accepted/rejected the
  sender, revoked the recipient, completed the other doctor, expired both doctors.
- Notification V4 adds a consumed-event ledger and organisation/referral version
  cursor. Atomic source-position/event-ID claims, cursor advancement and inbox rows
  share one transaction. Duplicate or older/equal versions create no extra alerts;
  rollback permits retry. Completed consumption evidence cannot be mutated/deleted.
  Existing appointment/message notifications and read state are preserved.
- Reuses hash-only rejected Communication event evidence, bounded reason codes and
  Kafka retry for persistence failures. WebSocket delivery remains after commit;
  a missed socket delivery is recovered from the private REST inbox.
- Alerts expose only notification type/referral reference/version/timestamps/read
  state. No patient, consent, reason, summary, selected item or clinical payload.
  Existing live membership, current-user/organisation, CSRF and per-frame session
  gates remain. Opening a notification grants no clinical or referral permission.
- Existing React inbox presents all six update types and routes to the protected
  referral workspace. Live events and reconnect invalidate referral REST queries;
  resource/type shape checks, duplicate merging and context cleanup are preserved.
  No redesign or patient notification scope was silently added.
- Automated verification: 147 backend tests passed and Notification JAR packaged;
  339 frontend tests across 49 files and production build passed; 147 tooling tests
  passed, one optional infrastructure test skipped. First UI assertions were fixed
  to await TanStack Query rendering; no security/production behavior was relaxed.
- Native migration: all 42 service-owned migrations applied, zero pending; 101
  isolation checks passed. Existing retained records/files and command IDs kept.
- Added scripts/synthetic-referral-notifications.mjs: four synthetic referrals,
  three real Chromium sessions, eight apps plus owned Redis/Kafka/PostgreSQL.
  No HTTP/frame mocks or direct domain SQL. Private journal preserves immutable
  commands and separates observed live-frame evidence from interrupted-run REST
  recovery; completion requires live coverage of all six lifecycle types.
- First live run connected all three private subscriptions but timed out waiting
  for the first durable alert. Sanitised logs identified Kafka shutting down on a
  Windows mapped-index retention rename, not a relaxed or missing access check.
  All owned apps/helpers stopped. A separate server-retained.properties with
  log.retention.ms=-1 avoids automatic age deletion for these small synthetic
  demonstrations; the repair preserves the original config and cluster identity
  and does not reset/delete broker data or application records.
  Disk retention is now operator-managed, not a production/Azure retention policy.
- Final live gate passed 103 assertions. All six types were observed over real
  browser WebSockets: nine live alerts plus the first interrupted-run alert
  recovered from REST under its original referral/notification identity. Ten
  durable alerts were unique. Verified foreign-user inbox/socket denial, admin/
  receptionist read denial, organisation-scoped inbox/read denial, persisted read
  state after reload, rendered completed/expired labels and desktop/mobile fit.
  Retry logs had zero referral rejections and zero broker storage/shutdown errors.
- Cleanup: browser/API sessions logged out; Chromium, Vite, all eight started apps,
  owned Redis/Kafka and isolated PostgreSQL stopped. Final audit: all twelve apps
  DOWN, zero project listeners and zero owned runtimes. Shared PostgreSQL 5432
  and unrelated processes retained. Whitespace/script-syntax checks passed.
- Next task: patient appointment notifications through in-app/WebSocket delivery.

### Phase 6A - secure doctor conversations

Status: `COMPLETE` for the implemented API/UI slice and the live messaging
delivery/restart gate (2026-09-19). The full Phase 6 referral/shared-care exit
journey remains pending.

Implemented and verified:

- [x] Added Communication-owned PostgreSQL entities and Flyway migration for
      organisation-scoped threads, active participants, append-only messages,
      read markers, audit events, and transactional outbox events.
- [x] Added database triggers that reject message and communication-audit
      updates or deletes.
- [x] Added retry-safe conversation and message request IDs. Reusing an ID with
      different content returns a conflict instead of duplicating a write.
- [x] Added doctor-only conversation list/read/create, message list/send, and
      read-marker endpoints with cookie JWT, CSRF, active-organisation, live
      membership, and participant checks.
- [x] Added a purpose-specific Organisation Service collaboration directory.
      It returns only active doctors, requires a live doctor membership, and
      requires the path organisation to equal the JWT active organisation.
- [x] Revalidate the sender and recipient memberships before message creation;
      a suspended or removed recipient cannot receive new messages.
- [x] Validate an optional patient-registration mention through Scheduling
      Service using the sender's existing care relationship. The stored API
      response explicitly reports `patientAccessGranted: false`, and no grant
      is created.
- [x] Store audit and privacy-minimised outbox rows in the same transaction as
      conversation/message writes. Kafka payloads contain routing identifiers
      only and exclude message text and patient identifiers.
- [x] Route `/api/v1/conversations` through Gateway and add Communication
      Service Swagger/OpenAPI configuration.
- [x] Replace the doctor mock messages route with a Gateway-backed TanStack
      Query/React Hook Form/Zod workspace, live unread badge, participant
      directory, retry-safe commands, explicit no-access boundary, and
      responsive reuse of the approved Sahha design.
- [x] Lazy-load the 8.22 kB messenger route so the main minified bundle remains
      below the 500 kB warning threshold at 497.24 kB.

Decisions and boundaries:

- Phase 6A supports one direct conversation between two doctors. Group threads,
  attachments, referrals, selected sharing, consent, grants, revocation, and
  expiry remain later Phase 6 slices.
- A patient mention is an opaque registration identifier visible only to thread
  participants. It is never accepted by Clinical or File Service as an access
  credential.
- Conversation enumeration is participant-scoped and unauthorised resource
  access is hidden as `404`; receptionist access is rejected as `403` before
  business logic.
- Message and conversation events use topic
  `sahha.communication.messages.v1`, keyed by conversation ID. Recipient
  notification consumption and WebSocket delivery are Phase 6B.
- The local IntelliJ Communication Service configuration enables its outbox
  publisher against `localhost:9092`; tests keep external publication disabled.

### Phase 6B progress - authenticated real-time message delivery

Current verification (2026-09-19): real browser message/Kafka-notification delivery
passes 48 assertions and fresh-process retained recovery passes 45. Socket-only
reconnect and page reload both recover authoritative REST history, with unrelated
recipient and active-organisation denials. All helpers stop after each run. The
origin, reserved-route, STOMP-CSRF and frontend reconnect repairs pass 113 affected
backend tests, 226 frontend tests/build and 119 tooling tests. This completes the
messaging live/recovery gate, not the remaining broader Phase 6 workflows.

Implemented in the first Phase 6B slice:

- [x] Added an authenticated doctor-only STOMP endpoint at
      `/api/v1/conversations/ws`, with CSRF checked on the STOMP `CONNECT` and
      participant-scoped `/user/queue/messages` subscriptions.
- [x] Added Gateway WebSocket routing for the Communication endpoint.
- [x] Added an after-commit Communication event carrying the message body only
      to the already-authorised conversation participants. The Kafka outbox
      payload remains privacy-minimised and contains routing identifiers only.
- [x] Added the frontend STOMP client with CSRF handshake, reconnect, payload
      validation, and TanStack Query history recovery in the doctor messenger.
- [x] Added a Notification Service consumer for `message.sent.v1` events on
      `sahha.communication.messages.v1`, keyed by conversation ID. Known
      `conversation.created.v1` records are safely ignored.
- [x] Validate the event schema, required routing identifiers, recipient list,
      sender exclusion, duplicate recipients, and Kafka key before projection.
- [x] Persist consumed and rejected Communication event positions so valid
      retries are idempotent and rejected payloads retain only a SHA-256
      fingerprint and safe reason code.
- [x] Generalised the existing notification inbox with a constrained
      `MESSAGE_RECEIVED` / `CONVERSATION` shape. Message alerts contain no body,
      patient identifier, or clinical data; Communication Service remains the
      source for authorised message content.
- [x] Deliver the committed alert through Notification Service's existing
      private WebSocket queue and retain it in PostgreSQL for REST recovery.
- [x] Extend the doctor notification UI so message alerts increment the unread
      badge, use a message icon, become read through the existing endpoint, and
      open `/doctor/messages`.
- [x] Enable the Communication consumer in the shared IntelliJ Notification
      Service local run configuration.

Validation evidence for this slice:

- `mvn -pl communication-service -Dtest=ConversationHttpIntegrationTests test`:
  context and conversation integration test passed after explicit constructor
  injection was added for the new event publisher dependency.
- `mvn -pl communication-service -DskipTests package` and
  `mvn -pl api-gateway -DskipTests package`: package builds passed.
- `npm.cmd run typecheck`: passed.
- `npm.cmd test`: 32/32 files and 97/97 tests passed.
- `mvn -pl notification-service test`: all 37 tests passed, including the V3
  Flyway migration, message decoder/consumer validation, idempotent projection,
  existing appointment regressions, REST inbox, and WebSocket isolation.
- `mvn -pl notification-service -DskipTests package`: passed.
- `npm.cmd run typecheck`: passed after the generic notification contract was
  extended with nullable appointment-only fields.
- `npm.cmd test`: 32/32 files and 98/98 tests passed, including message-alert
  merge, unread count, mark-read, and messenger navigation.
- `npm.cmd run build`: passed; the main chunk remains below the configured
  500 kB warning boundary at 497.81 kB.

Historical slice boundary: browser/Kafka and restart acceptance were then pending;
the 2026-09-19 gate above now verifies them. Referral notifications were subsequently
verified in Phase 6F5 (2026-09-24);
owner-service grant enforcement, decision caching and referral UI progress are
recorded in the later Phase 6 slices below. Redis was deliberately not added to this low-frequency
durable inbox path; PostgreSQL and Kafka already provide the required
persistence and replay behavior.

Validation evidence:

- `mvn -pl communication-service test`: 5/5 tests passed, including Flyway/JPA
  validation against PostgreSQL `communication_test` and the HTTP security,
  CSRF, idempotency, participant-isolation, audit, and outbox integration path.
- `mvn -pl organisation-service test`: 38/38 existing regression tests passed
  before the focused collaboration cases were added; the final focused
  `SchedulingDirectoryHttpIntegrationTests` run passed 1/1 with doctor-only,
  active-organisation, and receptionist-denial assertions.
- `mvn -pl api-gateway -Dtest=GatewaySecurityRoutingIntegrationTests test`:
  22/22 routing and edge-security tests passed, including Communication routing.
- `npm.cmd test`: 32/32 files and 97/97 frontend tests passed; the new REST
  contract tests passed 2/2.
- `npm.cmd run build`: TypeScript and Vite production build passed with a
  separate 8.22 kB Communication chunk and no large-chunk warning.
- Changed backend modules compiled and completed the package lifecycle. Because
  the user's running Gateway and Organisation processes held their executable
  JARs on Windows, the final package verification used
  `-Dspring-boot.repackage.skip=true` rather than stopping those processes.
- At this earlier slice, the live browser/Kafka check was not claimed. The
  2026-09-19 synthetic two-doctor delivery/restart evidence above supersedes that gap.

### Phase 6C - referral and selected-sharing backend foundation

Status: `COMPLETE` for Communication Service ownership, lifecycle, and exact
resource decisions. Clinical/File enforcement, referral notifications, Redis
decision caching, and React integration remain later Phase 6 slices.

Implemented and verified:

- [x] Added Communication-owned `referral_request`, immutable
      `referral_share_item`, and `referral_sharing_grant` persistence through
      Flyway V2. A share item always names one supported resource type and one
      UUID; there is no whole-record grant.
- [x] Added retry-safe referral creation and explicit draft, send, accept,
      reject, active, complete, revoke, and expiry rules with optimistic
      versions. Acceptance records `acceptedAt` and activates one bounded grant
      in the same transaction so no accepted request exposes data without its
      grant.
- [x] Bound referrals to the active organisation and the exact sender and
      recipient membership IDs. Creation and sending revalidate the sender's
      Scheduling care relationship; only the recorded recipient can accept or
      reject, and only the sender can revoke.
- [x] Recorded purpose, consent type, evidence reference, consent time, and an
      absolute access expiry capped at 90 days. Duplicate selected items and
      self-referrals are rejected.
- [x] Added participant-only create/list/read/send/accept/reject/revoke/complete
      endpoints and an exact-resource share-access decision endpoint. Missing
      or unrelated resources are hidden, receptionists are rejected before
      business logic, mutating requests require CSRF, and responses use
      `no-store`.
- [x] Added a scheduled expiry worker. Access decisions also compare the grant
      expiry on every request, so an expired grant is denied immediately even
      before the worker persists its `EXPIRED` state.
- [x] Generalised the append-only Communication audit model for conversations,
      referrals, grants, target resources, allowed decisions, and denied
      decisions. Grant activation, revocation, deactivation, and expiry are
      attributable events.
- [x] Added a destination topic to the transactional outbox and route referral
      events to `sahha.communication.referrals.v1`, keyed by referral ID.
      Payloads contain routing/status metadata only and exclude the patient ID,
      summary, reason, purpose, consent evidence, selected items, and resource
      IDs. Existing configurable message-topic behavior remains intact.
- [x] Routed `/api/v1/referrals` and `/api/v1/sharing` through Gateway and
      documented the endpoints through the existing Communication OpenAPI UI.

Decisions and boundaries:

- Communication Service decides whether the authenticated recipient has an
  active grant for one exact `(patient, resource type, resource ID)` tuple. It
  never returns the clinical or file content.
- The selected IDs are opaque to Communication Service. Clinical and File
  services must next verify that an ID belongs to the claimed patient and must
  call this decision API before returning externally shared content. Until
  those owner checks exist, this milestone exposes no new clinical/file read.
- Referral list responses bulk-load items and grants for the page rather than
  issuing two database queries per referral.
- Redis is intentionally deferred until the owner-service call path exists.
  The source-of-truth database decision is correct now; the next slice may add
  only a short bounded cache with immediate invalidation on accept, revoke,
  completion, and persisted expiry.
- Draft creation creates an audit row but no external notification event.
  Sending and later lifecycle transitions create privacy-minimised outbox
  events; Notification Service consumption is still pending.

Validation evidence:

- `mvn.cmd -pl communication-service test`: 9/9 tests passed. This includes
  Flyway V2 and Hibernate validation against PostgreSQL `communication_test`,
  domain transition tests, existing conversation regressions, retry-safe
  referral creation, CSRF/role/participant isolation, exact selected-resource
  allow/deny, immediate revocation, append-only audit, and privacy-minimised
  outbox assertions.
- `mvn.cmd -pl communication-service package`: the final 9/9 tests passed and
  the executable Communication artifact was packaged successfully.
- `mvn.cmd -pl api-gateway -Dtest=GatewaySecurityRoutingIntegrationTests test`:
  23/23 tests passed, including the new authenticated referral route.
- `mvn.cmd -pl api-gateway -DskipTests package`: executable Gateway packaging
  passed.
- `git diff --check`: passed with no whitespace errors.

Not yet claimed complete: Clinical/File enforcement, Redis decision caching,
referral Kafka consumption and real-time notifications, the React referral
workspace, protected message attachments, and a live two-doctor Phase 6 exit
journey.

Exit criteria:

- [ ] Doctor A sends a message mentioning a patient without granting access.
- [ ] Doctor A shares selected resources with Doctor B.
- [ ] Doctor B sees only those resources after acceptance.
- [ ] Revocation and expiry prevent later access.
- [ ] An unrelated doctor remains denied.

### Phase 6D - resource-owner enforcement and frontend integration audit

Status: `COMPLETE` for the backend/API slice and source-based frontend audit.
This does not complete the Phase 6 live two-doctor exit journey or integrate
the React referral workspace.

Implemented and verified:

- [x] Clinical and File services verify the selected resource's organisation,
      patient registration, and actual author/uploader in their own databases,
      then ask Communication for the authenticated recipient's exact grant.
- [x] Communication binds the grant sender to that actual owner and validates
      live sender/recipient doctor memberships. Clinical additionally supplies
      the original author membership, preventing a replacement membership
      from inheriting an old clinical share.
- [x] Add separate read-only Clinical endpoints for a finalised consultation,
      diagnosis, medication item, or allergy. An item share serialises only
      that item with its effective append-only corrections, not its parent,
      siblings, or the patient's full record. Drafts and non-allergy history
      entries cannot be read through these routes.
- [x] Keep existing author commands and whole-patient reads unchanged; a share
      grants neither write authority nor administrative clinical access.
- [x] Add selected-file metadata, short-lived download issuance and private
      content routes. Tokens remain actor-bound, digest-only in PostgreSQL,
      single-use and expiry-checked; their lifetime cannot exceed the share.
      Content access rechecks sharing even after a token was issued.
- [x] Fail closed on missing, denied, expired or malformed sharing responses
      and Communication outages. Forward only the access cookie and request
      ID to Communication, with bounded HTTP timeouts and `no-store` results.
- [x] Add immutable selected-item Redis caching after live membership and
      PostgreSQL grant/status/expiry checks on every decision. Hashes are
      grant/version scoped; writes atomically apply a maximum five-second TTL,
      bounded by grant expiry. Acceptance, revocation, completion and persisted
      expiry invalidate after commit. Cache loss, failed invalidation or stale
      selection entries cannot override inactive database grants.
- [x] Keep optional Redis out of Communication's health dependency; bounded
      Redis failures fall back to PostgreSQL, never to a stale permission.
- [x] Audit selected Clinical/File successes and denials. Clinical Flyway V5
      supports exact item audit types; File V3 supports shared metadata reads
      and unknown-resource denials without inventing patient/consultation IDs.
      Existing append-only constraints remain enforced.
- [x] Record the visible-route audit and repair priorities in
      `docs/FRONTEND_DATA_AUDIT.md`, distinguishing real API pages from demo
      providers, hardcoded components, local-only commands, and deferred
      modules. No frontend source or approved visual design was changed.

API contract for the next frontend slice (browser access remains via Gateway):

| Method / path | Contract |
| --- | --- |
| `GET /api/v1/sharing/access-decisions` | Required patient registration, resource type/ID and `resourceOwnerUserId`; optional `resourceOwnerMembershipId`. Returns a decision only, never content. Owner services supply ownership from their databases. The existing POST now requires the same owner user field and retains CSRF protection. |
| `GET /api/v1/clinical/shared/{patientRegistrationId}/{resourceType}/{resourceId}` | Exact `CONSULTATION`, `DIAGNOSIS`, `MEDICATION`, or `ALLERGY`; one corresponding response field plus grant validity, no blanket patient permission. |
| `GET /api/v1/files/shared/{patientRegistrationId}/{fileId}` | Safe metadata for the exact shared `MEDICAL_DOCUMENT`; no storage key or permanent URL. |
| `POST /api/v1/files/shared/{patientRegistrationId}/{fileId}/download-grants` | CSRF-protected, actor-bound token issuance capped to share expiry. |
| `GET /api/v1/files/shared/{patientRegistrationId}/{fileId}/content` | Requires the current access cookie, `X-Download-Token`, and a fresh successful sharing decision; consumes the token once. |

Validation evidence, 2026-09-08:

- `mvn.cmd -pl clinical-service,communication-service,file-service,api-gateway
  "-Dsahha.test.redis.port=16379" test`: all four modules passed. Gateway
  35/35, Clinical 23/23, Communication 16/16, and File 32 passed with one
  opt-in live SeaweedFS test skipped (107 tests total, 106 passed, zero
  failures/errors). File HTTP tests exercise private bytes using the isolated
  test storage implementation; a new live SeaweedFS run is not claimed.
- PostgreSQL integration tests cover exact selected-only responses, effective
  corrections, wrong patient/organisation/owner/membership, draft and role
  denial, grant acceptance/revocation/completion/clock expiry, token theft,
  replay, post-issuance revocation, scan availability, CSRF, and dependency
  failure. Test-only migrations reached Clinical V5, Communication V2 and File
  V3; no development database migration or service restart was performed.
- Typed HTTP client tests in each owner service verify the Communication GET
  contract, actual owner identifiers, cookie/request-ID forwarding, denied,
  expired and malformed responses, and dependency errors.
- The live Redis selection-cache test passed against a temporary isolated
  native Memurai instance on `127.0.0.1:16379`, with TTL, exact cache hit,
  expiry and after-commit eviction assertions. The normal Windows service on
  6379 was stopped and could not be started with the current OS rights;
  validation did not change its configuration or flush user Redis data.
  The temporary instance was shut down without persistence after validation;
  its ignored configuration/logs remain under
  `infrastructure/.state/phase6d-validation` for traceability.
- `mvn.cmd -pl clinical-service,communication-service,file-service,api-gateway
  -DskipTests package`: all four executable service artifacts packaged.
- Final `mvn.cmd -pl communication-service "-Dsahha.test.redis.port=16379"
  package`: 16/16 tests passed and the executable artifact was repackaged after
  the optional-cache health configuration was added.
- `npm.cmd test -- --maxWorkers=1`: 32/32 files, 98/98 tests passed. The first
  default-worker run alongside the backend tests had four timing/loading
  failures; all disappeared on this full single-worker rerun without changing
  frontend source, assertions or timeout values.
- `npm.cmd run build`: TypeScript and Vite production build passed; main
  chunk 497.81 kB. `git diff --check`: passed.

Important remaining boundaries:

- Communication stores opaque selected IDs; a decision alone is not evidence
  that a caller owns a resource. Content must always come from the owner
  service, which verifies the resource and actual sender. No re-sharing chain
  or whole-patient grant is introduced.
- The frontend audit found a P0 account-switch cache risk: auth transitions
  do not clear the shared query cache and some recipient queries are keyed
  only by organisation. This is a code-supported finding, not a reproduced
  live disclosure. The frontend repair gate below subsequently resolved it
  with per-context clients, request generation guards and regression tests.
- Referral notifications, React referral selection/acceptance/revocation,
  protected message attachments, and live two-doctor/browser/Kafka verification
  remain pending. Earlier Phase 6C deferral notes describe that slice's
  historical boundary; Clinical/File enforcement and caching are now delivered
  by Phase 6D.

### Frontend repair gate before Phase 6E

Status: `VERIFIED` for the implemented repair slice (2026-09-09); approved design
and prior service work retained. Pending backend features remain listed below.

- [x] Replace the global query client at identity, organisation and permission
      boundaries; abort/ignore old JSON, CSRF and private-file requests. Reset
      sensitive component state and guard late login/refresh/restoration.
- [x] Unmount demo/workflow providers from active routes. Replace hardcoded
      dashboards, identities, patient/colleague discovery, check-in and device
      sessions with scoped REST queries; remove fake badges and deferred actions.
- [x] Add caller-only Auth profile updates and live-active-admin Organisation
      profile updates with version checks, validation, CSRF and audit/outbox.
      Readback, stale version, invalid input, wrong role, wrong organisation and
      suspended membership checks pass against isolated PostgreSQL test data.
- [x] Wire profile forms to persisted responses; preserve form and old identity
      on errors. Eight new component regressions pass, in addition to the earlier
      complete 106-test frontend suite.
- [x] Reuse the private notification inbox for active organisation members;
      administrative recipients receive no doctor-route navigation by implication.
- [x] Production build and all 114 frontend tests pass. Twenty headless Chrome
      browser checks pass over ten routes at 1440 and 375 px, including profile
      PUT/CSRF/version/readback, no unexpected API requests, no page exceptions
      and no horizontal overflow. Representative screenshots inspected. These
      intercepted checks do not replace live Gateway/Kafka acceptance.

Boundaries: doctor patient discovery is appointment-linked and date-windowed,
not an unrestricted administrative patient directory. Patient notification
projection/authorisation and central Audit queries remain Phase 7 work, visibly
unavailable rather than represented by mock data. Referral UI remains Phase 6E.

Validation: Gateway 35/35; Auth 119/119 passed with isolated test
Redis on 16379; Organisation 40/40. Initial new test fixture failures (two-part
synthetic JWT and clearing an unflushed test persistence context) were corrected;
production access controls were not relaxed. No development database migration
or public service restart was performed. Auth, Organisation and Gateway executable
JARs packaged successfully; frontend main chunk is 204.32 kB.

### Phase 6E — referral workspace

Status: `IN PROGRESS` (2026-09-09).

- [x] Verify participant-scoped, paginated inbox/detail, direction filters,
      current server versions, send/accept/reject/revoke/complete confirmations,
      mandatory decision reasons, conflict recovery and expiry-disabled actions.
- [x] Add sender creation from owned finalised Clinical/File selections with
      explicit purpose, consent evidence and expiry; no generic clinical orders.
      Verified 2026-09-10: paginated minimal source discovery is constrained to
      the active organisation, author and original live doctor membership;
      author-owned Clinical/File APIs supply explicit selections from one finalised
      consultation. Draft/send confirmation, bounded consent/expiry validation,
      first-attempt revalidation and duplicate-safe retries are integrated.
- [x] Add exact selected-content previews and protected files after acceptance;
      clear previews on denial, revocation, expiry and identity/context change.
      Verified API/component integration and synthetic browser contracts on
      2026-09-14; the full live journey remains a separate exit gate below.
- [ ] Complete live two-doctor Gateway/Kafka acceptance including unrelated-user
      denials. The first inbox slice does not claim the complete Phase 6 exit.

No whole-patient Clinical query or arbitrary file link is introduced by the
inbox. Referral summary and selected identifiers are the existing participant
DTO; metadata is not itself proof of access to selected clinical resources.

First-slice evidence (2026-09-09/10): typed Gateway-only REST adapter plus eleven
referral API/component tests covering commands, confirmations, stale-version
recovery, role/state/expiry restrictions, empty data and denied detail. The
existing Communication suite passes 16/16 including PostgreSQL sharing lifecycle
and isolated Redis checks. Browser checks exercise the real React routes with
intercepted synthetic Gateway responses, acceptance/CSRF/version and fresh
readback, and the legacy `/doctor/orders` alias. At that first-slice checkpoint,
sender creation and selected-content access were unavailable, not mocked.

Frontend build after the inbox and drawer fixes: main chunk 267.39 kB, lazy
referral chunk 8.03 kB. Auth/Organisation/Gateway executable JAR packaging passes.

Sender-creation evidence (2026-09-10):

- `npm.cmd test -- --maxWorkers=1`: 144/144 tests across 38 files. Explicit
  selections start empty; no clinical summary or consent basis is inferred.
  Whole-consultation sharing has a warning and excludes files; individual
  diagnoses, medications, allergies and stored/clean/available owned files are
  independently selectable. Review displays the exact metadata and selections.
- `mvn.cmd -pl clinical-service test`: 32/32; Communication with the isolated
  Redis test port: 19/19; Gateway: 36/36. Tests use owned PostgreSQL test schemas,
  mocked JWT/upstream authority boundaries and loopback Redis, not production
  records. Coverage includes source ownership/membership, per-resource access
  audit, denied roles, upstream outages, exact routing, invalid metadata/CSRF,
  creation readback/idempotency and existing grant revocation/expiry rules.
- Fixed an existing backend draft-privacy defect: recipient detail and both
  inbox queries now require a non-null sent timestamp. Unsent and withdrawn
  unsent drafts remain sender-only; withdrawing one creates no recipient event.
- `npm.cmd run build` and Clinical/Communication executable JAR packaging pass.
  Main JS is 204.73 kB and lazy referral JS 21.63 kB, with shared schema code.
- `node scripts/frontend-repair-check.mjs`: 28/28 intercepted Gateway browser
  checks at 1440/375 px, including draft/send creation with exact selected IDs,
  CSRF, fresh referral readback, full-viewport drawers and no horizontal overflow.
  Synthetic screenshots/report: `%TEMP%\sahha-frontend-repair-check`.
- A failed POST retains its frozen body and request UUID for retries within
  the open form; no clinical form data is written to browser storage. Closing
  or reloading clears unsaved data, and an uncertain result warns the user to
  check drafts/sent referrals before creating another request.
- Communication continues to store opaque resource selections. Clinical/File
  remain authoritative for actual ownership and grant enforcement at protected
  read time; browser preflight is not a replacement for backend authorisation.
  Recipient previews and the live two-doctor/Gateway/Kafka exit journey were
  unchecked at this checkpoint. See the subsequent 2026-09-14 evidence below;
  no claim of full Phase 6 completion is made.

Recipient preview verification (2026-09-14):

- Added typed Gateway-only selected Clinical and File adapters and a read-only
  preview using the existing referral drawer. Only the active, unexpired named
  recipient can open an explicitly selected item; metadata never grants access.
- Clinical responses must match patient/type/resource and contain only the
  selected content; whole selected consultations must be finalised and in the
  active organisation. They display attributable corrections, not edit controls.
  No whole-patient history, owner workspace or automatic file-list query is made.
- File metadata, short-lived one-use download grants and bytes use the existing
  protected File endpoints. A returned download path must match the constructed
  selected-resource path; the token is a header, never a URL/storage value.
- Selected payloads stay in component memory, not shared query caches or browser
  storage. Five-second protected rechecks, authoritative detail recovery and
  expiry remove visible data on denial; identity/organisation/referral/selection
  changes dispose the preview. Late reads/downloads are discarded, not described
  as cancelled HTTP requests. Browser object URLs are revoked on cleanup.
  Downloaded copies cannot be recalled by later revocation.
- Full backend regression includes existing selected-resource owner, membership,
  role, grant, consent, revocation, expiry and file-token integration tests. New
  frontend tests cover selection boundaries, malformed grants/responses, lifecycle
  races, read-only corrections and clearing an open preview on denied detail.
  A live two-doctor Gateway/Kafka journey remains a separate unchecked exit gate.
- `npm.cmd test -- --maxWorkers=1`: all 216 tests across 43 files pass, including
  35 new selected-preview/adapter/referral-recovery cases. TypeScript and Vite
  production build pass; main JS remains 206.21 kB, lazy referral JS is 31.00 kB.
- `node frontend/scripts/frontend-repair-check.mjs`: all 32 intercepted-Gateway
  browser scenarios pass at 1440/375 px, including selected diagnosis reads,
  exact file-token headers, a download event, protected-read denial/retry and
  clearing on completion. Drawer bounds/no-overflow assertions pass; screenshots
  and report are under `%TEMP%/sahha-frontend-repair-check`.
- The owned Vite process was stopped in `finally`, the browser closed, and all
  twelve application ports plus Redis/Kafka/storage/frontend ports are clear.
  Shared PostgreSQL remains running for unrelated databases. No data was reset.

## 10. Phase 7 — Patient portal, audit, and hardening

Status: `IN PROGRESS` — patient notifications verified; whole-app hardening remains open.

Goal: complete the limited patient experience and harden the whole platform.

Tasks:

- [x] Integrate patient registration/login through the real Gateway/Auth APIs.
- [x] Integrate patient profile, doctor search and appointment request/history/
      status through real APIs; historical Phase 4 live evidence and current
      frontend regressions are recorded.
- [x] Integrate patient in-app/WebSocket appointment notifications.
  - [x] Patient appointment projection, transactional deduplication/version checks,
        scoped read state and immutable snapshots verified in PostgreSQL tests.
  - [x] Patient authentication boundary and own-registration REST/WebSocket
        access; staff denial, CSRF, session/ownership revocation and privacy tests pass.
  - [x] Real Gateway/Kafka browser reconnect/read-recovery acceptance passes:
        49 assertions, five retained live deliveries and one offline REST recovery,
        privacy/CSRF denials, read/reload/mark-all and desktop/mobile checks.
  - [x] Fix soft-shell notification click interception; four real-Chromium layout
        cases pass after reproducing the two failing desktop/mobile patient cases.
- [ ] Verify the complete patient journey in the final full-application gate.
- [ ] Decide which finalised prescriptions/documents are patient-visible in V1.
- [ ] Deferred (user decision 2026-09-20): central append-only audit ingestion,
      history and authorised queries. Preserve existing per-service audit records.
- [ ] Add idempotency, retry, dead-letter, and replay procedures for consumers.
- [ ] Add structured logs, metrics, traces/request correlation, and health
      dashboards without sensitive data.
- [ ] Add rate limits for login, search, downloads, messages, and invitations.
- [ ] Add content-security policy and frontend security headers.
- [ ] Add dependency, deployable-artifact, secret, and upload security checks.
- [ ] Review retention, synthetic-data reset, backups, and recovery procedures.
- [ ] Perform an OWASP-focused review of authentication, authorisation,
      injection, CSRF, XSS, SSRF, file upload, and sensitive logging.
- [ ] Perform accessibility and responsive checks for active V1 routes.

Exit criteria:

- [ ] The limited patient portal works through real APIs.
- [ ] Existing service-local audit records cover sensitive success and denial
      cases for the delivered workflows; central audit history is deferred.
- [ ] No secrets, tokens, patient payloads, or clinical notes appear in logs or
      browser telemetry.
- [ ] Security, accessibility, and recovery checks have recorded evidence.

## 11. Phase 8 — End-to-end delivery and internship demonstration

Status: `IN PROGRESS`

Goal: prove the complete workflow reliably in a reproducible environment.

Tasks:

- [ ] Automate the full 29-step internship journey with Playwright/API support.
- [ ] Verify/fix original booking retry after rescheduling: Scheduling currently
      compares the request against mutable startsAt rather than the original
      booking snapshot. Rejection is safe but not fully idempotent; known-ID
      recovery uses GET. Resolve before declaring full-app cloud readiness.
- [ ] Add negative journeys for receptionist clinical access, unrelated doctor
      access, expired/revoked sharing, stale appointment updates, and invalid
      file access.
- [ ] Run unit, repository, service integration, contract, Kafka, WebSocket,
      frontend component, and browser tests in CI.
- [ ] After VM preparation, add Azure DevOps Pipelines connected to the existing
      GitHub source for build, test, security scans, frontend/JAR artifacts,
      approved Azure deployment and post-deployment checks without Docker.
- [ ] Pin reproducible dependency and Azure runtime versions.
- [ ] Create a deterministic synthetic demonstration dataset and reset process.
- [ ] Document architecture, API usage, security decisions, local deployment,
      testing, and the demonstration script.
- [ ] Prepare the internship report evidence: requirements traceability,
      diagrams, tests, screenshots, limitations, and future work.
- [x] Prepare French and English report drafts with exactly 30 PDF pages each,
      ten translated diagrams and editable Markdown/Word sources; revise the journal into
      English for 15/07/2026-15/09/2026, with 45 dated weekday entries across six
      PDF pages. Verified 2026-10-12 by structural/layout and date-coverage checks
      and rendered review. Filled user-supplied company/contact details, student
      ID and 4SAE level in the journal and PDF/Word report. Confirmed professional
      supervisor Zouaii Tarek and assigned the supplied email/phone to him.
      Filled student Mohamed Fares Jebali and class 4SAE2. Academic supervisor,
      final academic approval and complete release acceptance remain open;
      the broader evidence task is not complete.
- [ ] Verify the chosen non-Docker Azure hosting, private service connectivity,
      secrets, data/storage/event dependencies, health checks and deployment
      rollback. Cloud resources/costs require an explicit deployment decision.

Exit criteria:

- [ ] A clean machine can run the documented setup and demonstration.
- [ ] The full positive workflow and principal denial cases pass.
- [ ] CI is green and produces deployable frontend/backend artifacts.
- [ ] Known limitations and deferred modules are clearly documented.

## 12. Testing strategy applied in every phase

| Layer | Required focus |
| --- | --- |
| Unit | State machines, permission decisions, duplicate scoring, slot calculation, correction rules |
| Repository | Organisation scoping, unique constraints, optimistic locking, Flyway migrations |
| Service integration | Native PostgreSQL, Kafka, Redis, and SeaweedFS with isolated test databases/schemas and namespaced state; no Docker requirement |
| Security integration | Role, active organisation, ownership, care relationship, sharing grant, denied-field serialization |
| Contract | OpenAPI/DTO compatibility between frontend and gateway APIs |
| Event | Outbox publication, idempotent consumers, duplicate/out-of-order events, dead-letter handling |
| WebSocket | Authentication, user isolation, reconnect, REST recovery |
| Frontend | Forms, validation, loading/empty/error/stale states, route UX |
| Browser | Complete role journeys at phone, tablet, and desktop widths |

## 13. Decision log

| Date | Decision | Reason |
| --- | --- | --- |
| 2026-07-25 | Internship V1 is the active scope. | Reliability and security of the complete workflow matter more than feature count. |
| 2026-07-25 | Reuse the frontend in `C:\Users\LENOVO\Desktop\codex`. | It already provides the approved visual system, role portals, mock workflows, and partial integration layer. |
| 2026-07-25 | Existing frontend extras do not expand V1 scope. | The Aegis prototype is broader than the internship requirements. |
| 2026-07-25 | Build vertical slices, not isolated services to apparent completion. | Each milestone must be demonstrable through the React application and tested across boundaries. |
| 2026-07-25 | Keep basic prescriptions in Clinical Service. | A separate prescription service is deferred until advanced medication workflows exist. |
| 2026-07-25 | Use a dedicated append-only Audit Service for the unified audit view. | Sensitive activity originates in every service and the frontend already expects an audit endpoint. |
| 2026-07-25 | Use one local PostgreSQL server with separate service-owned databases and credentials. | This preserves ownership while keeping internship development manageable. |
| 2026-07-25 | Use transactional outbox and idempotent Kafka consumers. | Core events must not diverge from committed domain state. |
| 2026-07-25 | Keep authentication cookies inaccessible to JavaScript. | The frontend already uses credentialed requests and health data requires a safer browser session model. |
| 2026-07-25 | Use one root Maven parent/aggregator with flat service directories. | It centralises versions and enables one reactor build while keeping every service independently deployable. |
| 2026-07-25 | Migrate the frontend byte-for-byte before rebranding or scope trimming. | A verified baseline makes later visual or behavioural regressions attributable. |
| 2026-07-25 | Temporarily exclude database auto-configuration only in empty scaffold context tests. | PostgreSQL/Testcontainers are not configured yet; real database tests are mandatory when domain persistence begins. |
| 2026-07-25 | Use a pragmatic layered package structure inside domain services. | Explicit HTTP, DTO, persistence, business, security, client, event, and outbox boundaries are understandable for the internship and prevent premature shared abstractions. |
| 2026-07-25 | Keep new domain services lean and executable until their vertical slice begins. | Adding database, Kafka, or security dependencies before their infrastructure and rules exist would make empty services fail locally without proving business behavior. |
| 2026-07-25 | Use shared IntelliJ Spring Boot configurations backed by the root Maven reactor. | Every application remains visible and reproducibly runnable with the intended local profile; generated temporary configurations are redundant. |
| 2026-07-25 | Use one local PostgreSQL server with a separate database and restricted login owner for each stateful service. | This preserves microservice data ownership and prevents cross-service database access while remaining manageable for internship development. |
| 2026-07-25 | Keep generated local database credentials in `.env.database.local`. | The file is ignored by Git, gives later datasource configuration one local source, and prevents credentials from entering committed configuration. |
| 2026-07-25 | Use `UserSession.id` as the refresh-token family identifier. | One persistent aggregate then owns device/session lifetime, token rotation lineage, compromise, and per-device revocation without duplicating a separate family concept. |
| 2026-07-25 | Cache only a minimal versioned session projection in Redis while keeping PostgreSQL authoritative. | Redis accelerates session checks, but clearing it or losing it cannot erase session, token, or revocation state. |
| 2026-07-25 | Use a dedicated restricted `sahha_auth_test` database while local Docker/Testcontainers are unavailable. | Automated Flyway clean/rebuild tests must never target the development `sahha_auth` database; container-backed PostgreSQL can replace this fallback in CI. |
| 2026-07-25 | Use Flyway as schema authority and Hibernate `ddl-auto=validate`. | Database changes remain explicit, reviewable, reproducible, and protected from silent ORM schema mutation. |
| 2026-07-26 | Store only the global `PLATFORM_ADMIN` role in Auth Service and keep organisation roles in Organisation Service. | Platform administration is identity-wide, while organisation authority must remain scoped to a validated membership and active organisation. |
| 2026-07-26 | Enforce refresh-token family ownership with composite session/user and self-lineage foreign keys plus a partial unique active-token index. | The database rejects cross-user/cross-family tokens and prevents two unused, unrevoked tokens from being authoritative for one session even under concurrent writes. |
| 2026-07-26 | Use configurable BCrypt with cost 12 by default and a 12–128 character password boundary without arbitrary composition rules. | BCrypt protects stored credentials while the policy supports long passphrases; tests use cost 4 only to keep the suite fast. |
| 2026-07-26 | Generate 256-bit verification/reset secrets and persist only their lowercase SHA-256 hashes. | A database disclosure cannot directly reveal usable bearer tokens; the raw value exists only in the issuance result needed for later delivery. |
| 2026-07-26 | Group Auth use cases into `useraccountservice`, `verificationtokenservice`, and `emailservice`. | Entity/responsibility grouping keeps a growing service layer navigable while preserving separate controller, DTO, repository, exception, and configuration boundaries. |
| 2026-07-26 | Use Brevo through a provider-independent Spring Mail adapter. | Brevo fits the internship's low-volume real transactional-email needs, while standard SMTP properties allow the provider to change without rewriting account workflows. |
| 2026-07-26 | Queue authentication email in memory after the account/token transaction and retain a resend path. | Raw bearer tokens remain unpersisted and API timing does not wait on SMTP; durable Notification/outbox delivery will replace this transitional adapter without placing a raw token in an outbox. |
| 2026-07-26 | Return the same `202 Accepted` body for public resend and password-reset requests and enforce a two-minute per-account token cooldown. | The API does not disclose account existence and repeated requests cannot continuously replace active bearer tokens or flood one known account. |
| 2026-07-27 | Commit refresh-token replay compromise before returning a generic rejection. | Throwing the denial must not roll back the family revocation; PostgreSQL remains authoritative and the caller learns no token-state detail. |
| 2026-07-27 | Cap active Redis session decisions at 30 seconds and retain revocation tombstones until absolute session expiry. | A failed invalidation can permit only a short stale-active window, while version-aware tombstones prevent an older active write from restoring revoked state. |
| 2026-07-28 | Use short-lived RS256 access JWTs and rotating opaque refresh credentials in scoped HttpOnly cookies, with SPA CSRF protection. | The browser does not expose bearer credentials to JavaScript, downstream validators receive signed minimal claims, and cookie-authenticated state changes resist cross-site requests. |
| 2026-07-28 | Use native Memurai for Windows development and keep PostgreSQL authoritative. | It provides the Redis protocol at `localhost:6379` without Docker Desktop/WSL RAM overhead, while cache loss never loses the session record. |
| 2026-07-29 | Hash client addresses in Auth throttling keys and use a bounded local fallback when Redis is unavailable. | Redis provides shared short-lived counters without storing a readable address; the fallback preserves single-instance protection without making the disposable cache an authentication authority. |
| 2026-07-29 | Persist Auth security activity and its Kafka intent in the same PostgreSQL transaction. | Append-only events remain locally auditable and the acknowledged, retryable outbox prevents committed authentication changes from silently losing their audit event. |
| 2026-07-30 | Restore the frontend from a validated access cookie before considering refresh, and serialise real refresh through a browser-wide Web Lock. | Page reloads no longer create token history; simultaneous tabs cannot present the same rotating refresh credential, and a waiting tab reuses cookies renewed by the lock holder. |
| 2026-07-30 | Purge refresh-token lineage only after absolute session expiry plus seven-day retention and preserve the session row. | Expired secret hashes no longer grow indefinitely, replay detection remains available throughout the useful window, and append-only security-event foreign keys keep their audit anchor. |
| 2026-07-30 | Keep any future platform approval authority separate from organisation staff administration. | If the deferred registration/review workflow is added, only the Platform Administrator approves it, while the Organisation Administrator remains scoped to staff and departments; direct platform creation supersedes approval for the current slice. |
| 2026-07-30 | Use direct Platform Administrator organisation creation for the current internship slice. | It delivers the first controlled organisation workflow now; applicant registration, regulatory documents, authenticity checks, and approve/reject processing remain an explicitly deferred production workflow. |
| 2026-07-30 | Require an explicit CSRF cookie/header match for unsafe cookie-bearer requests in resource services. | Spring Security's Resource Server defaults exempt bearer-token requests from CSRF because header bearers are normally not ambient credentials; Sahha's bearer is an ambient cookie and therefore needs additional double-submit enforcement. |
| 2026-08-05 | Separate global stable patient identity from organisation-owned registration and contact data. | Exact identity matching can link one person safely while each organisation keeps an isolated medical-record number and local administrative projection. |
| 2026-08-05 | Persist only a type/country-scoped HMAC fingerprint and last-four mask for national IDs and passports. | Exact matching remains deterministic without storing or returning the submitted raw strong identifier. |
| 2026-08-05 | Revalidate receptionist/administrator membership live through Organisation Service for every Patient API use case. | Signed organisation claims provide coarse policy, while suspension and role changes must take effect from the authoritative membership owner. |
| 2026-08-05 | Store one full-replacement availability aggregate per organisation and doctor, protected by an optimistic version. | The schedule, breaks, and time off form one consistency boundary; stale browser edits must conflict instead of silently replacing newer rules. |
| 2026-08-05 | Calculate availability slots from persisted rules instead of storing empty slot rows. | Rules are authoritative, deterministic generation avoids unbounded slot data, and appointment occupancy can be subtracted when the appointment slice is added. |
| 2026-08-05 | Revalidate Scheduling requesters through Organisation Service while retaining only external membership/user identifiers in Scheduling. | Membership status and roles remain authoritative in their owning service without cross-service database access or trusting stale token claims alone. |
| 2026-08-05 | Make PostgreSQL's half-open time-range exclusion constraint the final double-booking authority. | Application pre-checks improve errors but cannot close a race between concurrent booking transactions; Redis is not an integrity boundary. |
| 2026-08-05 | Require a client-generated booking request UUID and return the original result for an identical retry. | Network retries must not create duplicate appointments, while reuse for different patient/doctor/time details remains a safe conflict. |
| 2026-08-05 | Validate booking actors, doctors, and patients live through their owning services and persist only minimum appointment references/snapshots. | A stale availability row must not schedule a suspended doctor, and Scheduling must not copy the full patient or staff directory. |
| 2026-08-05 | Limit the first booking command to receptionists and Organisation Administrators. | Existing Patient administrative access supports these actors safely; doctor and patient booking require narrower purpose-built patient-reference contracts before they can be enabled. |
| 2026-08-14 | Require a measured Phase 4 acceptance gate before beginning Phase 5. | The complete scheduling workflow must be exercised live and documented with Gateway response timing, Kafka/Redis state, PostgreSQL query evidence, security denials, and targeted frontend consistency work before clinical scope increases risk. |
| 2026-08-14 | Treat response-time values as provisional percentile-based Sahha engineering budgets, not universal healthcare standards. | Browser guidance provides useful user-experience thresholds, but backend, database, cache, and event targets depend on workload and environment and must be replaced or confirmed by measured live evidence before optimisation. |
| 2026-08-29 | Use SeaweedFS's private S3-compatible gateway for local medical-file bytes and keep all browser transfer through Gateway and File Service. | It provides native Windows development without Docker Desktop while preserving the provider-neutral private-object-storage boundary; SeaweedFS addresses and credentials never become browser contracts. |
| 2026-08-29 | Permit attachments on an owned draft or finalised consultation as append-only File Service resources. | Adding a separate attachment does not overwrite the signed Clinical aggregate; ownership is still revalidated live and the attachment remains unavailable until its scan state is clean. |
| 2026-09-03 | Deliver direct-message WebSocket payloads only after the Communication transaction commits and only to active conversation participants. | The browser gets messenger-style low-latency delivery without exposing uncommitted messages; REST remains the recovery source and Kafka remains privacy-minimised for backend consumers. |
| 2026-09-04 | Persist message alerts as minimal conversation-routing notifications and keep message content in Communication Service. | Notification Service can recover unread alerts without copying clinical conversation text; the authorised messenger REST API remains the source of message content. |
| 2026-08-29 | Expose synthetic file scan decisions only when an explicit local-development flag is enabled. | The internship can demonstrate clean/rejected lifecycles without misrepresenting a mock decision as production malware scanning; the controller is absent under the production default. |
| 2026-09-01 | Run the local SeaweedFS filer on port `18888` while retaining its S3 gateway on `8333`. | Spring Cloud Config owns `8888`; assigning an explicit filer port lets both required local dependencies run without weakening either service boundary. |
| 2026-09-11 | Require an uncached Auth-owned session/account decision after local JWT validation at Gateway and resource services. | Redis publication can fail; a stale positive projection must not extend protected access. This supersedes the earlier bounded stale-active authorization window, but retains Redis as a technical projection. Auth outages fail closed using the current safe 401 contract. |
| 2026-09-11 | Share only technical session-client/decoder/transport code in a non-deployable Maven library. | All eight clients need the same bounded, credential-isolated protocol without sharing domain models or databases; resource authorization remains local to each service. |
| 2026-09-12 | Treat the frontend default role as a landing-page preference, not the full workspace authority. | Derive UI capabilities from every explicit role in the active organisation plus global platform roles. Workspace navigation neither changes backend roles nor grants clinical access; doctor appointment observers retain only their own rows while the administrative cache stays intact. |
| 2026-09-12 | Keep backend permission names/bundles service-owned and share only immutable claim-conversion mechanics. | Operation permissions are derived from the correct global or active-organisation role scope, never client permission claims. Fixed V1 bundles need no new database or editor; live membership/resource/consent checks remain authoritative. |

## 14. Risks and controls

| Risk | Control |
| --- | --- |
| Too many microservices for an internship | Deliver in vertical slices, standardise service templates, and defer non-core modules. |
| Frontend drives accidental scope expansion | Keep a V1 route/feature matrix and hide deferred modules. |
| Receptionist receives clinical fields | Separate DTOs and add serialization/security tests. |
| Cross-organisation data leakage | Active-context validation plus organisation-scoped repositories and negative integration tests. |
| Double booking | Database constraints, transactional checks, and optimistic locking; not Redis alone. |
| Kafka/database inconsistency | Transactional outbox and idempotent consumers. |
| Stale sharing permission after revocation | Authoritative grant decision with short cache and invalidation. |
| Silent clinical record changes | Finalisation lock and append-only corrections. |
| Public or guessable medical files | Private object storage and short-lived authorised access. |
| Dependency/version mismatch | Verify the Java/Spring compatibility matrix in Phase 1 before expanding modules. |
| Sensitive data in logs/events | Minimal event schemas, structured redaction rules, and automated checks. |

## 15. Plan update template

Use this checklist after every task:

1. Update the phase and task status.
2. Record files/components/services changed.
3. Record migrations, API, event, permission, or architecture decisions.
4. Record commands/tests run and their results.
5. Record blockers or unverified behavior.
6. Set exactly one current next task.
7. Add a dated change-log entry below.

## 16. Change log

### 2026-11-05 - Complete the GitHub repository About details

- Used the user-authenticated Brave connection to save the prepared project
  description, live HTTPS application URL and eight technology/product topics.
- Independently verified the exact description, homepage and complete topic
  set through GitHub's repository metadata API; the About panel displays them.
- The README, architecture diagram and bilingual demonstration videos remain
  published on feature/organisation-service. This operation changes repository
  presentation metadata and its tracker; no VM release is activated.
- Next: manually deploy the latest branch with deployToDemo=true and verify the
  newly signed-in patient onboarding view.

### 2026-11-05 - Publish the project overview and bilingual demonstration

- Reworked the root README around the clinic problem, five user roles, the
  patient journey, a service architecture diagram, security boundaries and
  native setup commands.
- Added the finished four-minute English and French presentation videos,
  a genuine application preview, and a chapter guide under docs/DEMO.md.
- Verified both media SHA-256 values against the original exports, their
  240-second H.264/1080p/25-fps metadata and the uploaded Git blob identities.
- Verified the rendered GitHub README and preview. Direct MP4 download links
  avoid GitHub's large-binary file-viewer limit.
- Documentation/media publication preserves the existing onboarding fix and
  does not activate a VM release. No account or private configuration is added.
- Repository About description is prepared; its settings editor requires
  browser sign-in because the connected tool has no administration mutation.
- Next: complete the About edit when GitHub browser sign-in is available, then
  run the latest branch through the existing manual Azure deployment and check
  the new-patient view.

### 2026-11-05 - Confirm Auth mail setup and prepare new-patient onboarding release

- Confirmed the user's successful MAIL_INSTALLED_AUTH_READY receipt, SMTP
  TLS/login, Auth-only restart/readiness and accepted verification resend.
  Public Auth CSRF independently returned 200. No private address or token was
  copied into project evidence.
- Traced the reported message to the precise missing patient-account-link
  contract. Added a narrow GET-list adapter and clear clinic-registration
  guidance; explicit linking and protected resource checks are unchanged.
- Twenty-seven focused frontend tests and the production build passed.
- Published six intended paths in commit 7c37fc92044a214820f09cda0807caaed51dcd50
  to the existing deployment branch with a checked, non-forced ref update.
- Actual Azure activation and live patient acceptance remain pending. The
  agent's Azure browser requires sign-in; provided the manual pipeline options.
- Next: activate this commit through the existing manual Azure pipeline with
  deployToDemo=true and verify a fresh patient's overview after activation.

### 2026-11-05 - Diagnose public signup and prepare private SMTP recovery

- Verified the public registration page, fresh CSRF, 400 field validation and
  one synthetic 202 signup; recorded no proof of actual email delivery.
- Found populated local Brevo settings, while prior cloud SMTP was absent.
  Direct agent SSH is blocked, so prepared a user-launched fixed-VM operator.
- Added SMTP TLS/login preflight, Auth-only mail settings, atomic restoration,
  matching companion pins and retention through later runtime verification.
- Added a prompted, single-request verification resend for already-pending
  accounts; no signup repetition, credential output or verification bypass.
- 96 Python checks ran with one Linux-only skip; five Node checks and syntax
  validation passed. Live installation and inbox/sign-in checks are pending.
- Next: run the constrained installer from the user's PowerShell, confirm the
  verification message, and test the newly verified account's browser sign-in.

### 2026-11-05 - Deliver clearer half-speed English and French demo videos

- Created separate 0.5x playback copies of the latest university demo clips.
- Verified exact four-minute duration, H.264/1080p/25-fps metadata and complete
  decoding for both; retained source hashes in half-speed-validation.json.
- Preserved original videos and the user's completed presentation files.
- Next: rehearse the completed presentation with the chosen playback speed.

### 2026-11-04 - Rebuild the presentation around the university structure

- Re-read both original university screenshots and mapped all 18 content points
  to the revised 25-slide English/French sequence, with thank-you last.
- Strengthened the startup/project context and replaced the old support pages
  with two use-case diagrams, architecture, deployment, domain and sequence views.
- Preserved genuine screenshots and the approved restrained ivory/teal design;
  removed draft status wording from audience content and matching notes.
- Re-edited two captioned 120-second videos to include the patient portal.
  Relevant-panel crops retain real content; original technical evidence remains.
- Rendered 50 slides, checked geometry/PDFs/navigation, verified PowerPoint
  package/link integrity, full-decoded both videos and played both HTML demos.
- Delivered Sahha-University-EN-FR.zip plus separate PPTX/PDF/HTML/notes in
  University-Final. The 9:30 allocation includes the clip and leaves 30 seconds.
- Next: rehearse the revised university presentation with its matching clip.

### 2026-11-04 - Deliver the eight-case walkthrough and both presentation languages

- Reviewed FULL-WALKTHROUGH-C5LgAt: all five user types and eight chapters are
  captured; file scanning/download remains explicitly limited.
- Verified the retained final clinical source, recovered patient request,
  six-item inbox read and actual revoked/unrelated/receptionist access denials.
- Delivered both 34-slide decks, five role videos, eight chapter videos, the
  223.72-second full walkthrough and two exact 120-second captioned edits.
- Full-decoded all 16 delivered MP4s; checked 52 source asset hashes, both decks'
  XML/relative video links and the 86-file ZIP integrity and credential exclusions.
- Documented the visible clinical-summary/messaging error panels and failed
  native PowerPoint automation; native playback and rehearsal remain unverified.
- Updated the capture manifest and handoff without changing deployed services,
  private credentials, immutable records or original capture timestamps.
- Next: rehearse the ten-minute presentation from the extracted package,
  including native opening and linked-video playback in both decks.

### 2026-11-04 - Verify native clinical locks and reconcile the submitted patient booking

- Reviewed the real three captured chapters (UC-04 with scan limitation) and
  five role videos; full use-case coverage and EN/FR edits remain incomplete.
- Corrected false recorder assumptions about fieldset.isDisabled() and the
  privacy-limited patient appointment DTO, retaining actual ownership checks.
- Added checksum-pinned prior-request recovery and private intent checkpoints
  so a successful booking is not duplicated after the old assertion failure.
- Ten new tests and syntax checks pass; the actual legacy receipt proof loader
  verifies locally without cloud writes. Existing final records stay immutable.
- Recorded the additional unavailable patient-summary panel in the file frame.
- Next: verify the retained source/booking, record collaboration/revocation and
  finish patient evidence before assembling both presentation languages.

### 2026-11-04 - Retain verified UC-01 and review existing published availability

- Verified the genuine 24-second UC-01 recording and all seven current role
  starting screenshots, including the supported unlinked patient form.
- Preserved the observed 403-to-409 availability failure and request ID; its
  precise backend cause and update resolution remain unverified.
- Read and verify matching published availability before recording a review;
  create only when absent, retain exact rules, and refuse differing data.
- Use exact combobox accessible names for wrapped dropdowns across the recorder.
- All 16 relevant local checks pass, including real Chrome controls; no new
  cloud workflow success or backend fix is inferred from those fixtures.
- Next: resume from retained UC-01 and verify UC-02 through UC-08 on the cloud.

### 2026-11-04 - Start patient capture at record linking and use the real inbox panel

- Reviewed six loaded role-home PNGs in ROLE-SETUP-Lj1iKF and retained their
  genuine evidence; the patient error stopped this run before workflow recording.
- Preserve the existing identities and choose the supported patient linking
  start only after checking the precise missing-link contract; capture the
  overview after normal UI linking in UC-08.
- Replace the unsupported patient notification route with the real bell panel
  and scoped inbox read, without claiming real-time delivery from that view.
- Five new helper/Chrome checks and five existing patient UI tests pass; Node
  syntax passes. No backend/frontend deployment or private credential change.
- Next: verify the user-run patient start and complete all workflow recordings.

### 2026-11-04 - Repair recorded workflow selectors, response observation and readiness

- Verified the real clinic/staff setup receipt: two clinics, six memberships,
  36 setup checks, and all eight existing Auth accounts/passwords retained.
- Reviewed the partial cloud walkthrough's usable platform action/screenshot;
  rejected seven premature role-home PNGs as loading/empty content.
- Select visible form controls inside the intended dialogs; observe the existing
  frontend CSRF retry to its final result without issuing extra writes.
- Require loaded workspace content before role screenshots or workflow recording.
- Nine new observer/Chrome checks and three frontend HTTP-client tests pass;
  complete cloud workflow media and presentation export remain pending.
- Next: verify the user-run retry, then finish all chapters and presentation media.

### 2026-11-04 - Retain created demo accounts and refresh capture-client CSRF

- Reviewed ROLE-SETUP-0SVqPB: full native gate passed in the user run; eight
  Auth accounts created, unchanged credentials and rollback preflight verified.
- Recorded eight successful browser sign-ins followed by HTTP 403 on the first
  clinic creation; role-home screenshots and all workflow media remain pending.
- Refresh the shared browser-context CSRF token before every API mutation;
  stop UI requests before the initial token refresh. Add redacted failure hints.
- Added offline transport regression coverage for browser cookie replacement,
  preserved denials, no automatic write retry and pinned-origin enforcement;
  all four tests and Node syntax checks pass.
- Next: retry the recorder against the cloud with the same private credentials.

### 2026-11-04 - Verify connected CLI browser and correct locked-account fixture

- Used the connected sahha-browser MCP tools to open the real public login;
  reviewed a fresh 1920x1080 screenshot and HTTP 200/401 API status checks.
- Corrected the local LOCKED-account test fixture to include the expiry required
  by the existing database constraint, preserving the account-retention gate.
- Four boundary tests pass; full SQL verification and authenticated recording
  await the normal-PowerShell retry. No cloud data changed in this check.
- Next: run the corrected account gate and complete the existing full recorder.

### 2026-11-04 - Correct browser-control setup for the user's terminal workflow

- Verified current official Codex MCP and Microsoft Playwright MCP setup, plus
  local Codex 0.164.0 CLI grammar and installed Windows .cmd launchers.
- Prepared a dedicated isolated Chrome MCP connection for Codex CLI, preserving
  the user's terminal preference and existing PowerShell/sandbox policies.
- No plugin/server was installed or connected; the account test failure and
  real authenticated recording remain pending.
- Next: verify sahha-browser in /mcp after the user adds/restarts the CLI.

### 2026-11-04 - Record remaining test failure and prepare desktop-control handoff

- Recorded successful native check startup/cleanup followed by a real offline
  test failure; no cloud account creation or workflow capture occurred.
- Added saved diagnostics for offline fake-data test failures only; verified
  with a failing local child and readback, without changing permissions.
- Verified current official desktop Computer Use setup and browser connection
  guidance; no mouse-control tool is currently connected to this CLI session.
- Next: connect the desktop tool if available and inspect the exact test failure
  before rerunning cloud account/capture work.

### 2026-11-04 - Fix recorder startup timeout and expose native-check progress

- Recorded the actual user timeout: no cloud account work or workflow capture
  began, and the console returned to PowerShell.
- Redirected native database launcher output to files instead of pipes and
  registered cleanup before start; added fixed visible progress messages.
- Added ownership-checked cleanup for the exact interrupted local fixture,
  retaining its data and refusing unrelated/PID-reused processes.
- Four process/input boundary checks and Node syntax pass; real user-side SQL
  lifecycle validation and browser recording remain pending.
- Next: rerun the full command and inspect its CAPTURE_CHECK/Recording progress.

### 2026-11-04 - Prepare one-launch full role workflow recording and presentation media

- Added visible Chrome automation covering all five V1 user types and eight
  real workflow chapters, with guarded account setup included in the command.
- Added genuine action recording, per-role/per-case/full MP4 assembly, two
  120-second EN/FR captioned edits, checkpoints and verified-footage recovery.
- Prepared new PowerPoint copies with screenshots/bundled video links and a
  complete media ZIP; original decks and private credentials stay separate.
- Verified actual local recording/concat/caption timing and two 34-slide package
  fixtures. Cloud execution and native PowerPoint playback remain pending.
- Next: inspect the user-run full walkthrough receipt and genuine media.

### 2026-11-03 - Verify twelve running services and prepare synthetic role setup

- Read the real user-run state receipt: active b2-2455b5189399, twelve running/
  enabled services and zero Auth accounts/admins; indexed its hash and timestamp.
- Prepared one command for private synthetic Auth bootstrap, ordinary Gateway
  clinic/staff provisioning, real browser sign-ins and initial role-home PNGs.
- Verified syntax, identity/path guards and actual BCrypt-12 hashing. Native
  PostgreSQL transaction tests remain pending outside the sandbox; they gate
  the user command before any VM mutation, followed by a VM rollback preflight.
- No cloud data changed in this task; all eight use-case videos remain pending.
- Next: review the user's demo-setup receipt and genuine authenticated role PNGs.

### 2026-11-03 - Verify real public capture and prepare read-only account inspection

- Reviewed the user-generated public login PNG and capture receipt; recorded
  HTTP 200/401, real media hashes and the decoded four-second MP4.
- Kept all eight authenticated use cases and final EN/FR video edits pending.
- Added a fixed-host read-only SSH inspector for the active release, twelve
  service states and aggregate Auth account/admin counts without secret output.
- Verified Node/Python syntax and wrong-host refusal locally; remote inspection
  has not yet run. No account/data/configuration/service changes were made.
- Next: inspect the user-run state receipt before preparing cloud demo accounts.

### 2026-11-03 - Support CLI capture and verify local PNG/MP4 recording

- Incorporated CLI clarification; distinguished desktop Browser from Playwright
  scripts and kept the existing network restriction explicit.
- Added user-launched public-login/API capture check and PowerShell wrapper.
  No personal browser adoption, credentials, authenticated writes or policy edits.
- Node/PowerShell syntax and actual local Chrome/FFmpeg capture/decode passed:
  PNG plus four-second 1080p/25-fps MP4. Self-check assets are not Sahha evidence.
- Next: review public-check receipt, resolve demo logins and run role workflows.

### 2026-11-03 - Prepare requested PC/browser walkthrough and identify access limits

- Recorded explicit request for all-role real screenshots/video; reused existing
  eight-use-case and EN/FR timing manifest instead of inventing new evidence.
- Verified installed browser/automation/encoder tools and actual browser launch;
  cloud navigation failed ERR_NETWORK_ACCESS_DENIED in this session. No captures.
- Checked official Computer Use setup and integration catalog; a working local
  control connection is missing. Demo-account readiness question is pending.
- Added capture handoff/private-credential format and honest access metadata.
- Next: connect/verify browser access, resolve demo identities and run capture.

### 2026-11-03 - Confirm public UI and prepare cloud login/demo bootstrap checks

- Recorded user confirmation that the public HTTPS application opens correctly.
  Initial login-page screenshots are possible; authenticated workflows remain.
- Inspected Auth account/role migrations and registration plus local synthetic
  tools. Prepared two public API status probes and aggregate cloud account counts
  before seeding any new account; no live data/credential change made.
- Next: obtain 200/401/count results, prepare cloud demo identities and verify
  login/role workflows; SMTP and final media remain open.

### 2026-11-03 - Assess reported retry success and unnamed skipped task

- Recorded the user's passing-retry report without treating an unnamed skipped
  task as verified activation. Source confirms deployment checkout is disabled.
- Public homepage could not be fetched by the web tool; no outage inferred.
- Next: identify the skipped task, capture activation PASS and verify browser UI.

### 2026-11-03 - Correct first-start reset after verified artifact staging

- Recorded actual VM artifact verification, release b2-2455b5189399, reset-failed
  exit 1 before first service start and successful first-activation recovery.
  Pool authorization/VM execution are now verified; keep the green build.
- Fixed reset scope to loaded failed Sahha units only, with empty/unrelated
  inventories producing no reset and genuine errors still aborting.
- Added exact prior-version helper upgrade, atomic replacement/readback recovery
  and regressions. 39 tests pass, one native-root probe deferred to VM install;
  prior-version hash matches the preserved actual source.
- Next: upload/install this helper update, then rerun only the failed activation
  stage of buildId 2 and inspect readiness; no application rebuild requested.

### 2026-11-03 - Identify first deployment's pending agent-pool permission

- Inspected the actual screenshot of sahha-20261103.2 / buildId 2: hosted test/
  build is green (9m 26s); deployment is waiting for Environment agent-pool access.
- Confirmed the Permit dialog scopes authorization to this pipeline's waiting
  and future runs. Guide the pending Permit and continuation of the same run.
- No Linux permissions/sudo error, artifact promotion or service startup is
  established by this screen; no code/VM permission changes or rebuild requested.
- Next: observe the same run's activation result after the resource grant.

### 2026-11-03 - Verify native release boundary and hand off first manual deployment

- Recorded actual VM success for twelve service definitions/Gateway upgrade and
  native directory-FD/checksum/link probes, root helper, exact-argument sudo rule,
  loaded definitions and shared origin/HTTPS policy. Keep these installations.
- Re-read the existing pipeline; no source change or repeated local tests needed.
  Prepared the Environment Online/restricted pipeline/allowed branch handoff and
  manual feature/organisation-service run with deployToDemo=true.
- Application enable/start, artifact promotion, portal permissions/resource state
  and the new run remain unverified; SMTP/live acceptance/restart/rollback follow.
- Next: obtain the first manual deployment run/stage result or its first error.

### 2026-11-03 - Verify public HTTPS and prepare restricted release activation

- Recorded actual HTTPS installer/hook/timer PASS output and public trusted TLS
  probe returning sahha-acme-ready; retain completed certificate/CI checkpoints.
- Added standalone root release installer/activator, anchored agent sudo policy,
  bounded no-follow staging snapshot, definition pins, readiness/ingress checks
  and previous-code/first-activation recovery without database rollback.
- Added exact legacy Gateway settings upgrade to native forwarding. Real packaged
  JVM/Netty proof caught framework unresolved-IP behavior and verified native IP
  preservation plus forged-header removal without application-code changes.
- Validation: 22 systemd checks and 33 release checks pass, one Linux-root probe
  deferred to the actual VM installer; real Java forwarding test passes. No VM
  release helper has yet been installed and no application activation is claimed.
- Next: upload three helpers and obtain systemd/release installer results before
  enabling the manual Azure Pipelines deployment stage.

### 2026-11-03 - Verify issued certificate/renewal and prepare HTTPS activation

- Recorded actual issuer YE2, exact hostname SAN, validity through 2027-02-01
  and successful targeted staging renewal; no private key contents read/printed.
- Added a pinned-companion HTTPS installer with certificate/path validation,
  guarded site transition, Gateway/WebSocket routing, reload hook/timer and rollback.
- Twelve fixture checks pass with native commands/Unix metadata mocked; public
  HTTPS and application serving remain unverified until the next VM batch.
- Next: install the managed HTTPS edge and obtain the public trusted-TLS probe.

### 2026-11-03 - Record public HTTP confirmation and prepare certificate issuance

- Recorded the user's confirmation of the expected public validation probe;
  saved rule rows/UFW status were not shown and no global firewall claim is made.
- Prepared exact-domain webroot issuance with the supplied account email,
  public-only certificate inspection and targeted staging renewal verification.
- Kept existing valid certificates until expiry and disabled unnecessary renewal
  delay; no issuance, renewal or HTTPS-serving result inferred.
- Next: review certificate and renewal outputs before enabling the HTTPS site.

### 2026-11-03 - Inspect actual NSG rules and identify the missing public web allow

- Recorded the actual NIC-attached NSG, IPs and five inbound entries from the
  screenshot; no 80/443 allow is shown and 310 is available.
- Prepared exact existing-NSG web-rule creation and public HTTP verification.
- Retained the wider SSH allow as an observed later hardening item requiring
  current-source verification before removal; no rule changed by the agent.
- Next: add the web allow and obtain the public ACME probe result.

### 2026-11-03 - Record local HTTP confirmation and guide public web reachability

- Recorded the user's confirmation of the expected local setup/probe result;
  did not invent a native hash error or exact Nginx output.
- Attempted external probes through tools; failures are scoped to this tool
  path and are not proof of an Azure deny rule or public outage.
- Prepared Azure TCP 80/443 rule inspection/conditional creation, read-only UFW
  status and an actual local-Windows HTTP probe before requesting a certificate.
- Next: review public ACME response and firewall/rule state for certificate issuance.

### 2026-11-03 - Diagnose staged Nginx failure and handle explicit hostname hash limits

- Recorded the exact staged-test STOP without claiming a native root cause or
  successful reload; earlier package/active/baseline preflight was reached.
- Added safe native failure categories and a managed-file-only 128-byte hash
  retry triggered only by the exact Nginx bucket-size diagnostic.
- Thirteen fixture checks pass, including redaction, unrelated errors,
  retry retention and rollback/restoration; real VM retry/probe remains pending.
- Next: upload the updated helper, rerun it and collect the local ACME response.

### 2026-11-03 - Prepare guarded HTTP-01 site and record certificate account email

- Recorded the user's package-handoff acknowledgement without inventing service
  metadata; native readiness is checked by the HTTP installer before writes.
- Added fixed-host HTTP-01 setup, protected paths, conflict preservation,
  staged Nginx test/reload and rollback of only a newly created managed site.
- Eight fixture checks pass; native syntax/reload and HTTP connectivity remain
  unverified until the three-command upload/setup/probe handoff runs on the VM.
- Recorded the explicitly supplied certificate account email for later issuance.
- Next: obtain local ACME probe success before Azure 80/443 reachability setup.

### 2026-11-03 - Verify green hosted CI and shared origin; prepare HTTPS packages

- Recorded the actual green stage/job, 10m44s, displayed 99.9% and one artifact,
  without inventing test counts, artifact inspection or a live application.
- Marked shared-origin creation/readback verified at root:root 600; recorded
  Nginx/Certbot and the enabled-sites directory absent.
- Prepared three native Ubuntu package/install/status commands; the repeated
  early agent snapshot is retained as historical evidence, not a fresh check.
- Next: inspect Nginx and renewal-timer installation/status before HTTP/TLS setup.

### 2026-11-03 - Record queued first CI run and prepare shared-origin installation

- Recorded actual run sahha-20261103.1, branch/source commit and queued build
  graph; no hosted test or artifact success inferred from the initial screenshot.
- Added a named-host origin installer with source/companion pins, private parent
  checks, atomic no-overwrite creation, retention and protected readback.
- Verified pins/Windows refusal and simulated check/create/retain/conflict logic
  in a removed owned fixture; no VM installation or Unix-mode pass claimed.
- Next: install/read back shared origin and inspect first hosted build progress.

### 2026-11-03 - Prepare and validate the hosted frontend/backend release pipeline

- Recorded the user's starter YAML and matching selected feature branch; created
  a self-contained pipeline with native disposable CI databases/Redis, real
  backend/frontend tests, JUnit publication and allowlisted release packaging.
- Added a default-disabled manual Environment VM activation stage with strict
  artifact/provenance checks and a fixed future privileged-helper contract.
- Added packaging/validation regressions: 11 pass, one Windows symlink skip;
  all tooling gates and 364 frontend tests/build pass. Real existing twelve-JAR
  and frontend packaging/validation passed in a removed confined fixture.
- First hosted run, native Linux setup, remote source freshness, VM activation
  helper/public origin/HTTPS and full acceptance remain unverified/open.
- Next: save/run this YAML with deployToDemo=false and review the first CI result.

### 2026-11-03 - Verify free hosted CI capacity from the portal screenshot

- Recorded one private-project Microsoft-hosted free job and 0/1800 monthly
  minutes consumed; one self-hosted free job and zero purchases are also shown.
- Completed the capacity-discovery checkpoint without requesting or buying jobs.
- Advanced the handoff to GitHub repository selection and the Configure screen;
  no successful pipeline execution or portal Online state inferred.
- Next: connect sahha_backend through the pipeline creation wizard.

### 2026-11-03 - Record enabled running deployment agent and guide CI connection

- Recorded the actual systemd active/enabled snapshot and timestamp, without
  equating process startup to Azure Online or pipeline success.
- Identified the service-name warning in Microsoft's svc.sh template; retained
  the successfully started escaped unit and existing private credentials.
- Prepared portal Online/capacity checks and GitHub repository selection using
  the canonical root repository, without running a placeholder pipeline.
- Next: obtain Online/capacity results and the GitHub pipeline Configure screen.

### 2026-11-03 - Verify private agent modes and prepare its systemd service handoff

- Recorded the successful corrected cwd and exact 600 readbacks for all three
  registration/credential files; the find cwd failure is resolved.
- Prepared BOM-aware target validation followed conditionally by vendor service
  installation as sahha-deploy and startup from the explicit agent directory.
- Reviewed official Linux service docs/template; no VM service result inferred.
- Next: obtain registration PASS, install/start output and the portal Online state.

### 2026-11-03 - Correct deployment-account working directory for permission checks

- Recorded the exact find failures from inherited /home/azureuser and retained
  both users' existing home-directory permissions.
- Added env --chdir to mode change/readback commands and prepared a pwd check,
  without broadening the file selection or re-registering the agent.
- Next: review private file modes and the outstanding BOM-aware metadata result.

### 2026-11-03 - Fix registration reader BOM handling and prepare private file modes

- Recorded actual file ownership/modes and the single intended .agent location.
- Reproduced the parser failure using synthetic BOM-prefixed JSON; verified
  utf-8-sig accepts BOM/plain JSON and continues rejecting malformed JSON.
- Corrected documented readers and prepared selected-field VM validation plus
  nonrecursive credential-file permission changes/readback, without re-registering.
- Next: review corrected registration fields and private file modes from the VM.

### 2026-11-03 - Diagnose the registration metadata STOP without credential output

- Recorded the exact generic STOP and the absence of the preceding configuration
  outcome; no token failure or successful registration inferred.
- Prepared metadata-only ownership, selected registration fields and bounded
  alternate-location checks to distinguish the failed condition.
- Kept the existing registration and service untouched pending those outputs.
- Next: identify the actual missing or unexpected registration state.

### 2026-11-03 - Prepare private registration of the existing Environment VM agent

- Recorded the user's confirmation that the registration script is available,
  without claiming completed registration or an online agent.
- Prepared explicit environment registration as sahha-deploy using the agent's
  hidden PAT prompt, with no token in shell history or duplicate installer.
- Added a selected-field VM-resource check and metadata-only ownership check;
  reviewed Microsoft docs/source rather than executing registration locally.
- Next: review the VM registration batch before installing/starting its service.

### 2026-11-03 - Record project URL and prepare environment-based agent connection

- Recorded the user's actual organisation/project URL and project name sahha.
- Retained deployment-only Environment VM registration and the existing pinned
  agent installation; no pool/runner architecture change or duplicate download.
- Prepared environment creation with the generated token kept out of chat;
  no live registration or pipeline result claimed.
- Next: review the sahha-demo environment, then configure the existing VM agent.

### 2026-11-03 - Guide creation from the empty DevOps profile screen

- Recorded the current-account Get started/Create new organization screenshot
  without inferring other-account state or successful creation.
- Prepared concrete organisation/project defaults and existing-subscription
  selection from current Microsoft docs, with no paid-capacity change.
- Next: review the actual created organisation/private-project URL for agent
  registration and CI/CD setup.

### 2026-11-03 - Verify public DNS and prepare shared origin properties

- Recorded the exact portal hostname and successful Windows A lookup to the
  existing 158.158.50.10 address; no website/TLS readiness inferred.
- Added non-secret origin properties and verified actual Spring Boot 4.1
  placeholder resolution against all ten real client application configurations.
- No VM origin-file installation or application startup claimed. Next: identify
  the Azure DevOps project URL and register the existing deployment agent.

### 2026-11-03 - Record missing Azure DNS label and guide hostname setup

- Read the supplied VM Overview: running Ubuntu VM, existing public IP and
  DNS name Not configured; recorded its displayed D4s v4 capacity.
- Prepared DNS-label setup on that existing public IP and requested the exact
  portal-generated hostname; no save, availability or DNS resolution claimed.
- Next: review the configured hostname, then continue project/agent connection.

### 2026-11-03 - Verify installed units and guide project/hostname discovery

- Recorded actual native syntax PASS and installation/readback/daemon-reload
  success for all twelve inactive unit definitions.
- Retained all completed host work and clarified browser checks for the still
  unknown Azure DevOps project URL and public hostname, using Microsoft docs.
- No remote project/DNS absence or creation inferred. Next: use actual returned
  project/hostname information for agent and public-origin configuration.

### 2026-11-03 - Fix first-install service inventory handling

- Recorded actual systemd 255.4-1ubuntu8.17 and the named inventory exit 1.
- Verified upstream v255 empty-match behavior; changed to full service inventory
  plus Python filtering while keeping genuine failures and collision checks.
- Passed 19 focused tests, including empty first-install inventory regressions.
- Next: review corrected VM check and then install inactive definitions; no
  successful retry or installation has yet been supplied.

### 2026-11-03 - Identify service-definition check failures without raw diagnostics

- Recorded the user's generic pre-install check failure without inferring its
  cause or changing any completed host prerequisites.
- Added command labels/exit codes and whitelisted unit-setting hints; generated
  definitions and validation requirements stay unchanged.
- Passed 15 focused tests, including distinct host-step errors and suppression
  of arbitrary diagnostic values/paths.
- Next: review native tool version and the updated VM check's named failure.

### 2026-11-02 - Verify private VM settings and prepare supervised service definitions

- Recorded actual successful nine-file check/init with guarded readbacks; no
  backing-service login or application startup result inferred.
- Added twelve inactive unit definitions and private platform settings through
  a guarded installer; 12 local tests passed, real systemd validation left to VM.
- Preserved service isolation and required release/origin inputs before startup.
- Resolved local offline packaging by explicitly selecting the existing Maven
  cache: all 14 modules and twelve executable JAR checks passed, tests skipped.
- Next: review VM service-definition check/install outputs; no unit install yet
  claimed. Public hostname/DevOps inputs and full deployment gates remain open.

### 2026-11-02 - Verify service accounts and prepare private runtime credentials

- Recorded the actual twelve created accounts, distinct UID/GID readbacks,
  private groups, nologin shells, nonexistent homes and locked password status.
- Added non-rotating per-service credential composition, preserving source files
  and daemon permissions, for later delivery through systemd credentials.
- Passed 19 synthetic tests, including real Spring 4.1 binding, Java RSA loading/
  signing, Kafka 4.2.1 JAAS parsing and SSL truststore loading without a broker.
- Prepared upload/check/init handoff; no VM private properties creation or
  application startup is claimed. Next: review the VM helper outputs.

### 2026-11-02 - Record RMI transport and prepare separate application accounts

- Recorded actual Redis/S3/public-CA ownership/modes, twelve absent passwd
  records and local RMI 4e response on port 37663. Kept network evidence scoped.
- Added named-host guarded account creation, with collision preflight and no
  homes, supplemental groups, sudo grants or service starts.
- Passed Bash syntax and local non-Linux refusal checks; prepared VM creation,
  identity and locked-password readbacks without claiming live account creation.
- Next: review the VM application account creation and readback outputs.

### 2026-11-02 - Verify persistent Auth keys and advance runtime credential wiring

- Recorded actual VM created/retained outputs, identical public fingerprint,
  RSA-3072, ephemeral generation disabled and root:root 0600 regular-file stat.
- Retained that completed checkpoint; inspected source configuration for the
  next private Redis/Kafka/S3 integration without exposing or rotating secrets.
- Prepared account/path metadata checks and the outstanding local RMI probe;
  requested public hostname and Azure DevOps project inputs asynchronously.
- Next: review runtime identity/credential-source metadata for private wiring.

### 2026-11-02 - Verify Auth helper checksum and VM preflight

- Matched the supplied remote helper SHA-256 to the local source and recorded
  actual VM PASS: named host, protected directories, OpenSSL, key file absent.
- Resolved the upload obstruction without inferring its earlier cause.
- Prepared init, repeat-init retention and metadata checks; no key creation or
  application startup has yet been verified.
- Next: review the VM key creation/retention and mode outputs.

### 2026-11-02 - Diagnose missing Auth helper after reported upload completion

- Recorded actual Python Errno 2 on both check and init, alongside the user's
  reported 100% transfer. Neither helper invocation ran; no VM keys verified.
- Confirmed the local source exists. Prepared explicit destination upload,
  fresh-connection remote hash verification and a guarded check-only retry.
- Next: reconcile the remote file location and review VM check output.

### 2026-11-02 - Record failed external TCP connection and prepare Auth keys

- Recorded the supplied Windows TCP failure on current port 37663 with its
  source-specific limits; local RMI evidence remains outstanding.
- Added guarded, non-rotating private Auth key provisioning and 11 passing local
  tests, including the same Java key container types consumed by Auth.
- Prepared a three-command upload/check/init handoff. No VM key-file creation,
  application startup or deployment completion is marked verified.
- Next: review the VM Auth signing-key check/init outputs.

### 2026-11-02 - Confirm empty runtime/release paths and absent agent markers

- Recorded the actual metadata output: both target directories empty; all three
  local agent registration/service markers absent.
- Retained this completed inventory and requested only the outstanding RMI/TCP
  results. Remote DevOps state and deployment completion remain unverified.
- Next: review the two listener checks and prepare native runtime settings.

### 2026-11-02 - Record current private listeners, Java port and VM capacity

- Recorded actual current PIDs and loopback dependency sockets. Kafka's extra
  wildcard port is 37663; retired stale port 45313 from the next diagnostic.
- Recorded 15 GiB total / 14 GiB available RAM and no swap for JVM planning.
- Prepared bounded transport, runtime-metadata and external TCP checks; no setup
  was repeated and no external-access or dependency-health result was inferred.
- Next: review these outputs and configure the native application runtime.

### 2026-11-02 - Record application-unit inventory from the VM

- Recorded the supplied single match: redis-server.service enabled/enabled.
  No matching Sahha/application, agent or Nginx unit was returned.
- Retained the result; current listening sockets and memory are the remaining
  outputs needed from this batch. No runtime-health or file-absence claim made.
- Next: review ss/free output and proceed with native runtime preparation.

### 2026-11-02 - Continue native deployment with focused runtime preflight

- Retained the agreed native scope and successful Kafka JVM inspection.
- Prepared three read-only VM checks for current ports, memory and installed
  application/agent/proxy units; no setup or secret generation was repeated.
- Next: review the actual outputs and proceed with listener/runtime configuration.

### 2026-11-02 - Record current Kafka JVM and explain remaining delivery work

- Recorded actual Kafka PID 710, Ubuntu Java 21.0.12.1 and filtered management
  startup settings. Inspection succeeded; current listener output is still needed.
- Distinguished JMX settings from broker authentication and retained uncertainty
  about the effective connector and external reachability.
- Documented remaining application/runtime, agent, CI/CD, HTTPS, acceptance and
  media tasks without repeating completed dependency installation.
- Next: review current sockets and identify the actual extra Java listener.

### 2026-11-02 - Resume deployment at the missing-jcmd checkpoint

- Recorded the user's return to deployment and instruction to resume the exact
  prior checkpoint. Retained the completed SeaweedFS persistence/restart checks.
- Identified the unfinished Kafka extra-listener diagnosis; use current PID/
  sockets and filtered startup metadata without installing diagnostic packages.
- Agent SSH remains connection-denied; no live host or network state changed.
  Domain and DevOps inputs remain open while the guided diagnostic proceeds.
- Next: review the three current VM outputs and identify the actual listener.

### 2026-11-02 - Rebuild both presentations against the complete brief

- Read both requirements images and resolved the missing sections 1–3. Recorded
  all 18 content bullets and the ten-minute total.
- Used the user's small-startup/custom-web description for Peregrine IT without
  inventing business credentials; retained the approved visual style.
- Replaced rejected content with 18 main slides and eight appendices per language,
  including every required project-context, needs and technology-choice topic.
- Produced revised editable/compatibility PPTX, full/main PDFs, notes, text and
  an actual requirement-to-slide mapping in a separate Desktop revision folder.
- Verified 52 slide previews, 52 full PDF pages, 36 main PDF pages, text/notes,
  coverage, route timing, four schema packages, image bytes and delivery hashes.
  Native Office opening, real media and measured rehearsal remain pending.
- Next: insert genuine, release-identified screenshots and the 02:00 demo.

### 2026-11-02 - Correct content against the actual presentation requirements

- Recorded the user's rejection of content; retained only the approved visual
  style and withdrew acceptance of the existing deck's content.
- Compared all visible school bullets with the old draft and wrote matching
  substantive English/French replacements for the seven confirmed topics.
- Added an explicit requirements matrix; kept missing sections 1–3 unresolved
  instead of claiming the earlier context/problem/objective proposal was required.
- Retained truthful integration/deployment boundaries and genuine-media gates;
  no presentation was re-exported as final while the opening brief is missing.
- Next: receive the missing requirements and finish the full content rewrite.

### 2026-11-02 - Rebuild after native PowerPoint repair/close failure

- Recorded the actual content-repair prompt and closure; SDK zero errors had
  not detected native rejection. Exact original trigger remains unproven.
- Replaced minimal packaging with the standard licensed template and complete
  notes master. Preserved editable text, notes, all 20 slides and hidden appendices.
- Added English/French image-slide compatibility copies with separate notes;
  preserved failed originals and refreshed the short-name Desktop delivery.
- Verified four SDK/schema packages, two editable preview/notes round trips,
  two 20-PNG byte matches, both full/main PDFs, desktop hashes and ZIP integrity.
- Next: confirm actual opening of the compatibility files in PowerPoint.

### 2026-11-02 - Check presentation opening and prepare direct Desktop copies

- Confirmed the linked PPTX/PDF files exist; requested the exact opening symptom.
- Validated both 20-slide decks with Microsoft's installed Open XML SDK: zero
  schema errors. This does not establish desktop Office rendering or the cause.
- Created short-name Desktop copies of both languages, PDFs, HTML and notes;
  verified ten source/copy hashes and the combined ZIP. Added direct-opening
  instructions and preserved all original files and system settings.
- Next: confirm direct local opening and inspect any exact application error.

### 2026-11-02 - Apply ten-minute school brief and create English/French drafts

- Recorded visible architecture, design, implementation, demonstration and
  conclusion requirements, plus the 600-second limit. Sections 1–3 are missing.
- Created matching EN/FR editable decks: 12 timed main slides, eight hidden
  appendices, native speaker notes, full/main PDFs, previews and speaking scripts.
- Budgeted 09:00 content including 02:45 video, with 01:00 buffer; retained the
  complete eight-use-case recording separately. Real media remains pending.
- Verified 40 preview/full PDF pages, 24 main PDF pages, notes/text/package
  consistency, route/appendix navigation, layout, timing and translation IDs.
  Existing theme export regression passes; native Office rendering is unverified.
- Preserved deployment/CI/CD scope and unverified release gates. Next: reconcile
  both openings with the missing brief sections 1–3.

### 2026-11-02 - Soften presentation style and expand to 22 layouts

- Kept the approved palette/type; added faint native background motifs, soft
  frames, PowerPoint fades and reduced-motion-aware preview transitions.
- Added 12 subject-neutral layouts and versioned PPTX/PDF/HTML artifacts, with
  full and split preview sheets. Final subjects and genuine captures stay open.
- Verified 22 preview/PDF pages, slide bounds, native package relationships,
  text matching, fade elements, navigation, reduced motion and color pairs.
  Native desktop PowerPoint rendering remains unverified.
- Confirmed from Canva's official guide that Canva Free can connect; no purchase
  or plugin connection was made. Deployment acceptance is still incomplete.
- Next: incorporate the user's subjects into the revised theme.

### 2026-11-02 - Build presentation design before user-provided subjects

- Recorded tomorrow's deployment/presentation/screenshots/video objective and
  explicit request for layout/colors before the subjects are supplied.
- Built ten 16:9 layouts, native editable PPTX, rendered PDF/PNGs, preview and
  palette/type guide. No application capture or final agenda is claimed.
- Verified disposable Chrome/video/MP4 tooling. Suggested optional Canva using
  plugin-management; no connection/install, VM or app change is claimed.
- Checked native package XML/relationships, shape/text bounds and visual previews.
  Native PowerPoint rendering remains a desktop-review gate.
- Next: receive subjects and populate the theme; deployment inputs stay open.

### 2026-11-02 - Review same-night deployment feasibility and establish critical path

- Preserved full native Azure DevOps delivery scope and all existing user changes.
- Reviewed local deployment inventory and connected GitHub default-branch roots;
  runtime release configuration and pipeline work remain open in saved evidence.
- Frontend production build passes. Backend compilation is unverified because
  dependency resolution is blocked; no backend tests ran. Direct SSH was denied
  before connection and establishes no new VM state.
- Requested deadline, domain and Azure DevOps organization/project information.
  No live release, provisioning or security reduction was performed.
- Next: complete deployment preflight and prepare tested bulk runtime/CI handoffs.

### 2026-10-25 - Verify post-restart storage and use no-install JVM fallback

- Recorded actual SeaweedFS PID 3592, zero restarts, enabled state, 116064256-byte
  memory use and all eight loopback listeners after the controlled restart.
- Recorded missing matching jcmd tool; the status operation never ran. Kafka
  PID 714/port 45313 remain an identification/reachability question.
- Reviewed OpenJDK local management socket behavior and JRMI handshake constants.
  A wildcard bind alone does not establish remote management access.
- Prepared filtered startup/runtime metadata, a bounded loopback handshake and
  a Windows-side TCP test. No installation or service/network changes requested.
- Local syntax/privacy/handshake checks pass. Next: review the three actual results.

### 2026-10-25 - Confirm storage restart persistence and inspect Java listener

- Recorded user-confirmed retained byte readback and owned-object/state cleanup
  after SeaweedFS restart, without raw PASS output or a new numeric PID.
- Prepared post-restart service/socket checks and a guarded, filtered JDK
  management-status inspection for the current Kafka process.
- Reviewed Kafka 4.3.1 launcher defaults and Java 21 jcmd status documentation.
  A possible JMX explanation remains an inference pending VM diagnostics.
- Local syntax, output-filter and target-guard checks pass. No VM changes or
  management-agent start/stop are requested; next: review all three outputs.

### 2026-10-25 - Confirm signed probe and prepare retained-data restart check

- Recorded user-confirmed upload/prepare, all five intended PASS results and
  unchanged pre-restart service state without new raw output.
- Prepared SeaweedFS-only restart, delayed verification of the same retained
  bytes and guarded owned-object cleanup. No credential regeneration or reset.
- Reused existing helper validation; local handoff Bash syntax passes. Actual
  restart/persistence/cleanup outputs remain pending.
- Next: review retained-object verification and cleanup results after restart.

### 2026-10-25 - Verify live SeaweedFS boundaries and add signed storage probe

- Recorded actual PID/start time, zero restarts, 29859840-byte memory use, all
  eight local-only weed listeners and HTTP 403 for anonymous root access.
- Recorded unrelated Java PID 714 wildcard port 45313 as an identification and
  network-boundary follow-up, without inferring its protocol or exposure.
- Added fixed-target signed synthetic probe with retained-state verify/owned
  cleanup modes, no credential printing/arguments and no bucket deletion/reset.
- All 12 portable tests pass. Actual local curl signatures were independently
  verified by a disposable HTTP fixture; no Azure request was performed.
- Prepared one Windows SCP upload and two Ubuntu commands (prepare and safe
  service readback). Next: review VM probe results before restart verification.

### 2026-10-25 - Confirm initial SeaweedFS startup and prepare live read-only checks

- Recorded user-confirmed verify/load/start/enablement and expected service
  identity/state/memory limits without raw output or a numeric PID baseline.
- Prepared follow-up process state, all TCP listeners and bounded anonymous
  S3 status checks. No secrets or HTTP response body are requested.
- Checked anonymous root-route authorization against SeaweedFS 4.48 source and
  the existing synthetic storage probe; expected rejection is HTTP 403.
- Local Bash syntax passes. Next: review service state, sockets and anonymous
  HTTP status before preparing signed synthetic storage verification.

### 2026-10-25 - Verify available storage ports and prepare initial service start

- Recorded supplied header-only ss output for the eight requested storage ports.
- Kept unit creation/verification unconfirmed; the next first command verifies
  the unit before daemon-reload, followed by enable --now and safe property output.
- No secret values or full environment/command arguments are requested. Initial
  active state alone will not establish readiness, auth or restart persistence.
- Local Bash syntax passes. Next: review startup and selected service properties.

### 2026-10-25 - Confirm S3 file and prepare SeaweedFS systemd service

- Recorded user-confirmed credential-file creation/metadata success without raw
  output or secret values; existing credentials are preserved.
- Checked flags against SeaweedFS 4.48 source and sandbox/resource controls
  against Ubuntu 24.04 systemd documentation. Included S3 gRPC port 18333 in
  the next conflict check alongside the seven previously planned ports.
- Prepared exclusive unit creation, systemd-analyze verification and port
  inventory as three commands; no enable/reload/start is requested yet.
- Local syntax/structure/heredoc and overwrite-refusal checks pass. Linux unit
  verification, runtime behavior and actual VM execution remain open.
- Next: review unit creation, systemd-analyze and fresh port-inventory results.

### 2026-10-25 - Review SeaweedFS inventory and resume missing S3 configuration

- Recorded zero matching service unit files, no matching process output and no
  candidate filenames/errors in the supplied bounded search transcript.
- Combined with stat errors, the inventory supports creating the missing expected
  S3 path; no claim about arbitrary alternate names or unsearched locations.
- Reused the unchanged credential batch and its existing local validation evidence.
  No credential pair, account change, reinstall or reset ran on the VM.
- Next: obtain S3 configuration creation and ownership/mode results.

### 2026-10-25 - Record absent expected S3 path and inspect alternatives

- Recorded supplied stat errors proving /etc/seaweedfs and its s3.json are absent
  at the expected locations. No inference about alternate configuration paths.
- Skipped redundant JSON inspection at that missing path; prepared read-only
  unit/process/candidate-filename inventory without command arguments or keys.
- Next: review the inventory before deciding whether S3 setup needs creation.

### 2026-10-25 - Inspect existing SeaweedFS configuration before any recreation

- Recorded the user's belief that S3 setup may already be done; saved local
  handoff/dry-run records cannot prove absence on the VM.
- Deferred credential creation and prepared three read-only VM inspection
  commands. Existing files, credentials, accounts and service state are retained.
- Direct read-only SSH returned connection-level Permission denied before any
  remote command ran. No VM-state conclusion or authentication-failure claim.
- Next: review existing metadata, safe JSON summary and service-unit inventory.

### 2026-10-25 - Confirm SeaweedFS installation and prepare private S3 credentials

- Recorded the user's confirmation after version, account and metadata checks;
  no raw output or numeric account IDs were supplied.
- Prepared a three-command root-managed S3 configuration batch with independent
  generated credentials, one-bucket scope and refusal to replace an existing file.
- Verified the permission format against SeaweedFS 4.48 authorization source and
  checked the existing File Service's head/create-bucket behavior.
- Local syntax and dry-run creation/refusal checks pass; this does not verify
  Linux ownership/mode or actual VM execution. No storage process was started.
- Next: review authentication-file creation and metadata results before preparing
  the loopback-only systemd unit.

### 2026-10-18 - Confirm live Kafka completion and resume storage

- Recorded supplied zero-missing-resource plan, eight successful service logins/
  cluster-admin denials, eight foreign-topic write denials, message roundtrip,
  foreign-group denial and final provisioning/checks PASS.
- Closed the Kafka operator setup checkpoint while keeping application runtime
  credential handoff, event flows, reboot recovery and release acceptance open.
- Resumed verified SeaweedFS 4.48 installation preparation; account creation now
  preserves/displays an existing identity. Bash syntax and documentation checked.
- Next task: obtain SeaweedFS binary/account/data-directory installation results.

### 2026-10-18 - Repair Kafka verifier's deprecated-option output failure

- Recorded supplied eight successful service login/cluster-admin denials and
  consume-check STOP; full live acceptance remains incomplete.
- Confirmed upstream Kafka 4.3.1 deprecated flags emit stdout notices; switched
  producer/consumer calls to command-config and command-property.
- Reproduced the bug in regression tests; all 19 cases pass after the fix.
  Guarded VM patch/source-equality/refusal checks and Bash syntax also pass.
- Next task: patch the existing VM helper and run verify before storage setup.

### 2026-10-18 - Provide full pasteable Kafka setup before storage

- Followed the user's explicit order: finish Kafka by pasting the full helper
  into Ubuntu, then resume SeaweedFS. No VM provisioning success is inferred.
- Added helper preflight/ACL progress messages and generated a guarded heredoc
  containing the exact helper source followed by apply execution.
- Validation: 18 local unittest cases, Python/Bash parsing, delimiter placement
  and embedded-source equality passed. Actual VM final PASS remains pending.
- Next task: obtain the complete Kafka setup/live-check result from the VM.

### 2026-10-18 - Verify SeaweedFS artifact; prepare system installation

- Recorded supplied matching SHA-256 and extracted SeaweedFS 4.48 linux amd64
  version/commit, preserving the exact verified staging path.
- Prepared binary installation, dedicated account and persistent-directory
  commands. Actual VM metadata, storage startup/authentication and persistence
  remain pending; Kafka VM apply clarification is still separate and open.
- Validation: supplied output review, Ubuntu account-option review, Bash syntax
  and 18 local Kafka helper tests passed. No app/runtime integration is claimed.
- Next task: obtain installation/account/data-directory results before S3 config.

### 2026-10-18 - Clarify local Kafka tests versus VM provisioning

- Confirmed both Kafka helper/test file paths and reran the 18 local unittest
  cases successfully. No implementation or VM configuration was changed.
- Corrected the evidence interpretation: an ambiguous "it passed" does not
  establish that the VM apply command ran. Await explicit VM final-PASS status.
- Next task: establish whether the VM helper needs to be uploaded/run; keep
  existing storage-preflight results and pending download batch intact.

### 2026-10-18 - Verify storage preflight and pin SeaweedFS download

- Recorded supplied x86_64, /dev/root disk usage (58G available) and empty
  intended-port listener inventory as verified preflight evidence.
- Pinned SeaweedFS 4.48 linux_amd64 archive and official SHA-256; documented a
  three-command download/integrity/extraction/version batch with no server startup.
- Validation: upstream release/assets/version-source review and local Bash syntax
  check. Actual VM artifact and runtime storage checks remain pending.
- Next task: collect the matching VM checksum/version before system installation.

### 2026-10-18 - Kafka batch acknowledged; advance to private file storage

- Recorded the user's successful bundled Kafka result without claiming raw or
  independently collected VM evidence. App runtime/event integration remains open.
- Reviewed the existing File Service S3 adapter and native SeaweedFS layout;
  prepared three read-only VM checks for architecture, disk and intended ports.
- Validation: checked command syntax/port allocation against the current local
  storage guide and application properties; reviewed official SeaweedFS S3 docs.
  VM preflight outputs and actual storage installation are pending.
- Next task: collect these preflight results before installing private storage.

### 2026-10-18 - Bundle remaining Kafka application provisioning

- Recorded user-confirmed post-SASL service state and controller/wrong-password
  denials; raw runtime counters were not supplied.
- Added scripts/azure_kafka.py and scripts/test_azure_kafka.py for eight topics,
  eight service identities, 35 exact ACLs and synthetic verification/cleanup.
  Existing cluster data/configuration and saved credentials are preserved.
- Validated 18 portable safety/workflow tests. Real VM provisioning, runtime
  credential handoff and application integration remain unverified/open.
- Next task: run the helper's three-command VM upload/plan/apply batch and record
  the actual results before moving to application runtime preparation.

### 2026-10-18 - Record administrator SCRAM login and prepare denial checks

- Recorded expected SASL activation and SCRAM administrator quorum as
  user-confirmed without raw output; no new runtime counters invented.
- Prepared service state, post-transition controller certificate denial and a
  connection-only wrong-password probe with preserved TLS/identity settings.
  The probe requires specific invalid-credential evidence and leaves saved
  passwords/client configuration unchanged. Unexpected diagnostics stay private.
- Local mocked checks passed correct rejection, refusal of unrelated failures/
  success/timeout, source preservation and missing-reference guards. Official
  Kafka 4.3.1 SaslAuthenticationException documentation was reviewed.
- Next: obtain service/controller/wrong-password check outputs.

### 2026-10-18 - Verify SASL artifact review and prepare controlled activation

- Recorded actual root:kafka 640 broker stage and root:root 600 administrator
  client metadata, complete intended SASL diff, and correct non-secret admin
  protocol/mechanism/provider/CA/hostname settings.
- Prepared protected installation, Kafka restart and a 90-second bounded quorum
  request using the SCRAM administrator with private cwd/log directory. Existing
  TLS checkpoint is retained; no rotation, format or application grant requested.
- Documentation checks confirm three commands, correct admin client path and one
  next task. Actual runtime SCRAM login and quorum output remain pending.
- Next: obtain activation/restart and SCRAM-authenticated quorum results.

### 2026-10-18 - Record SASL staging confirmation and prepare final artifact review

- Recorded stage/client creation and Kafka 4.3.1 parser/storage results as
  user-confirmed without raw output. New metadata/full diff remain unverified.
- Prepared stat on the two files, full before-scram diff, and a non-secret
  allowlist of administrator protocol/mechanism/provider/CA/hostname settings.
  Diff status 1 is expected; no credential values are selected by client grep.
- Documentation checks confirm three read-only commands and one current next
  task. No new runtime mutation/test or Phase 8 completion is claimed.
- Next: obtain staged metadata, complete diff and administrator settings.

### 2026-10-18 - Record SCRAM registration confirmation and stage SASL_SSL

- Recorded both technical SCRAM registrations and inventory as user-confirmed;
  raw outputs were not supplied. SASL listener activation remains pending.
- Prepared exclusive staged broker/admin-client files and a Kafka 4.3.1 parser
  inspection. Broker uses SCRAM over TLS; controller retains required mTLS.
  Only node/broker/admin technical identities are superusers; applications are not.
- Administrator client references its root-only password and trusts the public
  CA without receiving the node private key. Active config/checkpoint are retained.
- Local fixtures passed preservation/guards/reference separation; actual Kafka
  4.2.1 JAAS parser on Java 21 accepted both synthetic login strings. This does
  not establish VM Kafka 4.3.1 runtime authentication or Linux metadata.
- Next: obtain staged creation and Kafka 4.3.1 parser/storage outputs.

### 2026-10-18 - Record password-file confirmation and prepare SCRAM registration

- Recorded expected checkpoint/password creation and metadata as user-confirmed;
  raw output was not supplied. Prepared individual broker/admin registration and
  an authenticated non-secret inventory using the existing TLS bootstrap identity.
- Reviewed official Kafka 4.3 ConfigCommand source: --add-config-file loads Java
  properties directly, so SCRAM file values have no shell grouping brackets.
  Selected SCRAM-SHA-512 with 8192 iterations for the two technical identities.
- Passwords pass through stdin to a root CLI with private cwd/log directory,
  are excluded from argv/environment/terminal output, and are redacted from
  private failure diagnostics. Local mocked success/failure/invalid-input checks
  passed; Linux pipe/real Kafka mutations remain pending user VM execution.
- No listener activation, role/ACL grant, restart or format is requested.
- Next: obtain both registration summaries and credential inventory.

### 2026-10-18 - Verify controller/hostname denials and prepare SCRAM secrets

- Recorded supplied TLS 1.3 certificate-required alert 116 on controller 9093,
  hostname-mismatch error 62 on broker 9092 and completed checkpoint copy command.
- Prepared checkpoint cmp, independent VM-generated broker/admin password files,
  and metadata checks. Secrets are not printed; broker access is root:kafka 640,
  admin access root-only 600 in a 700 directory. Existing files are preserved.
- Local disposable checks passed hex length/distinctness, no newline/disclosure
  and existing/partial-state preservation. Unix mode operations were mocked;
  VM metadata remains pending. Official Kafka 4.3 SCRAM guidance was reviewed.
- No Kafka users, credentials, ACLs, listeners or service state are changed by
  secret preparation. Next: obtain checkpoint and password-file outputs.

### 2026-10-18 - Record broker denial confirmation and prepare remaining TLS probes

- Recorded expected service, loopback socket and broker no-certificate rejection
  results as user-confirmed; raw outputs/PID were not supplied.
- Prepared controller no-certificate and live wrong-hostname tests, followed by
  a non-overwriting protected configuration copy before SCRAM work. Actual probe,
  copy, checkpoint equality and metadata results remain pending.
- Reviewed official OpenSSL 3.0 hostname/abort options; validated three commands
  and one current next task. No local VM test, restart or credential change.
- Next: obtain controller/hostname denial and checkpoint results.

### 2026-10-18 - Verify live TLS quorum and prepare certificate denial check

- Recorded successful supplied SSL-client quorum status: existing cluster,
  leader 1, epoch 5, watermark 44177, zero lag/time, expected sole voter/directory
  and no observers. This establishes initial live positive connection evidence.
- Prepared read-only state/socket checks and a 10-second bounded TLS 1.3 test
  without a client certificate. Expected certificate-required rejection must be
  distinguished from timeout/refusal and server-only Verification: OK output.
- Reviewed OpenSSL 3.0 s_client docs for certificate default/verification/EOF
  handling and OpenJDK 21 source for TLS 1.3 CERTIFICATE_REQUIRED on empty client
  chains. Documentation checks confirm three commands and one next task.
- Service stability, socket exposure, negative TLS tests, scoped ACLs, SCRAM and
  full release acceptance remain pending; no additional runtime changes made.
- Next: obtain current state/bindings and missing-certificate rejection output.

### 2026-10-18 - Review cleaned TLS configuration and prepare activation

- Recorded supplied exact-fragment cleanup, refreshed parser/storage output with
  unchanged cluster/directory/node, and complete diff showing only intended
  listener cleanup and TLS/authorizer/provider additions. Other settings match
  the retained original configuration.
- Prepared the three-command activation batch: protected installation into the
  active path, Kafka-only restart, then TLS-authenticated quorum status using
  the existing bootstrap client identity and CA trust.
- Verified official Kafka 4.3 MetadataQuorumCommand source and KRaft docs for
  --command-config placement, AdminClient loading and describe --status output.
  Documentation checks confirm exactly three commands and one current next task.
- Activation and runtime evidence remain pending. Existing backup/data/PKI are
  retained; no format, SCRAM provisioning or complete security acceptance claim.
- Next: obtain activation/restart output and authenticated quorum status.

### 2026-10-18 - Verify explicit TLS client and clean identified listener fragments

- Recorded actual staged fragments ':9093', '//127.0.0.1:9093' and 'ER:PLAINTEXT',
  successful explicit bootstrap client creation, and root:kafka 640 on both
  staged broker and client configuration files.
- Prepared exact-match cleanup of only those three lines, followed by refreshed
  Kafka storage info/parser output and a full diff against the retained original
  backup. Cleanup aborts before writing on missing/duplicate expected fragments.
- Local fixtures verified byte preservation outside the known lines, including
  real listener values, unrelated comments/settings and password references;
  missing/duplicate cases were rejected without writes. VM cleanup is pending.
- Active configuration, original backup, initialized storage and service state
  are untouched by the requested batch. Live security acceptance remains open.
- Next: obtain staged cleanup, parser/storage output and complete diff.

### 2026-10-18 - Repair TLS bootstrap client creation after parser failure

- Recorded supplied ValueError from the custom all-lines dictionary reader.
  A selected line lacked '='; its actual content is not yet established. This
  attempt failed before file creation; subsequent metadata/diff were not supplied.
- Replaced the next batch with numbered source-line diagnostics, direct explicit
  TLS client generation and stat checks. Broker source, active configuration,
  original backup and data are retained. Diff review is still required before
  controlled activation; no unknown source line is automatically discarded.
- Reproduced the exact exception locally with a separatorless fixture. Corrected
  generation passed identity/trust/hostname/provider references, source retention
  and no-overwrite checks. Unix metadata calls were mocked, not claimed verified.
- VM recovery outputs and live TLS/ACL/SCRAM acceptance remain pending.
- Next: obtain offending-line diagnostics and corrected client creation/metadata.

### 2026-10-18 - Verify staged TLS parser and prepare bootstrap client review

- Recorded supplied root:kafka 750 secret directory and 640 password-file modes,
  successful staged configuration creation, and Kafka 4.3.1 parser/storage info
  preserving the expected cluster/directory/node identities without problems.
- Prepared a three-command client/review batch: exclusive root:kafka 640 TLS
  client configuration derived from staged settings, stat on both configuration
  files, and unified diff against the retained original backup. A normal diff
  status of 1 is expected; no secret values are read or printed by the diff.
- Reviewed Kafka configuration-provider and SSL client documentation. Local
  fixtures passed identity/trust/hostname/provider reference preservation,
  exclusion of broker properties, no overwrite and missing-setting rejection.
  Unix mode operations were mocked; VM metadata and live TLS are still required.
- Existing active configuration and backup are retained, no restart or credential
  provisioning is issued, and no live TLS/ACL or release completion is claimed.
- Next: obtain bootstrap client creation, file metadata and configuration diff.

### 2026-10-18 - Verify secret-file access and stage mutual-TLS bootstrap

- Recorded supplied Java alias/private-key/two-certificate readback using the
  password file, identical current/backup configuration and empty SCRAM inventory.
  Linux secret metadata remains unverified until the requested stat output.
- Prepared three VM commands: secret metadata, exclusive protected staged broker
  configuration, and Kafka storage info/parser inspection. Active configuration,
  original backup and initialized storage are preserved; no restart is requested.
- Selected a mutual-TLS bootstrap before SCRAM: encrypted/authenticated broker
  and controller, default-deny StandardAuthorizer, existing node certificate
  principal as the sole initial superuser, broker-only advertisement and bounded
  password provider. Per-service SASL_SSL identities/ACLs will follow separately.
- Reviewed official Kafka 4.3 SSL/listener/authorization/provider documentation.
  Local fixture checks passed preservation, replacement uniqueness, no overwrite
  and changed-base rejection. Unix metadata operations were simulated and no VM
  parser, live TLS, SCRAM authentication or ACL acceptance is claimed.
- Next: obtain secret metadata, staged creation and Kafka parser/storage outputs.

### 2026-10-18 - Prepare unattended keystore access and SCRAM inventory checks

- The user advanced after secret-file preparation without raw results; file
  creation, ownership/modes and runtime integration remain unverified.
- Added three read-only checks to the deployment guide: Java keystore access
  using the saved password file, current/backup byte comparison, and SCRAM user
  inventory before provisioning or changing security settings.
- Reviewed official Java 21 keytool options and Apache Kafka 4.3 SCRAM docs and
  ConfigCommand source. Inventory output exposes mechanisms/iterations, not
  passwords; existing identities will be preserved when planning configuration.
- No VM commands were executed locally, no runtime settings or accounts changed,
  and no live TLS/SCRAM/ACL result is claimed. Actual VM outputs are the next gate.
- Next: obtain the three read-only verification outputs.

### 2026-10-17 - Verify broker preflight and prepare protected keystore password

- Recorded actual listener/node/data settings, active/running PID 709 with zero
  restarts, and root:kafka 640 on active/before-auth backup configuration files.
- Prepared a 3-command secret-file batch: root-managed directory, hidden capture
  with OpenSSL integrity verification and exclusive file creation, then metadata
  checks. The password is not placed in arguments, echoed or written with a newline.
- Reviewed Kafka 4.3 DirectoryConfigProvider documentation/source. A bounded
  provider reference is planned; plaintext secret contents are protected by file
  permissions, not claimed encrypted by this storage mechanism.
- Synthetic local checks passed exact storage, no secret output, wrong/empty
  rejection and preservation of existing files. Windows owner/mode mocks do not
  establish Linux permissions; the VM metadata check remains required. All
  disposable test material was removed; no broker runtime changes were made.
- Next: obtain the protected password-file preparation batch results.

### 2026-10-17 - Verify corrected runtime keystore and prepare broker preflight

- Recorded actual root:kafka 640/5780-byte runtime metadata and successful Java
  readback as kafka, with the expected alias, private-key entry and two-certificate
  chain. Supplied certificate identities, validity, SANs/usages and CA constraints
  match the earlier issuance. Public SHA-256 fingerprints are recorded in the host
  guide for later live-identity comparison.
- Prepared a non-secret configuration allowlist, systemctl state inspection and
  active/before-auth backup metadata checks before modifying broker configuration.
- Reviewed official Kafka 4.3 broker/listener documentation. PKCS12 keystores and
  PEM trust files are supported; security configuration and runtime checks remain
  pending and existing data/configuration are retained.
- Next: obtain the three broker preflight outputs before preparing TLS/SCRAM edits.

### 2026-10-17 - Identify runtime keystore filename mismatch and prepare recovery

- Recorded actual diagnostic output: staging .p12 is root:root 600 and 5780
  bytes; runtime directory is root:kafka 750; runtime inventory contains .p1
  instead of the expected .p12 filename.
- Prepared a three-command recovery batch: install the verified staging file
  at the correct path, verify root:kafka 640/5780 bytes, and inspect it as kafka
  with Java keytool. The differently named .p1 remains untouched.
- Source keys/certificates and additional source files are retained. No new
  credentials, broker configuration or live TLS acceptance is claimed.
- Next: obtain installation/metadata/Java readback results for the corrected path.

### 2026-10-17 - Diagnose missing runtime keystore after failed stat

- Recorded supplied VM evidence: stat cannot find /etc/kafka/tls/kafka-node.p12.
  Runtime installation is unverified despite the earlier acknowledgement.
- Stopped the prior verification sequence at its failed first command; no cmp
  equality or runtime Java-access result is claimed.
- Prepared three independent read-only diagnostics: staging keystore metadata,
  runtime directory metadata and shallow file listings of both locations.
- Next: obtain all three diagnostic outputs and recover/install the existing
  keystore based on the actual paths, retaining the existing keys/certificates.

### 2026-10-17 - Confirm runtime keystore copy and switch to three-command batches

- Recorded the user's confirmation that the runtime node keystore was installed;
  destination metadata/access and byte comparison are not yet verified.
- Adopted the user's new instruction: batches of three commands with purpose,
  reason and expected output, without explaining individual flags.
- Prepared stat, cmp and keytool as kafka to verify the newly installed file.
  Java readback uses /var/lib/kafka as its working directory, matching the service
  and avoiding the SSH user's restricted home. These checks do not export key data.
- Next: obtain results of the three-command runtime keystore verification batch.

### 2026-10-17 - Confirm Java keystore inspection and outline remaining deployment

- Recorded the user's confirmation of the expected alias, PrivateKeyEntry and
  certificate chain length two; no raw Java listing was supplied.
- Prepared installation of the encrypted node keystore with root:kafka 640,
  retaining staging material and leaving the CA signing key root-only.
- Reviewed the host preparation, pipeline registration state and Phase 8 exits.
  Added a six-stage remaining-work estimate totalling 20-35 focused hours;
  access/DNS waits and application fixes may extend elapsed time.
- Kept live TLS, storage integration, application/runtime setup, HTTPS, pipeline
  implementation and workflow/denial/reboot/rollback acceptance open. The known
  rescheduled-booking retry issue is still an explicit release gate.
- Next: install the verified node keystore in Kafka's runtime TLS directory.

### 2026-10-17 - Confirm OpenSSL keystore inspection and prepare Java readback

- Recorded the user's confirmation of the expected MAC/structure summary and
  successful completion; no raw output or secret was supplied.
- Prepared keytool -list -v with explicit PKCS12 type, staging path and node
  alias. Reviewed the listing options against Oracle's Java 21 documentation.
- Expected evidence is alias sahha-kafka-node, PrivateKeyEntry and chain length
  two. This read-only listing displays public certificate metadata, not key data.
- Next: obtain the VM's Java keystore listing result.

### 2026-10-17 - Confirm keystore export and prepare integrity/structure readback

- Recorded the user's confirmation of the expected PKCS#12 export completion;
  no raw output or secret was supplied.
- Prepared openssl pkcs12 -info -noout against the staged keystore, retaining
  default integrity verification and prompting privately for the export password.
- The documented options print structure/algorithms while suppressing certificate
  and private-key output. Existing local export/read validation remains separate
  from the still-pending VM keystore inspection.
- Next: obtain the VM's non-secret PKCS#12 integrity/structure summary.

### 2026-10-17 - Confirm Kafka CA read access and prepare node keystore export

- Recorded the user's confirmation of the expected CA subject/issuer output
  when reading the runtime copy as the kafka OS account; no raw output supplied.
- Prepared password-protected PKCS#12 export from the existing node key and
  certificate with the public CA chain. The output stays in root-only PKI staging
  until validated and installed with explicit runtime permissions. No keys are
  regenerated and the CA signing key is not included.
- Reviewed official OpenSSL 3.0 export semantics. Disposable local checks with
  OpenSSL 3.6.0 and Java 21 passed export, integrity read, alias/private-key entry,
  chain length two and wrong-password rejection. Removed all test material and
  retained only validation metadata; a child-only OPENSSL_CONF bypassed a stale
  local PostgreSQL setting without changing the global environment.
- Next: obtain the VM's interactive PKCS#12 export completion result; keep its
  password private for later Kafka configuration.

### 2026-10-17 - Confirm runtime CA metadata and prepare Kafka-account readback

- Recorded the user's confirmation of root:kafka 640 on /etc/kafka/tls/ca.crt;
  raw output was not supplied.
- Prepared OpenSSL x509 readback as the kafka OS account, selecting the copied
  public certificate and printing only its subject and issuer. Reviewed printing
  options against official OpenSSL 3.0 documentation.
- This checks effective read access and parsing, not a live Kafka TLS connection.
- Next: obtain the Kafka-account CA certificate readback result from the VM.

### 2026-10-17 - Prepare runtime CA certificate metadata verification

- The user advanced after the public CA installation command without supplying
  its output. Prepared read-only stat of /etc/kafka/tls/ca.crt.
- Expected destination metadata is root:kafka 640; copy completion, metadata
  and certificate readback remain unverified at this handoff.
- Next: obtain the VM's runtime CA certificate ownership and permission result.

### 2026-10-17 - Confirm runtime TLS directory and prepare public CA installation

- Recorded the user's confirmation of root:kafka 750 on /etc/kafka/tls;
  the directory verification output was not pasted.
- Prepared install of the public CA certificate to /etc/kafka/tls/ca.crt with
  root:kafka 640. The Kafka group can read it; only root can modify it. The
  private CA signing key stays in the root-only PKI directory.
- Reviewed Kafka 4.3's official TLS guidance for CA trust and runtime material.
  No certificate copy, configured truststore or live TLS result is claimed yet.
- Next: install the public CA certificate in Kafka's runtime TLS directory.

### 2026-10-17 - Prepare runtime TLS directory metadata verification

- The user advanced after the /etc/kafka/tls creation command without supplying
  its output. Prepared read-only stat to establish the actual directory state.
- Expected owner/group/mode is root:kafka 750; no directory metadata is marked
  verified and no TLS material is installed at this handoff.
- Next: obtain the VM's /etc/kafka/tls ownership and permission result.

### 2026-10-17 - Verify private PKI modes and prepare Kafka runtime TLS directory

- Recorded actual supplied metadata: root:root 700 on the PKI directory,
  root:root 600 on both private keys and root:root 644 on both public certificates.
- Prepared sudo install -d -o root -g kafka -m 750 /etc/kafka/tls, using the
  established host-directory creation pattern. Root owns configuration writes;
  the Kafka group receives read/traverse permission. CA signing material stays
  in the separate root-only PKI directory.
- No VM directory-creation result or runtime TLS acceptance is claimed yet.
- Next: create the Kafka runtime TLS directory and obtain its metadata.

### 2026-10-17 - Record hostname rejection and prepare TLS-file permissions check

- Recorded the user's confirmation of the expected negative-hostname error;
  the precise error text was not pasted. The planned certificate-file checks
  are complete by user confirmation, not live TLS verification.
- Prepared one read-only stat command covering the protected PKI directory,
  CA/node private keys and public certificates. This establishes current modes
  before separate runtime files are prepared; CA signing-key access stays root-only.
- Next: obtain the PKI ownership and permission metadata from the VM.

### 2026-10-17 - Confirm client-purpose verification and prepare hostname denial

- Recorded the user's confirmation of the expected OK result for strict TLS
  client-purpose verification; no raw output supplied.
- Added a read-only negative test using -verify_hostname wrong-host.invalid,
  outside the inspected certificate SANs. The expected result is hostname
  mismatch and verification failure, rather than OK.
- Next: obtain the VM's expected hostname-mismatch rejection.

### 2026-10-17 - Confirm IPv6 certificate identity and prepare client-purpose check

- Recorded the user's confirmation of the expected OK result for strict chain,
  TLS server-purpose and ::1 identity verification; no raw output supplied.
- Added the read-only -purpose sslclient verification to the host guide and
  reviewed its clientAuth/key-usage requirements against OpenSSL 3.0 documentation.
- Next: obtain the VM's strict TLS client-purpose certificate verification result.

### 2026-10-17 - Confirm IPv4 certificate identity and prepare IPv6 check

- Recorded the user's confirmation of the expected OK result for the strict
  TLS server certificate check with -verify_ip 127.0.0.1; no raw output supplied.
- Added the equivalent read-only ::1 IP SAN verification to the host guide.
  The syntax follows the previously reviewed OpenSSL 3.0 -verify_ip option.
- Next: obtain the VM's IPv6 loopback certificate verification result.

### 2026-10-17 - Confirm localhost certificate verification and prepare IPv4 check

- Recorded the user's confirmation of the expected OK result for strict chain,
  TLS server-purpose and localhost identity verification. No raw output was
  supplied; no runtime TLS/authentication acceptance is claimed.
- Added the next read-only command to the host guide using -verify_ip 127.0.0.1.
  Reviewed its IP SAN semantics against official OpenSSL 3.0 documentation.
- Next: obtain the VM's IPv4 loopback certificate verification result.

### 2026-10-17 - Resume manual VM deployment at certificate verification

- Confirmed the saved Kafka certificate checkpoint and the still-open Phase 8
  exit criteria from the current scope, plan and Azure deployment guide.
- Rechecked the next read-only verification command against official OpenSSL 3.0
  documentation. Corrected the guide's description of -CAfile: it supplies the
  trusted CA and does not disable default CA directories/stores by itself.
- Retained existing certificate/key/storage state and the command-by-command
  workflow. No resumed-session VM result or runtime TLS acceptance is claimed.
- Next: obtain the VM's strict certificate-chain, TLS server-purpose and
  localhost identity verification result.

### 2026-10-14 - Repair attestation font compatibility in the phone viewer

- Inspected the user's latest Downloads screenshot: only the two edited lines
  have incorrect glyphs. The previous desktop-only validation did not establish
  compatibility with that viewer; the earlier _corrige PDF is superseded.
- Rebuilt those lines from the unchanged source with a fully embedded TrueType
  font and standard WinAnsi encoding. Saved a fresh attachment named
  Mohamed_Fares_JEBALI_attestation_final.pdf in Downloads.
- Verified the complete embedded font program, both city replacements, removal
  of the HR-director title, every other text line and identical pixels outside
  the edited regions. The original source hash is unchanged.
- Rendered and extracted text with MuPDF and independent PDFium, installed only
  under ignored document-tools. Visually inspected the independent result.
  Actual phone rendering is not claimed as tested. Private validation is in
  infrastructure/.state/pdf-correction/mobile-repair/validation.json.
- Next: resume the prepared read-only Kafka certificate verification on the VM.

### 2026-10-14 - Correct the supplied internship attestation

- Replaced Monastir with Tunis in the address and place-of-issue line of the
  supplied Downloads/Mohamed Fares JEBALI.pdf.
- Removed the full HR-director/administration title while preserving the
  signature/stamp label, date line, logo, body and remaining layout.
- Saved Downloads/Mohamed Fares JEBALI_corrige.pdf; the original hash is unchanged.
- Verified the one-page result, searchable replacement text, removed title and
  preservation of every other text line. Unaffected regions are pixel-identical;
  visually reviewed the corrected page. Private validation is stored in
  infrastructure/.state/pdf-correction/validation.json.
- Next: resume the prepared read-only Kafka certificate verification on the VM.

### 2026-10-14 - Stop the running local Sahha project

- Stopped the recorded Vite process and all twelve managed native backends using
  the ownership-aware runner. Verified executable/config identities before
  shutting down the session Redis and SeaweedFS helpers. The recorded Kafka JVM
  and its batch launcher were already stopped; no unrelated process was adopted.
- Validation: every managed application reports DOWN/unmanaged; no listeners
  remain on frontend/backend or Redis/Kafka/storage helper ports. Private shutdown
  evidence is under infrastructure/.state/local-run. Database/object/broker data,
  logs and the pre-existing PostgreSQL Windows service are retained.
- Next task remains the saved manual VM Kafka certificate chain/server-purpose/
  localhost identity check when the user resumes. No application or Azure change.

### 2026-10-14 - Use internship wording and remove the academic-supervisor field

- Changed both graduation/degree cover headings to Engineering Internship Report
  and Engineering Internship using native opaque shapes over embedded wording.
  Removed the academic-supervisor field from the current cover, administrative
  JSON and English source; updated the baseline generator footer and first-cover
  structure exception to preserve the requested omission on regeneration.
- Generated current PDF/Word copies ending in _ESPRIT_Internship and updated
  the deliverable index. Original template and earlier report files are retained.
- Validation: exact 30 PDF pages/bookmarks, all 29 body pages identical in text
  and pixels, Word body XML unchanged, editable replacement headings and filled
  fields present, unwanted text absent from current PDF/Word text. Cover bounds,
  native masks/section structure and original/baseline hashes pass. Rendered cover
  visually confirms both old raster headings are covered. No runtime/VM changes.
- Next task remains the saved manual VM Kafka certificate chain/server-purpose/
  localhost identity verification.

### 2026-10-14 - Apply the supplied ESPRIT third-page cover

- Located Downloads/Page Garde Rapport Stage(Ang).docx and reused its third-page
  artwork, logo and anchored text-box geometry. Personalised the English Sahha
  report's first page with confirmed student/company/supervisor details and dates.
  Retained the unsupplied academic supervisor as a placeholder and used the
  company name/contact information in the company-logo area.
- Created current PDF and editable Word copies ending in _ESPRIT, extracted
  artwork/geometry, a reproducible cover script and separate validation evidence.
  The isolated read-only Word renderer stalled; closed only that automation
  instance and used native source XML/artwork instead. User Word windows and the
  original template are retained. Updated the document index and regeneration guide.
- Validation: 30 PDF pages/bookmarks; every body page 2–30 has identical text and
  pixels. Word body XML is unchanged; six native cover objects and ten diagrams
  have valid relationships and all filled cover fields are present. Source and
  baseline PDF/Word hashes are unchanged. Cover/page bounds and section ordering
  pass; the rendered PDF cover was inspected. Word pagination remains unverified.
- Next task remains the saved manual VM Kafka certificate chain/server-purpose/
  localhost identity check. No application or VM change was made.

### 2026-10-13 - Start Sahha locally and verify the running stack

- Started Vite and all twelve managed native backend services using existing
  current packaged JARs. PostgreSQL was already running; reused its databases
  and SeaweedFS's retained object/filer state. Enabled the documented event
  publishers/consumers; disabled the synthetic clean hook for this session.
- Windows denied Memurai service control, so started a user-owned loopback Redis
  process with bounded disposable-cache settings. Recovered native Kafka by
  clearing read-only attributes on 168 recovery files, retaining previous
  attribute metadata. A subsequent Windows index-renaming failure required
  runtime-only cleaner/retention overrides. No manual data deletion or reformat.
  Kafka listeners are restricted to loopback; quorum leader 1 has zero lag.
- Validation: all twelve services have liveness/readiness/aggregate UP; 108
  operational checks pass. Real-adapter frontend login renders HTTP 200 with no
  runtime errors, and its Gateway session route returns unauthenticated 401.
  Private runtime evidence is under infrastructure/.state/local-run and native.
  Backend source/JAR freshness was checked; no fresh build or full business-flow
  acceptance is inferred from these startup and read-only checks.
- Next task remains the saved manual VM Kafka certificate chain/server-purpose/
  localhost identity check when the user resumes VM setup. No Azure changes.

### 2026-10-12 - Translate the complete report and diagrams into English

- Created the English 30-page report PDF, editable Word and Markdown source.
  Translated all chapters, tables, captions, ten diagrams, headers and metadata;
  kept confirmed personal details, period, project scope and dated evidence.
- Retained French sources/artifacts and saved validation_fr.json. English vector
  and Word illustrations use diagrams/en. Updated the document index in English
  and added --report-only to avoid rewriting the journal open in the user's viewer.
- Validation: exact 30-page PDF, 30 bookmarks, 29 Word breaks and ten embedded
  illustrations. All source paragraphs/headings/table cells are present in PDF
  and Word. Translation preserves chapter/block structure, table shapes/numbers,
  diagram identities and reference URLs. SVG language/XML/fonts, layout bounds,
  administrative details and existing journal/template preservation pass.
  French PDF/Word hashes are unchanged. Reviewed the complete montage and eight
  detailed pages including the cover, permissions, files, results and deployment.
  Word pagination remains editor-dependent; the PDF is the 30-page reference.
- Next task: the saved read-only Kafka certificate chain/server-purpose/localhost
  identity check when the user resumes VM setup. No application or VM changes.

### 2026-10-12 - Fill student name and class

- Filled Mohamed Fares Jebali and class 4SAE2 in the English journal, French
  PDF/Word report and editable sources; retained level 4SAE and ID 211JMT4937.
  Updated author metadata and the README; the latest journal filename includes
  the student's name so previously opened copies can remain untouched.
- Validation: ten administrative values rendered across all three deliverables,
  student-name placeholder removed, author metadata verified, exact 30/6 page
  counts, 45 dated entries, ten diagrams and template/supervisor preservation.
  Both rendered covers were visually inspected. Academic supervisor and
  academic-year confirmation remain open; supervisor assessment is untouched.
- Next task remains the prepared read-only VM Kafka certificate chain/server-
  purpose/localhost identity verification. No application or VM changes.

### 2026-10-12 - Assign confirmed company supervisor and contact details

- Filled Zouaii Tarek as the company supervisor and assigned
  Zouaii.tarek@gmail.com and 97 889 425 to his contact fields in the journal and
  French PDF/Word report. Company phone 29 586 525 remains unchanged. Updated
  administrative JSON, current Markdown sources and README; removed contact
  ownership placeholders. Student and academic supervisor names remain open.
- Generated the journal with a _211JMT4937_supervisor_EN.pdf suffix to retain
  the previously opened version without closing the user's viewer.
- Validation: eight administrative values rendered in all three deliverables;
  clipped-field checks confirm the supervisor name/email/phone positions. Exact
  30/6 page counts, 45 dated entries, ten diagrams, layout bounds and original/
  supervisor preservation pass. Both updated covers were visually inspected.
- Next task remains the prepared read-only VM Kafka certificate chain, server
  purpose and localhost identity check. No application or VM change was made.

### 2026-10-12 - Fill supplied internship identity and company details

- Filled Peregrine IT, Rue Sidi Abd Dayem, 5090 Bekalta, company phone
  29 586 525, student ID 211JMT4937 and level 4SAE in the current English journal
  and French PDF/Word report; retained the two-month 15/07/2026-15/09/2026 period.
  Added editable administrative JSON and updated the Markdown sources and README.
- Recorded Zouaii.tarek@gmail.com and 97 889 425 under a neutral contact label
  pending owner clarification. Student and supervisor names remain placeholders;
  supervisor assessment, stamp and signature are untouched. Replaced only the
  preprinted default level in the copy, leaving the original template unchanged.
- The previous English PDF is open and locked; generated a personalized PDF
  with the student's ID in its filename without closing the user's viewer.
- Validation: generator passes all seven supplied administrative values in the
  journal PDF, report PDF and Word, exact 30/6 page counts, 45 daily dates, ten
  diagrams, layout bounds and original/supervisor preservation. Both updated
  covers were visually inspected. No application or cloud tests are inferred.
- Next task: the existing read-only VM Kafka certificate chain/server-purpose/
  localhost identity verification when the user resumes the VM setup.

### 2026-10-12 - English journal for the full two-month internship period

- Replaced the provisional 40-day French journal as the current deliverable with
  a six-page English PDF and editable Markdown covering 15/07/2026-15/09/2026.
  All 45 Monday-Friday dates use dd/mm/yyyy. Added one continuation page and
  labelled the duration two months in response to the user's clarification.
- Aligned the French report's cover dates and documented the schedule assumption.
  Daily allocation is a retrospective draft; unspecified holidays/absences and
  personal fields are not invented. Later VM installation and acceptance work
  are excluded from the dated journal. Original French drafts remain references.
- Validation: generator passes 30 report pages, six journal pages, 45 sequential
  dates with complete weekday coverage, text/cell bounds, ten diagrams and Word
  structure. Original SHA-256, supervisor pages and cover signature are unchanged.
  Rendered English cover and first/last daily pages were visually inspected.
- Next task: the prepared read-only VM Kafka certificate chain/server-purpose/
  localhost identity check. No application, service or cloud change was performed.

### 2026-10-12 - Clarify the journal template's manual-completion wording

- Rechecked page 5 of the original Downloads journal after the user's question.
  The exact wording is "mandatory: completed manually, then scanned"; the word
  "handwritten" is absent. Corrected the stronger interpretation in these notes
  and the internship README. No school policy beyond this text is established.
- Validation: original-PDF text extraction and documentation whitespace checks.
  Generated journal/report contents are unchanged. The sole next VM task remains
  the prepared read-only Kafka certificate chain/server-identity check.

### 2026-10-12 - Internship journal and 30-page report; save verified PKI checkpoint

- Recorded supplied Kafka certificate inspection: intended subject/issuer,
  2026-10-12 to 2027-10-12 validity, local SANs, critical endpoint/key constraints
  and server/client TLS usages pass inspection. Prepared chain/server-name check
  as the sole next manual VM step; no broker/runtime change or reformat.
- Created the French internship dossier under docs/internship, including the
  original-template journal copy, 40 detailed daily drafts, a 30-page report,
  editable Word/Markdown, ten diagrams and validation metadata. Added the local
  scripts/build_internship_documents.py generator, using ignored local libraries.
- Documented real V1 scope, dated validation evidence, architectural delivery
  design and remaining acceptance. Unknown dates/identity remain placeholders;
  daily scheduling is retrospective/provisional, not certified attendance.
- Validation: generated-artifact page/day/diagram counts and overflow checks,
  original SHA-256 preservation, unchanged supervisor pages, Word structure,
  vector XML/font portability and rendered visual review pass. Every source
  heading/paragraph is present in the PDF; the cover signature area is unchanged.
  Whitespace, Python syntax, source references and the single VM resume-step
  check pass. No application
  or cloud validation is inferred from these document-only checks.

### 2026-10-12 - Signing-command result confirmed; inspect the VM certificate

- Recorded user-confirmed expected issuance-command result without claiming
  captured certificate contents or passed VM chain/address checks.
- Next task: inspect the issued node certificate's identity, issuer, lifetime,
  endpoint constraints, TLS usages and local SANs using OpenSSL x509.
- Validation: user confirmation and documentation checks. VM certificate
  inspection/chain/address checks and Kafka runtime security remain pending.

### 2026-10-12 - Kafka CSR verifies; validate and prepare endpoint issuance

- Recorded user-confirmed CSR signature and intended subject.
- Prepared private-CA issuance with a 365-day lifetime, copied local SANs,
  explicit endpoint-only usages and key identifiers; existing keys are retained.
- Validation: OpenSSL 3.0 docs/3.0.13 source review plus a disposable local
  OpenSSL 3.5.4 synthetic issuance check covering strict TLS purposes, three
  addresses, CA constraint override and wrong-hostname denial. Cleanup passed.
- Next task: issue kafka-node.crt on the VM; actual VM certificate/chain/address
  verification and all Kafka runtime security changes remain pending.

### 2026-10-12 - Verify Kafka's certificate request before CA signing

- Recorded continuation after CSR creation instructions without claiming a
  captured successful creation result.
- Next task: OpenSSL req -verify -noout -subject on kafka-node.csr.
- Validation: documentation checks only. Request signature/name and subsequent
  certificate/runtime security work remain pending user evidence.

### 2026-10-12 - Kafka node key validates; prepare its certificate request

- Recorded user-confirmed key consistency after corrected-path metadata passed.
- Next task: create the node CSR with SHA-256, CN=sahha-kafka-node and local
  DNS/IP SANs before verification and CA issuance.
- Validation: user confirmation, OpenSSL 3.0 primary-source req/SAN references
  and documentation checks. CSR/certificate creation and runtime TLS remain pending.

### 2026-10-12 - Corrected node-key metadata passes; check key consistency

- Recorded user-confirmed root:root 600, nonzero metadata at kafka-node.key.
- Next task: OpenSSL pkey -check -noout on that existing key before its CSR.
- Validation: user confirmation and documentation checks. Key consistency,
  endpoint certificate creation and broker security remain pending.

### 2026-10-12 - Verify Kafka node-key metadata after filename correction

- Recorded acknowledgement of the rename instructions without claiming a
  verified destination or file metadata.
- Next task: stat the intended .key path for root:root 600 and nonzero size.
- Validation: documentation checks only; corrected-path metadata, key consistency
  and subsequent certificate/runtime security work remain pending.

### 2026-10-12 - Correct the Kafka node-key filename without regenerating it

- Recorded supplied genpkey output path ending in .ke and repeated missing-file
  errors for the intended .key path.
- Next task: mv -n the generated .ke file to .key, then resume metadata and
  key-consistency checks after the filename correction.
- Validation: supplied command/output review and documentation checks. Rename
  outcome and node-key metadata/validity remain pending user evidence.

### 2026-10-12 - Inspect Kafka node-key metadata before certificate creation

- Recorded continuation after node-key generation instructions without claiming
  successful creation or verified private-key metadata.
- Next task: stat kafka-node.key for root:root 600 and a nonzero byte size.
- Validation: documentation checks only. Node-key metadata/consistency and
  endpoint certificate/runtime security work remain pending user evidence.

### 2026-10-12 - CA verification passes; prepare Kafka's separate endpoint key

- Recorded user-confirmed ca.crt: OK self-signature/current-time validation.
- Next task: generate RSA 4096-bit kafka-node.key in root-only staging before
  certificate-request creation; retain ca.key solely for CA signing.
- Validation: user confirmation and documentation checks. Node key/certificate
  creation and broker TLS/authentication remain pending.

### 2026-10-12 - CA-certificate settings verified; check the self-signature

- Recorded supplied subject/issuer, exact validity dates and both critical
  CA/signing extensions; certificate creation and inspected settings pass.
- Next task: OpenSSL verify -CAfile ca.crt -check_ss_sig ca.crt to check the
  certificate's self-signature and current validity without changing trust stores.
- Validation: supplied certificate output, OpenSSL 3.0 primary-source reference
  and documentation checks. Signature validation and Kafka TLS/auth remain pending.

### 2026-10-12 - Inspect the Kafka CA certificate after generation handoff

- Reviewed the user's supplied certificate-generation command against the
  planned CA settings without claiming a captured successful generation result.
- Next task: OpenSSL x509 inspection of subject, issuer, dates and CA/key-usage
  extensions; verify the self-signature separately afterwards.
- Validation: command review, OpenSSL 3.0 primary-source reference and
  documentation checks. Certificate output and Kafka TLS/auth remain pending.

### 2026-10-12 - CA-key consistency verified; create the public CA certificate

- Recorded user-confirmed Key is valid result for the existing protected key.
- Next task: create ca.crt with explicit CA constraints/signing usage, SHA-256
  and 3650-day validity; inspect the resulting certificate afterwards.
- Validation: user confirmation, OpenSSL 3.0 primary-source references and
  documentation checks. Certificate creation and Kafka TLS/auth remain pending.

### 2026-10-12 - CA-key metadata verified; check key consistency

- Recorded user-confirmed root:root 600, nonzero CA-key file metadata.
- Next task: OpenSSL pkey -check -noout to validate key consistency privately.
- Validation: user confirmation, OpenSSL 3.0 primary-source reference and
  documentation checks. Key consistency and certificate/broker work remain pending.

### 2026-10-12 - CA-key generation confirmed; verify file metadata

- Recorded user-confirmed expected completion of the key-generation command.
- Next task: stat the resulting key for root:root 600 and nonzero byte size.
- Validation: user confirmation and documentation checks; file metadata,
  cryptographic validity, certificates and Kafka TLS/auth remain pending.

### 2026-10-12 - CA-key metadata check finds no file; return to generation

- Recorded supplied stat failure: /etc/sahha/kafka-pki/ca.key does not exist.
  The cause is unestablished; key generation is not marked complete.
- Next task: run the RSA 4096-bit OpenSSL genpkey command and inspect its result
  before continuing file-permission or key-validity checks.
- Validation: user-supplied missing-file error and documentation checks. No
  broker configuration, certificate or credential changes are verified.

### 2026-10-12 - Check Kafka CA-key metadata without displaying the key

- Recorded continuation after key-generation instructions without claiming
  successful generation or verified private-key contents.
- Next task: stat the CA-key file for root:root 600 and a nonzero byte size;
  cryptographic validity requires a subsequent OpenSSL check.
- Validation: documentation checks only. VM key metadata remains pending.

### 2026-10-12 - Private Kafka PKI directory verified; generate the CA key

- Recorded supplied directory listing: root:root 700 and empty apart from .
  and ..; no existing key/certificate files to replace.
- Next task: generate RSA 4096-bit ca.key in the protected directory, followed
  by a metadata check that does not disclose key contents.
- Validation: supplied directory output, OpenSSL 3.0 primary-source reference
  and documentation checks. Key generation and broker TLS/auth remain pending.

### 2026-10-12 - Inspect the private Kafka PKI directory before generating keys

- Recorded continuation after directory-creation instructions without claiming
  verified ownership, mode or empty contents.
- Next task: sudo ls -la /etc/sahha/kafka-pki to inspect permissions and existing
  files before any CA-key generation.
- Validation: documentation checks only; VM directory evidence remains pending.

### 2026-10-12 - OpenSSL available; private Kafka PKI directory next

- Recorded supplied OpenSSL executable/library version 3.0.13 output.
- Next task: create root:root 700 /etc/sahha/kafka-pki for future CA private-key
  material. Public certificate distribution will be handled separately.
- Validation: supplied tooling output and documentation checks. Directory/key/
  certificate generation and broker security configuration remain pending.

### 2026-10-12 - Kafka backup matches; check certificate tooling

- Recorded user-confirmed byte-for-byte backup match before broker security edits.
- Reviewed Apache Kafka 4.3 TLS/SCRAM guidance and kept authentication/ACL work
  pending. Next task: read OpenSSL's installed version before certificate setup.
- Validation: user-confirmed cmp result, primary-source security guidance and
  documentation checks. No key generation, credentials or broker changes yet.

### 2026-10-12 - Compare Kafka backup with the working configuration

- Recorded acknowledgement of the non-overwriting backup step without claiming
  successful copy output or verified backup contents.
- Next task: use cmp to verify the backup matches the active configuration;
  investigate a difference or read error before authentication edits.
- Validation: documentation checks only. Backup comparison and Kafka security
  implementation remain pending user evidence; no restart or credential change.

### 2026-10-12 - Agent starts correctly; resume Kafka authentication preparation

- Recorded user confirmation of agent 5.279.0 startup under the deployment
  identity. Registration/service installation remain deferred until host readiness.
- Next task: preserve the working Kafka configuration with a metadata-preserving,
  non-overwriting backup before authentication and per-service permission edits.
- Validation: user-confirmed version output and documentation checks. Backup,
  Kafka client security, full agent job readiness and application deployment open.

### 2026-10-12 - Extracted files verified; agent startup/version check next

- Recorded user-confirmed directory mode 700 and setup/listener modes 755 under
  the deployment account. Agent extraction/file metadata checks pass.
- Checked the pinned source's version-only exit path. Next task: run the listener
  with --version as sahha-deploy using the agent directory as working directory.
- Validation: user-confirmed file metadata, primary-source command verification
  and documentation checks; runtime startup, dependencies and registration open.

### 2026-10-12 - Check extracted agent files and private directory metadata

- Recorded continuation after extraction without inventing a successful tar
  exit status. The previously confirmed archive checksum remains valid evidence.
- Next task: stat the agent directory, config.sh and bin/Agent.Listener to check
  file presence, deployment ownership and preserved private-directory mode.
- Validation: documentation formatting checks. VM file metadata and runtime/
  dependency readiness remain unverified; no registration is claimed.

### 2026-10-12 - Agent checksum matches; private extraction next

- Recorded user confirmation that the archive SHA-256 matches the pinned official
  release value. Archive integrity passes from that confirmation.
- Next task: extract as sahha-deploy with GNU tar --no-overwrite-dir, preserving
  the existing directory's ownership/permissions while unpacking agent files.
- Validation: user-confirmed checksum, GNU tar option documentation and formatting
  checks. Extraction, runtime/dependency checks and registration remain pending.

### 2026-10-12 - Agent download reported; archive integrity check next

- Recorded user-reported download completion without inventing transfer output
  or an exit status. Kept extraction gated on a matching published SHA-256.
- Next task: compute the downloaded archive's SHA-256 as sahha-deploy and compare
  it with the official pinned 5.279.0 release value.
- Validation: documentation checks; checksum evidence and all agent execution,
  dependency and registration checks remain pending.

### 2026-10-12 - Agent directory verified; supported agent package pinned

- Recorded user-confirmed deployment ownership and mode 700 for the agent path.
- Checked current Microsoft version-5 support guidance and official release
  metadata/API: pinned stable 5.279.0 Linux x64 with its published SHA-256.
- Next task: download the pipelines-agent archive as sahha-deploy, then compare
  SHA-256 before unpacking. Registration remains deferred until host readiness.
- Validation: user-confirmed directory metadata, primary-source OS/package/hash
  verification and documentation checks. No VM download or agent runtime pass yet.

### 2026-10-12 - Verify private agent directory before package preparation

- Recorded continuation after the private-directory mkdir instructions without
  treating it as verified ownership or permissions.
- Next task: inspect the agent directory with stat, expecting deployment-account
  ownership and mode 700 before placing agent files there.
- Validation: documentation formatting checks; VM metadata readback remains
  pending. No download, installation, registration or permission change claimed.

### 2026-10-12 - Git version verified; private agent directory next

- Recorded supplied Git 2.43.0 output and its passing comparison with the
  documented 2.9.0 minimum.
- Next task: create the agent installation directory under sahha-deploy's home
  with owner-only mode 700, independently of the deferred service-state layout.
- Validation: supplied Git output and documentation formatting checks. Directory
  creation, agent download, runtime dependencies and registration remain pending.

### 2026-10-12 - Basic tools available; Git version next

- Recorded user confirmation of the four expected tool paths from command -v.
- Rechecked Microsoft's Linux-agent prerequisites; next task is git --version
  and comparison against the documented 2.9.0 minimum.
- Validation: user-confirmed availability and documentation formatting checks.
  No package changes, Git-version pass or agent-readiness pass is claimed.

### 2026-10-12 - Deployment directories confirmed; basic agent tools next

- Recorded user confirmation of deployment home/staging ownership and acceptable
  modes without inventing the exact home permission value.
- Reviewed Microsoft's current Linux-agent prerequisites and VM-environment
  instructions. Next task: locate curl, tar, gzip and git with command -v.
- Validation: user-confirmed metadata and documentation checks; tool availability,
  Git version, native dependencies and agent registration remain unverified.

### 2026-10-12 - Deployment home and shell verified; directory metadata next

- Recorded user confirmation of the expected account record, including the home
  path and non-login shell. Home filesystem metadata remains a separate check.
- Next task: read ownership and permissions on the deployment home and staging
  directory with stat; no account or filesystem changes are proposed in this step.
- Validation: user-confirmed account output and documentation checks only;
  agent installation, directory readback and application integration remain open.

### 2026-10-12 - Defer unnecessary local state; verify deployment account fields

- Recorded the user's decision to skip /var/lib/sahha until a service has a
  demonstrated local-state requirement; removed its active creation instruction.
- Kept service identities and protected configuration in scope. Next task:
  inspect sahha-deploy's home and login shell with a read-only account lookup.
- Validation: reviewed the current account checkpoint, host guide and Phase 8
  criteria. Documentation only; no VM mutation or account-field pass claimed.

### 2026-10-12 - Protected configuration paths verified; service state parent next

- Recorded user confirmation of root:root 700 on /etc/sahha and its services
  directory. Configuration-file creation remains pending.
- Prepared root:root 755 /var/lib/sahha as the parent for isolated service state;
  next task is creation followed by metadata verification.
- Validation: user-confirmed expected stat output; documentation-only update.
  No application user, state subdirectory or runtime integration pass claimed.

### 2026-10-12 - Release directories verified; protected service settings next

- Recorded user confirmation of root:root 755 on /opt/sahha and its releases
  directory after the requested metadata check.
- Prepared root:root 700 /etc/sahha/services for per-service runtime settings;
  next task is creation followed by directory metadata verification.
- Validation: user-confirmed expected stat output; documentation-only update.
  No credential files, runtime units or deployment grants are marked complete.

### 2026-10-12 - Staging permissions confirmed; installed releases next

- Recorded the user's confirmation of staging mode 750 after stat instructions;
  owner/group output was not separately supplied.
- Prepared root-owned /opt/sahha/releases at mode 755 for non-secret artifacts.
  Next task: create it, then verify ownership and permissions.
- Validation: user-confirmed mode checkpoint; documentation-only update. No
  release promotion, deployment-helper or application-start pass is claimed.

### 2026-10-12 - Deployment identity verified; staging directory next

- Recorded supplied UID 997, primary GID 987 and sole sahha-deploy membership.
- Prepared creation of the staging directory as sahha-deploy with mode 750;
  next task is creation followed by ownership/mode inspection.
- Validation: supplied id output reviewed; documentation-only checkpoint.
  No directory, agent or deployment readiness pass is claimed.

### 2026-10-12 - Shorten deployment-account command after input error

- Recorded supplied useradd usage output after misplaced continuation characters.
- Replaced the copyable command with a short single-line equivalent; account
  creation and verification remain pending. Next task is rerunning creation.
- Validation: short flags match the user-supplied useradd help output.

### 2026-10-12 - Deployment account absent; creation next

- Recorded the user's no-output getent result for sahha-deploy.
- Set account creation as the next task, followed by identity verification.
- Validation: user-confirmed lookup result; no account creation pass claimed.

### 2026-10-12 - Inspect deployment account before resuming host setup

- User requested VM setup continuation; prior useradd execution is unconfirmed.
- Set a read-only getent lookup as the next command to choose account creation
  or verification from evidence. No VM change or readiness pass is claimed.
- Validation: deployment checkpoint reviewed; documentation-only update.

### 2026-10-12 - Prepare VM as an Azure DevOps deployment target

- Recorded the user's explicit CI/CD-compatible VM request and inspected the
  project build, runtime/storage configuration and outstanding Phase 8 gates.
- Documented the intended hosted-build/deployment-agent arrangement and runtime
  isolation boundaries, versioned releases and controlled rollback requirements.
- Next task: create sahha-deploy as a dedicated non-login account, then verify
  its identity before assigning any deployment permissions or installing an agent.
- Validation: repository requirements reviewed and architecture checked against
  Microsoft Environment VM/Linux agent documentation; documentation-only change.
  Account creation and all deployment/runtime gates remain pending VM evidence.

### 2026-10-12 - Probe cleanup verified; Kafka authentication preparation

- Recorded the user's no-output confirmation from the filtered topic list;
  temporary probe cleanup passes. No application integration pass is claimed.
- Inspected existing service Kafka configuration and Apache's SASL/SCRAM
  instructions before preparing further VM changes.
- Next task: preserve the current broker configuration before authentication
  and per-service permission changes. No credentials or listener changes yet.
- Validation: prior user-confirmed read-only topic query and repository reads;
  documentation-only checkpoint.

### 2026-10-11 - Probe deletion acknowledged; absence check next

- Recorded the user's completion acknowledgement for the targeted probe-topic
  deletion without treating it as a verified absence check.
- Prepared a read-only exact-name filtered listing as the next task.
- Validation: documentation diff checked; deletion verification remains pending.

### 2026-10-11 - Infrastructure-running checkpoint; probe cleanup next

- Recorded the user's report that Kafka, Redis and PostgreSQL are running,
  preserving distinctions between prior checks and unverified application use.
- User advanced after enabled-state instructions without supplying output;
  retained the verified startup-link evidence without claiming a reboot test.
- Prepared exact-name probe-topic deletion as the next task, followed by an
  absence check. Kafka client security and application integration remain open.
- Validation: topic regex/delete behavior checked in Kafka 4.3.1 TopicCommand;
  documentation diff checked. Cleanup has not yet been executed by the agent.

### 2026-10-11 - Kafka boot startup link created

- Recorded user confirmation of the expected multi-user.target.wants symlink.
- Set systemctl is-enabled kafka as the next read-only check; actual VM boot
  behavior and probe cleanup remain unverified.
- Validation: user-confirmed symlink result; documentation diff checked.

### 2026-10-11 - Kafka message survives restart; boot enablement next

- Recorded user confirmation of the original marker after verified process
  replacement; controlled service-restart persistence passes.
- Prepared systemctl enable kafka as the next task, followed by enabled-state
  verification and synthetic probe cleanup. No boot test is claimed.
- Validation: user-confirmed expected readback and prior process evidence;
  documentation diff checked. Client-security/application gates remain open.

### 2026-10-11 - Kafka service restart recovery verified

- Recorded new Java MainPID 5694, active/running state, start time 16:03:51 UTC
  and NRestarts=0 after the controlled restart.
- Set existing-message readback as the next task; broker data persistence is
  pending that result. No replacement message will be produced for this check.
- Validation: supplied systemctl properties reviewed; documentation diff checked.

### 2026-10-11 - Kafka synthetic message roundtrip confirmed

- Recorded user confirmation of the exact expected marker and one-message
  consumer result; the basic VM producer/consumer roundtrip passes.
- Prepared a controlled Kafka-only service restart, followed by recovery and
  readback of the existing record without producing another copy.
- Next task: restart Kafka; persistence across restart remains unverified.
- Validation: user-confirmed expected readback; documentation diff checked.

### 2026-10-11 - Prepare bounded Kafka message readback

- Recorded the user's acknowledgement after the synchronous producer command;
  no captured send result or message-delivery pass is claimed.
- Prepared partition-0 earliest-offset readback of one message with a ten-second
  no-message timeout; next task is confirming the exact synthetic marker.
- Validation: consumer options checked against Kafka 4.3.1 source; documentation
  diff checked. Roundtrip and restart evidence remain pending.

### 2026-10-11 - Prepare synchronous synthetic Kafka message

- User advanced after probe-topic creation instructions without supplying output.
- Prepared one synthetic marker using printf piped into the Kafka console
  producer, with synchronous acknowledgement and no interactive input loop.
- Next task: send the marker, then read it back and test restart persistence.
- Validation: flags and synchronous failure handling checked in Kafka 4.3.1
  ConsoleProducer source; documentation diff checked. No send pass claimed.

### 2026-10-11 - Kafka live quorum verified; probe topic next

- Recorded matching cluster, leader, directory ID and sole loopback voter from
  the successful metadata quorum query, with zero reported follower lag.
- Reused scripts/synthetic/KafkaProbe.java's sahha.synthetic.probe.v1 name for
  the planned isolated synthetic message check; prepared one-partition,
  one-replica topic creation as the next task.
- Validation: supplied quorum output reviewed; existing probe naming and Apache
  topic workflow inspected; documentation diff checked. Roundtrip remains pending.

### 2026-10-11 - Both Kafka listeners verified on loopback

- Recorded supplied ss output showing Java PID 3440 listening on loopback
  9092/9093 using IPv4-mapped IPv6 addresses.
- Prepared the read-only metadata quorum query through the broker as the next
  task; cluster identity and controller election will be checked in its output.
- Validation: user-supplied socket evidence reviewed; quorum command checked
  against Apache Kafka 4.3 KRaft documentation; documentation diff checked.

### 2026-10-11 - Kafka first startup verified; loopback sockets next

- Recorded active systemd service, Java PID 3440, intended heap/config/log paths
  and successful Kafka 4.3.1 startup messages for broker/node 1.
- Updated the guide and next task to inspect ports 9092/9093. Boot startup is
  disabled; protocol, roundtrip, restart and client-security checks remain open.
- Validation: reviewed supplied status and log output; documentation diff checked.

### 2026-10-11 - Prepare first Kafka service start

- User advanced after daemon-reload instructions without supplying output.
- Prepared systemctl start kafka as the next single explained command; service
  state, logs, listener checks and runtime acceptance remain pending.
- Validation: documentation diff checked; no agent-run VM action or start pass
  is claimed. Boot enablement remains a separate pending action.

### 2026-10-11 - Prepare systemd reload after unit verification handoff

- User advanced after static verification instructions without supplying output.
  Kept the validation evidence limited to that acknowledgement.
- Set daemon-reload as the next task if verification produced no diagnostics;
  service startup, boot enablement and runtime checks remain pending.
- Validation: documentation diff checked; no remote execution claimed.

### 2026-10-11 - Kafka unit cleanup acknowledged; static validation next

- Recorded the user's no-output response to the targeted EOF-line cleanup.
- Prepared systemd-analyze verify as the next single command; no unit validity
  or runtime pass is claimed before its result is supplied.
- Validation: command checked against Ubuntu 24.04 systemd-analyze manual;
  documentation diff checked. VM unit verification remains pending.

### 2026-10-11 - Kafka unit written; remove embedded heredoc delimiter

- Recorded completed tee output and shell prompt, including the unintended
  indented EOF line within the written service file.
- Prepared a targeted EOF-only line removal; next task is cleanup before
  systemd validation. No runtime or service readiness is marked complete.
- Validation: reviewed full user transcript; documentation diff checked.

### 2026-10-11 - Recover interrupted Kafka unit-file input

- Recorded the separated heredoc opener, interrupted tee and user-confirmed
  return to the shell. The current service file is not accepted as valid.
- Shortened the guide's first command line and retained visible tee output;
  next task is replacing the incomplete file, then inspecting and validating it.
- Validation: reviewed supplied terminal input; documentation diff checked.

### 2026-10-11 - Stored Kafka identity verified; systemd unit prepared

- Recorded the supplied metadata readback, including matching cluster and node
  IDs and the generated directory ID. Storage identity verification passes.
- Prepared the explained systemd unit creation command in the deployment guide;
  runtime isolation, restart handling and bounded heap await VM validation.
- Next task: create the unit, then inspect/validate it before service startup.
- Validation: reviewed Apache's launcher and Ubuntu 24.04 systemd documentation;
  local documentation diff checked. No service-start or integration pass claimed.

### 2026-10-11 - Initial Kafka format reported; metadata readback next

- Recorded supplied bootstrap metadata and formatting message for
  /var/lib/kafka/data with metadata.version 4.3-IV0, feature level 30.
- Updated the guide to retain format as a completed command record and set
  read-only storage-info inspection as the next task. Cluster/node identity
  readback, systemd supervision and live broker checks remain pending.
- Validation: reviewed user-supplied format output; documentation diff checked.

### 2026-10-11 - Cluster ID recorded; initial KRaft format prepared

- Recorded the user's generated ID 8GgFebaBSvCO9YkQUXSiNg and prepared the separate
  standalone format command for the confirmed empty storage directory.
- Kept formatting and broker readiness pending user output; no remote command
  was executed by the agent. Next task is the one-time storage initialisation.
- Validation: command sequence checked against Apache Kafka 4.3 quickstart;
  documentation diff checked. Only identifier generation is newly verified.

### 2026-10-11 - Empty Kafka storage confirmed; cluster ID generation next

- Recorded the initial find working-directory permission error and the user's
  no-output confirmation after rerunning from /var/lib/kafka as kafka.
- Corrected the guide's inspection command and prepared random-uuid as the next
  single command, following Apache Kafka 4.3 quickstart instructions.
- Validation: user-confirmed empty-directory result; documentation diff checked.
  No cluster ID, storage format or runtime readiness is marked complete.

### 2026-10-11 - Kafka configuration parses; storage is unformatted

- Recorded user-supplied storage-info output: /var/lib/kafka/data found and
  reported as not formatted, without the earlier protocol-map exception.
- Updated the deployment guide and next task to a read-only directory check.
  Empty storage, formatting and runtime readiness remain unverified.
- Validation: reviewed complete user output; documentation-only checkpoint.

### 2026-10-11 - Kafka listener repair recorded; reconnect after VM shutdown

- Recorded user-supplied parser failure and grep evidence for the three repaired
  listener settings. Full configuration validation remains pending.
- Recorded guest power-off and SSH disconnect; cause and allocation are unknown.
- Updated the deployment guide. Next task: reconnect before storage inspection.
- Validation: supplied terminal output reviewed; documentation-only change.

### 2026-10-10 - Kafka configuration permissions confirmed; storage inspection next

- Recorded user-confirmed root:kafka 750 on /etc/kafka and root:kafka 640 on
  server.properties after saving the file and setting ownership/permissions.
  This confirms metadata, not the exact content or broker configuration validity.
- Prepared one service-user storage-info command with an accessible working
  directory and diagnostic path. Reviewed Kafka 4.3.1 StorageTool and launcher
  sources: info parses KafkaConfig, reads metadata, does not format or launch a
  broker, and reports unformatted storage as a problem with exit status 1.
- Kept configuration failures, permission errors, existing metadata and actual
  directory emptiness as separate checks before initialisation. No format or
  --ignore-formatted command is authorised by this inspection step.
- Validation: official tool/launcher and Ubuntu env documentation, Bash syntax
  and documentation whitespace pass. No VM command or application test executed
  by the agent. Next task: inspect the storage-info output as kafka.

### 2026-10-10 - Prepared private single-node Kafka broker settings

- Recorded the user's continuation after /etc/kafka creation without claiming
  a separate directory metadata check. Prepared an explained nano edit and
  25-property broker configuration in the Azure guide, not an agent-written VM file.
- Reviewed Kafka 4.3.1's reference configuration, KRaft bootstrap and broker
  settings against the repository's existing event contracts. Kept loopback-only
  networking, explicit topics and single-node replication, with finite retention
  instead of the Windows retained-data overrides.
- Documented the PLAINTEXT/no-authentication boundary, pending client-security
  gate, segment-based per-partition limits and remaining file-permission,
  runtime-parser, storage-format, supervision and integration checks.
- Validation: 25 unique property keys, loopback endpoints, directory/auto-topic
  policy, retention arithmetic, Bash editor-command syntax and documentation
  whitespace pass. Kafka runtime validation and all VM writes remain pending.
- Next task: save the prepared broker settings, then verify file permissions
  and service-account configuration parsing before formatting or starting Kafka.

### 2026-10-10 - Kafka data/log permissions confirmed; configuration directory next

- Recorded the user's confirmation of kafka:kafka 750 on /var/lib/kafka,
  /var/lib/kafka/data and /var/log/kafka after the read-only stat check.
  This is user-confirmed metadata evidence; no broker process has been started.
- Prepared one install -d command for /etc/kafka with root:kafka 0750 so the
  service account can read/traverse configuration while root controls changes.
- Validation: command Bash syntax and documentation whitespace pass. No remote
  directory creation, broker configuration or application test was performed by
  the agent. Kafka readiness and overall VM preparation remain open.
- Next task: create the protected configuration directory before authoring and
  validating the broker settings.

### 2026-10-10 - Kafka program ownership confirmed; runtime directories next

- Recorded the user's confirmation of root:root 755 on the installed Kafka
  directory and broker startup script. This is the supplied-check confirmation,
  not an agent inspection or a recursive permission/service execution test.
- Prepared one install -d command for kafka-owned mode-0750 home/data/log
  directories. Persistent event/KRaft data will use /var/lib/kafka/data and
  diagnostic logs /var/log/kafka; both require explicit later runtime settings.
- Validation: command Bash syntax and documentation whitespace pass. No VM
  directory creation, formatting, broker startup or application check was run
  by the agent or claimed complete.
- Next task: create and verify the data/log directories before broker configuration.

### 2026-10-10 - Kafka service identity confirmed; root-owned installation next

- Recorded user-reported kafka UID 999, primary/member GID 988, and confirmation
  of the expected passwd entry with /var/lib/kafka and /usr/sbin/nologin.
  This is reported identity evidence, not an independent VM inspection.
- Prepared one archive extraction into /opt using the previously verified
  archive, --no-same-owner, --no-same-permissions and --keep-old-files. Program
  files will be root-owned; writable broker data/logs will be prepared separately.
- Validation: Ubuntu tar option documentation, Bash syntax and documentation
  whitespace pass. No VM binary installation, data formatting, service startup
  or application integration has been performed by the agent or claimed complete.
- Next task: install the verified binaries under /opt and verify ownership/access
  before creating the writable runtime directories.

### 2026-10-10 - Kafka extraction and CLI version confirmed; service account next

- Recorded the user's confirmation that the extracted Kafka CLI reports the
  correct 4.3.1 version. Raw CLI output was not supplied; no broker readiness,
  topic, data-storage or application integration gate is marked complete.
- Prepared one explained Ubuntu useradd command for a dedicated kafka system
  user/group, locked default password and /usr/sbin/nologin shell. /var/lib/kafka
  is recorded as its home path but is not created by this command. Existing
  account/group collisions must be reviewed, not silently adopted or modified.
- Validation: Ubuntu 24.04 useradd reference, Bash syntax and documentation
  whitespace checks pass. No VM account or service was created by the agent.
- Next task: create and verify the Kafka service identity before installing
  binaries, preparing data/configuration directories and adding supervision.

### 2026-10-10 - Kafka archive SHA-512 verified; extraction next

- Compared the user's full SHA-512 with Apache's current 4.3.1 checksum; exact
  128-character match. Recorded the concrete staging path ending in aztWII.
  Download/integrity is verified from supplied output; no extraction or broker
  completion is inferred, and no PGP signature verification is claimed.
- Preserved acquisition commands as history and prepared one extraction command
  with a fixed source/destination and --keep-old-files to refuse file overwrite.
  Recorded the user's one-command-at-a-time preference with detailed explanations.
- Validation: exact checksum equality, Bash syntax and documentation whitespace
  pass. No archive extraction, VM command or application test was run by the agent.
- Next task: extract the verified archive without sudo, then obtain CLI version
  evidence before dedicated-account installation and private broker setup.

### 2026-10-10 - Recursive Kafka inventory clear; acquire archive next

- Recorded the corrected recursive search with no matching names or displayed
  errors in the eight usual VM directory trees. The first split command failed
  because -iname lacked its argument; neither command changed VM files.
- Replaced the combined acquisition block with three explained single-line
  commands: create a unique private staging directory, download the official
  archive and print its SHA-512. Extraction waits for checksum comparison.
- Rechecked Apache's 4.3.1 archive listing and published SHA-512. Documentation
  whitespace, command Bash syntax and checksum consistency checks pass.
  No VM download, checksum validation, broker setup or application run is claimed.
- Next task: obtain the staged archive SHA-512 and compare it with Apache's
  value before extraction and installation.

### 2026-10-10 - Initial VM Kafka inventory returned no matches

- Recorded the supplied zero matching service units, no TCP listeners on
  9092/9093 and no displayed top-level Kafka paths in /opt or the user's home.
  Kept the limitation that glob errors were suppressed and other paths remain
  unchecked; Kafka absence or completion is not claimed.
- Prepared one recursive filename search across the usual VM directories,
  preserving error visibility and existing files. Recorded the user's standing
  request for detailed explanations of every command supplied to them.
- Documentation-only update; whitespace validation passes. No VM command,
  application change, download or service operation was performed by the agent.
- Next task: review the recursive Kafka path inventory before deciding whether
  acquisition or resuming an existing installation is appropriate.

### 2026-10-10 - Check existing VM Kafka state before repeating setup

- The user questioned whether Kafka had already been downloaded/configured.
  The supplied terminal evidence covers Redis; the repository also contains
  verified local Windows Kafka work, but no saved VM Kafka completion evidence.
- Replaced the acquisition-first next task with read-only inspection of Kafka
  units, listeners and installation paths. The prepared download procedure is
  conditional on confirming it is needed; no reinstall, reformat or overwrite.
- Documentation-only correction; whitespace validation passes. VM Kafka state
  remains unverified and no existing completion claims were advanced.
- Next task: obtain the read-only VM Kafka inventory and resume from its state.

### 2026-10-10 - Redis host checks passed; Kafka acquisition prepared

- Recorded supplied restart/authentication/configuration evidence: active Redis,
  NOAUTH without credentials, authenticated PONG, 256 MiB/noeviction, protected
  mode, disabled persistence and loopback-only listeners. Recorded the later
  post-boot listeners without claiming an authentication/settings recheck or a
  known shutdown trigger. No password was supplied or recorded.
- Updated the Azure guide to preserve completed Redis steps as history and
  retain the existing password. Added Kafka 4.3.1 download/checksum/CLI commands
  in an isolated user-owned staging directory, matching the repository runtime.
- Reviewed Apache's 4.3.1 archive, published SHA-512 and Java compatibility.
  Validation: documentation whitespace and exact checksum consistency checks;
  no VM command, broker startup, application code change or application tests.
  Kafka acquisition remains pending user-supplied output. Phase exit criteria
  and full cloud readiness remain open; unrelated worktree changes preserved.
- Next task: verify the staged Kafka download and CLI version on the VM before
  dedicated-user installation, private configuration and systemd setup.

### 2026-10-09 - Redis package and private listeners verified from VM output

- Recorded redis-server/tools 5:7.0.15-1ubuntu0.24.04.5, active service, PONG and
  IPv4/IPv6 loopback-only listeners from the user's corrected terminal commands.
- Prepared manual configuration guidance for protected local Redis, a private
  password, 256 MiB/noeviction data limit and disposable-cache persistence policy;
  no additional helper or application code was written. These settings remain
  pending until restart/authentication/configuration output is supplied.
- Reviewed existing Auth/Communication fallback behavior and Redis 7 reference
  settings. Documentation whitespace checks pass; no local service or remote
  Redis configuration was changed by the agent. Next task is the Redis hardening
  and restart verification, not Kafka or CI/CD yet.

### 2026-10-09 - Azure database isolation passed; Redis preparation next

- Recorded the user's actual VM init output: 9 valid service logins, 9 denied
  incorrect passwords and 72 denied cross-service connections, with restricted
  role/schema checks and private saved credentials. No secrets were supplied.
- Marked only empty database/account provisioning as verified from this output;
  Flyway/application startup, full VM readiness and CI/CD remain pending.
- Reviewed Auth and Communication Redis configuration. Ubuntu native Redis will
  stay private; installation/listener checks precede authentication/memory setup
  and later real application verification. No Redis install is claimed yet.
- Documentation-only checkpoint; whitespace checks pass. No remote command,
  local service start, helper changes or unrelated application edits performed.

### 2026-10-09 - Confirmed VM-first then Azure DevOps CI/CD delivery order

- Recorded the user's explicit instruction to finish VM preparation before
  implementing the full CI/CD pipeline; Azure DevOps replaces the older GitHub
  Actions entry while source remains on GitHub.
- Kept one next task: run the already-prepared database helper on the VM and
  review its sanitised results before installing remaining dependencies.
- Documentation-only update; whitespace validation passes. No new automation,
  service start, upload, remote change or completed VM/pipeline gate is claimed.

### 2026-10-09 - Automatic Azure database helper prepared and locally verified

- Added scripts/azure_database.py with check/init/verify, fixed local VM/cluster
  scope, generated per-service credentials, restricted database owners, protected
  files, refusal to overwrite/adopt/reset, and redacted failure handling.
- Added the step-by-step Azure guide: upload only the helper first, keep local
  secrets off the VM, let existing Flyway migrations create application tables
  later, and keep non-local runtime configuration/dependencies as separate work.
- Added 15 portable contracts plus disposable native PostgreSQL 18 integration;
  all 16 pass in 36.655 seconds after correcting a Windows test-launch pipe issue.
  Real first/repeat verification each proves 9 own logins, 9 bad-password denials,
  72 cross-database denials, restricted roles/schemas and no application tables.
- Temporary test infrastructure was stopped and removed; shared PostgreSQL was
  not changed. No Azure connection, upload, remote provisioning, application build
  or full-app acceptance run was performed. Linux/VM integration remains pending.
- Next task: user uploads the helper, runs check then init, and shares only its
  sanitised verification summary. No milestone exit criteria marked complete.

### 2026-10-09 - User-guided Azure VM and PostgreSQL checkpoint

- Recorded the user's Spain Central demo VM, verified-host SSH workflow, OS and
  Java checks, and reported PostgreSQL 18/main localhost check. These are
  user-reported observations, not agent-run remote or application verification.
- Recorded the no-Docker, synthetic-only, on-demand USD 100 student deployment
  decision, compute quote, manual deallocation requirement, and outstanding
  budget alerts. No credentials or private key contents are stored here.
- Set one next task: create nine service-owned databases with restricted logins,
  then verify authentication and cross-database denial. Keep unfinished browser
  acceptance and release gates open; do not use synthetic runtime profiles as
  public cloud configuration.
- Documentation-only change: tracker diff checked for whitespace errors; no
  application code, VM configuration, local services, or test results changed.

### 2026-10-07 - Shared management drawer clipping fixed and verified

- Added npm run test:management-drawers as an isolated browser regression for
  organisation, department, invitation and patient-registration forms.
- Uses real React/CSS, intercepted synthetic reads, no backend/database writes
  and finally-owned browser/frontend cleanup. Exact empty notification inbox/count
  fixtures support the existing staff shell; unknown requests/writes fail.
- Before repair the new test reproduced the exact wrong overlay geometry at
  1366x768 and closed its helpers. Applied the scoped CSS fix to both workspace
  shells without changing the approved styling or form/focus/scroll handlers.
- Validation: all 28 real Chromium form/layout scenarios, 364 frontend tests in
  54 files, TypeScript/production build, script syntax and git diff --check pass.
  Browser checks include fields, actions, validation growth, focus trapping and
  restoration, Escape/Cancel and reduced motion. All 24 project ports are closed.
- Only the frontend CSS, new browser regression, npm command and tracker changed
  for this repair; unrelated pending testing changes were preserved. No backend
  startup, patient-data writes, permissions changes, push or cloud work.
- Next task: joint-treatment browser/history/document acceptance, followed by
  the full ten-stage run; the separate mobile shared-care/PDF gate remains open.

### 2026-10-07 - Organisation form clipping diagnosed

- Reproduced the user's partial-form report in the real React organisation page
  with synthetic intercepted responses, without starting any backend service.
- Tested 1440x960, 1366x768, 1280x600 and 390x844. The drawer was page-bound at
  every size, with unreachable bottom controls at the latter three sizes.
- Traced the cause to retained page animation/transform and clipping, combined
  with body scroll locking. A disposable in-browser CSS probe confirmed that
  releasing the containing block restores viewport sizing and usable scrolling;
  this diagnostic is not an implemented or regression-verified source fix.
- Shared ManagementDrawer consumers include organisation creation, departments,
  staff invitations and patient registration. Existing component tests cover
  modal semantics/closure, not real-browser clipping at short viewports.
- No application source, database, account, permission or service configuration
  changed. Closed the temporary browser/frontend and verified all setup ports
  closed. Preserved unrelated pending test-tool changes.
- Next task: fix the shared management drawer and verify affected forms across
  desktop/mobile/short-height layouts, then return to joint-treatment acceptance.

### 2026-10-05 - Manual testing stack shut down

- User explicitly requested shutdown. Confirmed the exact launcher identity and
  generation-specific stop marker before requesting lifecycle-managed cleanup;
  no broad process-name termination or database deletion was used.
- Launcher exited successfully after closing the frontend, twelve backend apps,
  storage, Kafka, Redis and isolated PostgreSQL. Independent checks confirmed all
  24 setup ports closed, launcher stopped, operation lock released, no remaining
  application ownership records and preserved data/account files.
- Shared PostgreSQL on 5432 and unrelated processes were left untouched.
- Next task remains the joint-treatment browser/history/document gate followed
  by the complete ten-stage acceptance run; no services are left running for it.

### 2026-10-05 - Local stack running for manual testing

- User requested running everything for personal testing. Reused the retained
  synthetic generation and existing ownership-checked lifecycle helpers; enabled
  Kafka delivery, real frontend APIs and the existing synthetic file-scan aid.
- Validation: setup preflight, authenticated Redis probe, Kafka nine-topic
  roundtrip, private storage roundtrip/denial checks, twelve application health
  checks, six role browser logins and the patient personal-workspace transition
  all passed. This is startup/handoff evidence, not full acceptance evidence.
- Left frontend, all twelve applications and four dependencies running as
  requested. Private generation metadata in manual-test-20261005.json records
  the owning launcher and stop-marker path. Creating the corresponding
  manual-test-20261005.stop marker requests reverse-order owned shutdown;
  do not kill unrelated processes or remove the active generation lock.
- Credentials remain only in the private demo-accounts.json file. Existing data
  and unrelated changes were preserved. No email sending, deployment, journal
  authoring, production-code changes or additional push was performed.
- Next task: finish the joint-treatment browser/history/document gate, then
  rerun all ten acceptance stages after manual testing and owned shutdown.

### 2026-09-29 — Resume full-application acceptance

- Follow-up collected the completed run: nine stages/351 assertions passed,
  including referral/patient/attachment browsers, with cleanup verified. Both
  doctors finalised their own new clinical records before an invalid test-only
  size=100 history request hit Clinical's existing maximum of 50.
- Corrected the test request, added pagination/order contracts, moved the
  journalled joint-treatment completion ahead of broad no-care recovery checks,
  and require explicit browser-cleared-after-revocation evidence before success.
  No production service/frontend changes or replacement synthetic records.
- Before these latest test changes, full tooling passed 171 tests (one optional
  skip), and frontend verification passed 364 tests and production build.
- Pagination/order contracts pass (173 full tooling tests, one optional skip).
  The next live run confirms desktop shared history/private PDF but stops on a
  mobile browser timeout before revocation. Owned cleanup passes. Four separate
  live protected-record reads prove both doctors read both new finalised records.
  Added safe per-action browser diagnostics and private synthetic screenshots;
  the mobile failure is not yet classified as an application or harness defect.
- The existing shared-care browser-contract checks pass at desktop/mobile widths
  (two scenarios with intercepted synthetic responses). Added redacted API-status
  diagnostics for the next real-backend run; no clinical payloads or tokens logged.
- Read the current scope, Phase 6/8 exit criteria and failed native checkpoint.
- Identified stale Windows parent-PID linkage as the Kafka cleanup blocker;
  extended native-helper ownership guards with creation-time checks and refusal
  tests. No unrelated browser/IDE process is adopted or stopped.
- Added safe stage-failure checkpoints and separate shutdown evidence so cleanup
  cannot erase the original failing check or turn failure into a passing report.
- Validation: 19 focused regressions and the full 166-test tooling suite pass
  (one optional skip). The first resumed live run failed at Kafka startup with
  zero completed stages; owned helper cleanup was verified.
- Traced the startup failure to the obsolete offset-zero metadata checkpoint's
  Windows read-only flag. Kafka freezes snapshots read-only and later deletes
  obsolete snapshots during recovery; inspected the Apache 4.3.1 sources:
  [writer](https://github.com/apache/kafka/blob/4.3.1/raft/src/main/java/org/apache/kafka/snapshot/FileRawSnapshotWriter.java)
  and [recovery](https://github.com/apache/kafka/blob/4.3.1/raft/src/main/java/org/apache/kafka/raft/internals/KafkaRaftLog.java).
  Preserved hash-verified copies of both snapshots privately before clearing
  only the obsolete file's flag; no byte edits, latest-snapshot edits or reset.
  Isolated Kafka restart/cluster identity/nine-topic roundtrip/shutdown passed.
  Normal Kafka recovery removed the obsolete snapshot; the exact backup remains.
- The second attempt revalidated five stages/154 checks with full cleanup, then
  exposed partial-login cleanup masking the underlying setup error. The combined
  runner crosses Auth's 30-login loopback-IP budget. Preserved original errors,
  excluded CSRF-only sessions from logout, and added an explicit full-acceptance-
  only 120-login allowance with throttling still enabled. Production unchanged.
  Four client-lifecycle tests and the isolated budget contract are pending.
- Fresh frontend verification: 364/364 tests and the production build pass.
- Next: diagnose the original shared-care failure and complete the remaining
  browser, notification, attachment and two-doctor treatment acceptance checks.

### 2026-09-28 — Frontend and backend source publication checkpoint

- User explicitly requested pushing both codebases. Retained the established
  backend branch and frontend-only export destinations; fetched both remotes
  and confirmed neither destination had diverged.
- Reviewed 585 changed/new source, test, configuration, migration, tooling and
  documentation files. Ignore checks exclude local secrets, synthetic state,
  generated build artifacts and dependencies. Credential-pattern findings were
  dummy URL security-test fixtures; no real credentials were identified.
- Whitespace validation passes. Preserved the previously recorded 1,046 backend,
  364 frontend and 159 tooling test passes and successful builds; no fresh
  full-suite pass or cloud-readiness claim is made.
- Read the interrupted native report: five stages/154 assertions completed,
  overall FAILED, and cleanup was not verified by that run. A fresh listener
  check confirms all project service/helper ports are now stopped; no unrelated
  IDE helper or shared PostgreSQL process was stopped.
- Next: investigate the failed native acceptance run and complete the remaining
  live shared-care/browser/joint-treatment gate before cloud readiness is assessed.

### 2026-09-27 — Full-application acceptance started

- User explicitly approved starting the full-application test pass.
- Confirmed the core workflow and principal denial/recovery exit criteria.
  Existing service-local audit remains required; central audit history stays
  deferred, and no Docker or cloud provisioning is included.
- Starting full backend, frontend and tooling regressions/builds with temporary
  isolated Redis, followed by real core-journey checks on synthetic data.
- Next: establish the automated baseline and investigate the recorded original
  booking retry after rescheduling. Outcomes remain unverified.
- Frontend baseline: 364 tests and production build pass. Tools baseline: 151
  passed, one optional skip; included the four previously omitted attachment
  contracts in its standard command. Added staff/patient booking-retry
  reproductions before any production change; backend execution is pending.
- Reproduced the original-booking retry defect before changing production code.
  Corrected it using Scheduling's existing immutable booking audit snapshot,
  preserving the rescheduled appointment and rejecting changed command payloads.
  Added HTTP/database coverage; no schema change. Verification remains pending.
- Correction verified by all 85 Scheduling tests/package. Full current backend
  coverage totals 1,046 passes (one optional skip), frontend 364/build and tooling
  159 passes (one optional skip). Launched a single owned native session for
  retained core workflows plus new joint-treatment browser/API acceptance.

### 2026-09-26 — Secure message attachments verified; full-app testing paused

- Completed File/Communication V5 attachment ownership and lifecycle: new uploads
  only, up to five per text message, exact immutable command/reference binding,
  private quarantine, checksum/type/size/signature validation, fresh original
  participant memberships, append-only local audit and one-use download tokens.
- Integrated upload/scan status, exact send retries and protected downloads into
  the existing messenger design. Filename history also revalidates memberships;
  administrative roles receive no clinical/file access by implication.
- Verified 239 affected backend tests and packages (one optional legacy storage
  skip), 26 focused frontend tests/build, four runner contracts, 45 retained
  migrations and 101 migration-prerequisite database-isolation checks.
- Real browser/Gateway/private-storage attachment gate passed 29 assertions.
  Synthetic PDF upload, scan gating, send, reload and recipient byte download
  passed, together with private access and one-use token denials. Production
  malware scanning is not claimed.
- All owned services/helpers stopped; zero project listeners. Shared PostgreSQL
  and unrelated IDE helpers retained. No Docker, Kafka startup, full-app testing
  or Azure provisioning. Next: await the user's go-ahead for full-app acceptance.

### 2026-09-26 — Patient notifications verified

- Completed the real patient inbox gate: 49 assertions, six durable alerts across
  five lifecycle types, five retained live deliveries and one offline REST recovery.
  Privacy/CSRF denials, read/reload/mark-all and desktop/mobile checks pass.
- Fixed the real soft-shell dropdown click-interception bug after reproducing it
  independently with repository CSS in Chromium. All four layout cases pass; the
  scoped open-menu layer preserves the approved design and closed-header behavior.
- Reverified all 350 frontend tests, production build and 151 tooling tests
  (one optional infrastructure skip). The 241 backend tests/JAR packages, 43
  retained migrations and 101 isolation checks remain verified; no backend code
  changed during this final recovery/layout repair.
- Consolidated the current checkpoint, preserving earlier dated evidence.
  Updated context and the repeatable native/layout commands. Kept the Scheduling
  post-reschedule original-booking retry edge open for full-app acceptance.
- All twelve apps DOWN, zero project listeners; owned browser/native helpers
  stopped and shared PostgreSQL retained. Next: protected new-upload message
  attachments, then full-app acceptance. No cloud readiness claim.
- Final process audit identified one pre-existing IntelliJ-owned JPS helper,
  not a project service. Left it untouched; no owned service/test runtime remains.

### 2026-09-26 — Patient notification retained-browser recovery

- Resumed the retained gate without resetting synthetic data. Corrected known-ID
  appointment recovery after rescheduling; original booking/transition commands
  and prior live-delivery evidence are preserved.
- Recorded the existing Scheduling original-booking retry edge for full-app
  acceptance. No Scheduling production code or authorisation rules were changed.
- All twelve apps were DOWN before resumption. Runner tests and native completion
  remain pending; next task is still completing patient notification acceptance.
- Runner contract tests and all 151 tooling tests pass (one optional skip).
  Native recovery progressed through both appointments, then failed in the final
  privacy/read block. Added bounded diagnostics before retry; cleanup succeeded.
- Narrowed failure to the alert click after all privacy/CSRF checks passed. Added
  a four-case real-browser CSS hit-testing regression for patient/staff shells;
  investigating the shared soft-shell stacking rule before another native retry.
- Reproduced click interception in both soft-shell viewports (doctor shell passes).
  Corrected only the open-menu stacking layer; no design or access-rule changes.
  Added the reusable test:notification-layer command. Final verification pending.

### 2026-09-25 — Patient notification authentication and inbox integration

- User approved continuing after the explicit authentication-boundary question.
  Re-enabled all three boundary tests; no authentication approval remains pending.
- Added own-active-registration REST access, separate patient socket principal,
  per-frame ownership checks, retained session/CSRF controls, Gateway routing and
  the patient bell using the approved notification panel.
- Verified 241 backend tests/JAR packages, 350 frontend tests/build, 151 tooling
  tests (one optional infrastructure skip), 43 migrations and 101 isolation checks.
  The frontend passes with two workers after concurrent-load timeouts.
- Added a private, resumable synthetic browser gate. Its first run proved three
  live updates plus offline cancellation recovery, then hit a panel-readiness
  assertion. The runner fix waits for the API-backed panel and ignores callbacks
  from closed pages; retry preserves appointment/command/notification identities.
- Removed only interrupted test fixtures from notification_test. Application data
  is preserved. The first native attempt closed every owned app/helper.
- Next: complete the retained browser retry, audit cleanup, then move to secure
  new-upload message attachments; no Azure readiness claim yet.

### 2026-09-25 — Patient notification projection; authentication approval required

- Added Notification-owned V5 patient appointment snapshots for all nine event
  types; reused the consumed-event ledger/version cursor and kept staff inbox
  storage separate. No patient/clinical payload is added to outbound contracts.
- Seven new PostgreSQL integration tests verify patient/org isolation, replay,
  stale versions, read recovery, pagination, atomic rollback and immutability.
- Repaired two staff WebSocket tests' fixture-cleanup order. Package succeeds:
  154 tests pass; three future auth-boundary tests remain explicitly disabled
  awaiting approval and are not acceptance evidence.
- Safety auto-review rejected the shared JWT/principal change twice, including
  after the initial red security tests. Neither rejected patch was applied.
  No patient REST/live endpoint or frontend has been enabled.
- Removed exactly two failed-run synthetic test events and their notifications;
  preserved application data. All twelve apps DOWN, zero project listeners/owned
  runtimes; shared PostgreSQL 5432 remains running.
- Next: explicit approval for patient authentication without staff organisation,
  retaining staff restrictions; then resume patient inbox/live/frontend acceptance.

### 2026-09-24 — Referral notification delivery verified

- Completed the strict six-event consumer, Notification-owned transactional
  deduplication/version projection, forward V4 migration and private React alerts.
  No clinical payload or new sharing permission is introduced.
- Verified 147 backend tests/service package, 339 frontend tests/production build,
  and 147 tooling tests (one optional infrastructure skip). All 42 retained
  migrations and 101 database-isolation checks passed.
- Added real browser/Gateway/Kafka acceptance. The first run found a Windows
  Kafka retained-index deletion lock; a separate development-only retention
  configuration repaired it without a data reset or replacement referral.
- Retry passed 103 assertions covering six lifecycle types, nine WebSocket alerts
  and one explicitly classified REST recovery, privacy and read/reload behavior.
- Tracker/context/native guides updated. All owned apps/helpers stopped; zero
  project listeners/owned runtimes, shared PostgreSQL retained.
- Next: patient in-app/WebSocket appointment notifications. Attachments and full
  application acceptance still precede cloud planning; Phase 6 remains incomplete.

### 2026-09-21 — Shared-treatment creation and live access verified

- Extended the existing referral composer, retaining second opinion as its
  default. Shared treatment requires explicit acknowledgement of joint treatment
  and current/later finalised same-organisation history/documents until termination.
- Type changes clear selections, purpose, consent basis/evidence/time and review
  acknowledgement. Shared care does not depend on a selected-file list.
- Review freezes the type/command/request ID for safe retry; active identity/org
  changes remount the composer. Existing source/recipient backend checks remain.
- All 319 frontend tests, production build and eight desktop/mobile intercepted
  creation cases passed; corrected the type select's accessible name first.
- Added recoverable native shared-care acceptance and tests. The complete tools
  suite passed 142 tests (one optional infrastructure skip). Applied all 41
  migrations to retained synthetic databases; 101 isolation checks passed.
- Live shared-care access passed 112 Gateway assertions, including both doctors,
  private PDF bytes, role/org/patient isolation, immutable author boundaries,
  outstanding-token revocation, independent grants, completion and expiry.
- All project apps/helpers are stopped; final listener and owned-runtime counts
  are zero. Shared PostgreSQL remains running. Existing synthetic data preserved.
- Tracker/context/bootstrap updated. Next: referral lifecycle notifications.
  Full live browser/new-treatment acceptance and Phase 6 remain incomplete.

### 2026-09-21 — Shared-care protected documents verified

- Added a minimal finalised-encounter attachment context, scoped File token
  persistence, and encounter document discovery/audit foundations.
- Forward-only File V4 preserves existing records/audits; old short-lived tokens
  require reissuance. New token scopes are immutable at the database boundary.
- Finished paged document discovery, metadata, live-authorised token/byte routes
  and the existing referral drawer's on-demand read-only document UI.
- Corrected package-name shadowing, a test generic-inference error and the
  old expected Flyway version before final verification.
- Final verification: 214 backend tests passed, one optional native SeaweedFS
  test skipped; all 309 frontend tests passed; both service JARs and the production
  frontend built; two intercepted Chromium desktop/mobile document cases passed.
- Tracker/context/permission catalogue updated. No full referral/cloud completion
  claimed. Next: enable shared-treatment creation, then live two-doctor acceptance.
- All twelve apps are DOWN; project listener and owned-runtime counts are zero.
  Shared PostgreSQL was left running; no retained synthetic data was removed.

### 2026-09-21 - Shared-care Clinical reads and preview verified

- Added a separate read-only Clinical shared-care history/page and record API.
  Communication is consulted on every request with the current credential;
  responses must match the JWT doctor/organisation and requested registration.
  Clinical independently filters finality, organisation and patient ownership.
- History discovery is bounded metadata; individual record reads reuse the
  effective-value/correction assembler. No author/draft/write/appointment access
  path is broadened. Selected-only referrals keep their separate reader.
- Added an explicit Doctor-only operation permission and local success/denial
  auditing. Verification pending; shared-care/file/UI exit criteria remain open.
- Next task: verify the Clinical consumer and wire a read-only history preview.
- Added transport regressions for bound/malformed/expired/denied/unavailable
  decisions, and HTTP/real-PostgreSQL cases for pagination, finality, organisation/
  patient isolation, effective corrections, author-write denial and rechecking
  after withdrawal/expiry/outage. Permission catalogue/tests updated; runs pending.
- First focused backend run passed transport/permission/selected-reader tests and
  exposed the new CARE_HISTORY category missing from the existing DB audit allowlist.
  Added forward-only Clinical V6 (no prior migration/row/trigger changes); rerun pending.
- Added Gateway-only typed history/record adapters and a bounded, read-only referral
  history preview reusing the approved record renderer. Rechecks, expiry cleanup,
  identity/version remounts and late-response disposal keep data component-local.
  Shared-treatment creation/document browsing remain unavailable; verification pending.
- Added frontend adapter/component cases for both participants, no second-opinion
  widening, payload binding/finality, page validation, denied rechecks, expiry,
  context changes and late reads. Also handled reopening the currently selected
  encounter without leaving the preview stuck loading. Verification pending.
- Focused verification passed: 26 backend tests and 68 frontend cases with typecheck.
  Added a desktop/mobile intercepted-Gateway browser scenario for explicit history
  opening, correction provenance, no file/author reads, denial/retry, completion
  cleanup and drawer bounds. Full suites/build and browser verification pending.
- Final evidence supersedes the pending notes above: 123 backend tests/package,
  266 frontend tests/production build, and two Chromium desktop/mobile contract
  scenarios passed. No new live full-stack referral gate is claimed. Tracker/context
  now hand off to File authority/metadata/download integration before creation UI.
- Cleanup verified all twelve applications DOWN, zero project listeners/owned
  runtime processes; browser/Vite closed. No Redis/Kafka/storage services were
  started. Shared PostgreSQL and unrelated processes remain untouched.

### 2026-09-20 - Approved feature-first release scope and typed referrals

- Reordered work to referrals, patient in-app/WebSocket notifications and new
  message uploads, then full application acceptance and critical/security fixes.
  Central Audit ingestion/history/queries are deferred, not marked complete.
- Added the immutable referral-type contract and forward-only V4 migration,
  retaining SECOND_OPINION for old rows/clients. Added separate grant-bound care
  participation records and database validation; verification is pending.
- Acceptance now records both doctors only for SHARED_TREATMENT, atomically with
  the existing grant/audit/outbox. A separate live care-decision endpoint checks
  organisation/patient, both original memberships and the grant window; existing
  selected-resource decisions are unchanged. Focused verification is pending.
- Added focused HTTP/real-PostgreSQL regressions for legacy type/retry safety,
  both-doctor acceptance, withdrawal/completion/expiry, independent grants,
  wrong organisation/patient/roles, membership changes/outages, consent and
  separation from selected-resource decisions. Tests have not yet been run.
- Updated React contracts and responsibility/acceptance wording. The existing
  composer explicitly sends SECOND_OPINION; shared-treatment creation stays
  unavailable until Clinical/File integration. The wider viewer is explicitly
  unavailable rather than backed by mock data. First test compile found an escaped
  JSON literal in the new test; replaced it with the existing JSON mapper.
- Focused frontend referral suite: 65 tests passed. Existing backend referral/
  source/selection cases passed (19); the new suite exposed a malformed two-part
  mock token rejected by the real cookie resolver. Corrected the synthetic fixture
  to the existing three-part format; rerun pending. No auth control was relaxed.
- Added actual V1-to-V4 legacy-active-grant upgrade coverage in a unique rolled-back
  test schema, plus direct SQL guards against scope mutation, deleting/reassigning
  care participants, or inserting an unrelated doctor. All passed in the complete
  affected-module suite: 125 backend tests; 227 frontend tests and production
  builds passed. Temporary Redis stopped. The retained synthetic app dataset was
  not migrated/reset; the migration was verified in test schemas only.
- Updated the current context and Phase 6F1 evidence, keeping wider Clinical/File
  access, shared-treatment creation UI and the full referral gate open. Next task:
  integrate the live care decision with same-organisation finalised Clinical reads.
- Final focused follow-up: 12/12 migration/care tests passed after canonical-admin
  and rejoined-recipient coverage refinements. All project applications are down;
  zero owned synthetic runtimes remain. Shared PostgreSQL and unrelated Apache
  were preserved. No Docker, cloud provisioning or central audit history added.
- Started explicit second-opinion/shared-treatment referral types and separate
  accepted-care participation. Existing referrals must remain selected-only second
  opinions; Clinical/File consumers must enforce the new authority before the
  shared-treatment UI is enabled. Verification is pending; no feature is yet closed.
- Fresh-checkout/empty-data verification remains a final gate; no Docker or Azure
  provisioning is added. One next task: verify the referral care-authority slice.

### 2026-09-20 - Windows recycled-parent cleanup repair

- The first ordered run passed ten stages: retained generation, 101 isolation
  checks/38 migrations, native dependencies, identities (51), scheduling (32),
  Clinical (31), and both file repeats (20 each). Messaging shutdown then refused
  Communication because Windows reported an unrelated browser helper as its child.
  The helper was created two days before this JVM: its original parent PID had
  been recycled. The runner correctly recorded failure, not complete acceptance.
- Other temporary services/helpers stopped; the exact Communication process and
  its private ownership record remained for guarded cleanup. No unrelated browser
  process is authorised for termination. Tool approval was temporarily rate-limited;
  work resumed after the stated reset time, with fresh PID/creation-time checks.
- Added creation-time-aware parent/child selection. Exact JAR/run-marker ownership
  remains required; older apparent children are ignored, unknown newer children or
  incomplete metadata fail closed. Added three targeted regressions covering the
  observed stale-parent case and refusal/security boundaries. Validation pending.
- Next task: verify the repair, stop only the recorded synthetic Communication
  process, then replay the ordered setup with retained data and bounded helpers.
- Validation: all 19 native-runner tests and all 136 default tooling tests pass
  (one opt-in setup safety test skipped by default). The real CIM query identifies
  zero actual children for the retained JVM. Exact record/JAR/run-marker checks
  authorised stopping that JVM only; the unrelated older browser process remains.
  Removed only its stale runtime ownership record after the process/port stopped;
  all synthetic data and logs are retained. Fresh preflight passes; the final
  cleanup audit reports zero project listeners, with shared PostgreSQL retained.
  The complete 16-stage acceptance must be rerun against this repaired toolchain.
- Final outcome: the repaired ordered run passes all 16 stages in 43 minutes.
  Identity/scheduling/Clinical/file/file/message checks pass 51/32/31/20/20/51;
  retained referral Clinical/File/restart checks pass 24/15/24 with the grant still
  revoked. Both real-browser retained-message runs pass 45 assertions each; these
  do not replace the original 48-assertion fresh-delivery evidence with a new-send
  claim. All 58 existing identities and the active generation are preserved.
- The final private report is COMPLETE with cleanup verified and unchanged source/
  artifact fingerprint. The operation lock is released; no application ownership
  records, project listeners or owned synthetic runtimes remain. Shared PostgreSQL
  5432 is retained. The earlier failed report remains evidence, not overwritten.
  README, context, review and native/bootstrap guides now distinguish this verified
  installed-machine replay from fresh empty-generation and clean-machine work.
- Next task: fresh source-checkout/empty-generation acceptance without changing
  the retained generation. Phase 1 overall, remaining Phase 6, Phase 7 hardening/
  Audit and Phase 8 pre-cloud acceptance/CI remain open; no Azure readiness claim.

### 2026-09-19 - Ordered native setup/demo gate

- Started the remaining Phase 1 orchestration task after the verified messaging
  48/45 gate. Existing synthetic workflows remain the implementation source; no
  Docker, installation, Azure provisioning or new healthcare module is added.
- Added an async-context operation-lock wrapper so a single serial sequence can
  call existing locked commands without releasing ownership between stages.
  Independent callers/processes still acquire the exclusive filesystem lock.
- Added fixed 16-step setup contracts, strict check/run arguments, approved-version
  checks, identifier-only retained-data digests and fail-fast checkpoint/cleanup
  rules. No reset, force, arbitrary path/command or automatic reconciliation flag
  is exposed. Implementation and regression/native verification are in progress.
- Next task: finish the read-only preflight/ordered runner, verify safety tests and
  replay the retained synthetic workflow serially with all helpers stopped.
- Added read-only preflight for Windows/Node 22/Java 21/PostgreSQL 18, installed
  Memurai, pinned Kafka/SeaweedFS, Chrome/Playwright, frontend lock consistency,
  twelve packaged JARs and stale-source detection. The fixed serial runner holds
  the generation lock, records private per-run stage outcomes, verifies stopped
  ports around every step and preserves existing identifiers/commands across
  all stages. Input fingerprints bind evidence to consistent source/artifacts.
  Pending: safety tests, real preflight and retained native replay. No pass claimed.
- Added unit regressions for nested/exclusive lock ownership, detached-descendant
  cleanup, argument/version/port refusals, identifier privacy/preservation, serial
  ordering, repeat revalidation and failure/cleanup checkpoints. Added an opt-in
  native guard test: retain a foreign occupied listener, refuse a competing CLI,
  inject failure inside owned Redis, verify shutdown/restart and unchanged generation.
  The setup gate never skips stages based on earlier reports. Validation pending.
- All 133 default tooling tests pass (one opt-in native setup test skipped by
  default). The real read-only preflight passes with the installed toolchain,
  matching frontend dependency lock and all twelve fresh packaged JARs; it starts
  no application/helper services. The opt-in native ownership/failure test is
  running before the complete retained-data sequence. Full ordered success and
  clean-machine acceptance are not yet claimed.
- The opt-in native setup guard test passes: foreign listener retained,
  competing process refused, injected owned-Redis failure cleaned up, Redis
  restart/authentication successful, generation unchanged, outer lock released.
  Started the complete 16-stage retained-data replay. The database stage preserves
  the active generation and migration verification passes all 101 isolation
  assertions with all 38 migrations validated, zero pending. Documented check/run,
  exact stage ordering, reports, reruns and crash/manual-lock boundaries.
- The first six ordered stages now pass, including native dependencies and 51
  Gateway identity/staff assertions; Auth reports eight retained accounts and zero
  creations. The sequence tracks 58 existing identifiers. Added root onboarding
  links and clarified that retained sharing/message replay does not manufacture
  fresh positive-access or delivery evidence. Fresh empty-generation/clean-machine
  acceptance remains separate from this in-progress installed-machine replay.

### 2026-09-19 - Live browser messaging and WebSocket acceptance

- Started the next bounded gate: real browser logins, two doctor sessions,
  message WebSocket delivery, Kafka-projected notification delivery and fresh
  process recovery. A separate synthetic conversation preserves older fixtures.
- Inspection found Communication's WebSocket origin hard-coded to localhost:5173,
  ignoring FRONTEND_ALLOWED_ORIGINS used by Gateway/Notification and the isolated
  127.0.0.1 browser. Added a validated exact HTTP(S) origin allowlist and shipped
  environment mapping; no wildcard, credential-bearing or path origin is allowed.
  Authentication, CSRF, membership and participant checks are unchanged. Added
  property-binding, endpoint-wiring and accepted/denied-origin regressions.
- Next task: verify/package the origin fix, run the real browser delivery and
  restart-recovery gates, then stop every owned helper. No live pass claimed yet.
- Added an isolated live/recover browser runner using real Chromium logins,
  exact organisation selection, existing frontend components and a Gateway-only
  loopback proxy. A private journal records the browser's real message command
  before it is forwarded; no HTTP response or WebSocket frame is fabricated.
  Captured observations retain identifiers/checkpoints, never CONNECT credentials.
  The separate fixture checks recipient message/notification streams, Kafka inbox
  persistence, browser reload recovery, unrelated-user and organisation-switch
  denials, and mobile/desktop layout. Services stay in the seven-app collaboration
  batch; browser, frontend, sessions and helpers have finally-based cleanup.
  Tooling safety tests and real native execution are pending.
- Communication origin repair passes all 80 Communication and 27 shared-session
  tests and packages successfully (107 tests, zero failures/errors/skips). The
  authenticated private Redis helper is stopped. Added eight tooling regressions
  for browser journal/provenance, Gateway-only paths, immutable pending commands,
  live/recovery evidence, bounded fragmented STOMP parsing and credential/body
  suppression. Background checkpoint failures are caught and cause a failed gate;
  safe diagnostic counters replace raw browser errors that could include secrets.
- All 116 tooling tests pass. Inspection also found a frontend reconnect gap:
  the messenger's onConnected callback was empty, so a socket-only interruption
  could leave history stale while HTTP remained online. It now invalidates the
  active organisation's conversation list and selected message history on connect,
  retaining REST as the authority. Added a focused reconnect regression; frontend
  verification and the already-started native browser batch are in progress.
- Ten focused messenger regressions and the production build pass. The first
  native attempt created/recovered only its separate conversation, then failed
  before Chromium login because dynamic import of Playwright's CommonJS entry
  exposed only a default export. Corrected the module loading; no message was
  sent and every application/helper stopped. Added a tested browser-only control
  that closes the actual message socket without changing native construction,
  fabricating frames or taking HTTP offline. The gate now requires a new real
  subscription and REST-history refresh before its separate full-page recovery.
- The second live attempt connected Notification but Communication upgrades
  returned HTTP 400 before any message send; every owned helper stopped. Inspection
  found the reserved /conversations/ws endpoint can lose to the generic REST
  /conversations/{id} handler. Added a full-context handler-selection/role regression
  before changing mapping priority. Google Fonts are intentionally blocked by the
  isolated browser; the runner must distinguish that known static asset from a
  forbidden off-origin API. All 44 frontend test files have passing cache results;
  a captured full-suite completion is still required. Next task remains the live
  browser delivery/restart gate after resolving the routing failure.
- The browser runner now classifies only the existing exact Google stylesheet
  and font resource origins as expected blocked design assets. They still never
  leave the browser; all off-origin fetch/XHR/API attempts remain failures. Added
  resource-type, host/port, credential and lookalike-origin regression cases.
- Confirmed the route collision with a failing full-context regression: Spring
  selected HandlerMethod instead of WebSocketHttpRequestHandler for the authenticated
  /conversations/ws request. Gave only the registered WebSocket mapping priority
  over MVC and retained HTTP/STOMP authentication, membership, CSRF and role gates.
  The regression also checks anonymous/receptionist denials. All 118 tooling tests
  pass; backend rerun/package and the real browser gate are next.
- The mapping-priority repair passes all 81 Communication tests plus 27 shared
  session tests and executable-JAR packaging (zero failures/errors/skips).
  The private test Redis stopped. The captured full frontend suite passes all
  226 tests in 44 files with two workers. Restarted the seven-app live browser
  gate against the repaired package; delivery is not yet claimed complete.
- The next native run proved HTTP upgrades now succeed but STOMP CONNECT is
  rejected, with no message written and all helpers stopped. Inspection of the
  installed Spring Security class confirms it selects the raw CSRF override by
  the exact bean name csrfChannelInterceptor. Communication used a different
  name, leaving the XOR interceptor active while the SPA sends the cookie-bound
  raw token; Notification already uses the correct name. Added actual embedded
  WebSocket tests for the configured cookie namespace, successful subscription,
  missing/wrong CSRF, foreign origins, role/membership denial and forbidden queue
  subscriptions before repairing this second handshake mismatch.
- The positive real-socket regression failed with the original bean name.
  Registered Communication's existing raw-token interceptor under Spring's exact
  csrfChannelInterceptor name; CSRF validation is retained, not disabled. The
  five socket security regressions and complete affected-module package are
  pending. Next task remains live delivery plus retained restart recovery.
- All five new real-socket regressions pass after the bean-name repair. The full
  Communication/shared-session package passes 113 tests (86/27), zero failures,
  errors or skips; the private Redis helper stops. Added operator instructions for
  live/recover, prerequisite Chrome/frontend dependencies, Gateway-only transport,
  separate immutable fixture, expected blocked fonts and fail-closed recovery.
  Documented origin/routing/CSRF/reconnect configuration; native browser evidence
  remains pending while the next isolated batch runs.
- All three real browser identities now establish both authenticated private
  streams. The send check stopped at the first non-201 response while the real
  HTTP client can retry one CSRF 403; the previous diagnostic did not retain that
  status. No positive message/delivery checkpoint was recorded. The runner now
  observes the actual bounded retry and prints status codes only. Transient server
  ERROR frames are counted separately from parsing/content failures; a usable
  subscription must be re-established, never a rejected active connection.
- Added explicit --reconcile-empty recovery only for an uncommitted command with
  no positive delivery evidence. It requires a new process batch and authorised
  empty history, retains the abandoned request ID in the private journal, and
  never deletes/replaces a committed message. Normal retries still refuse changed
  pending IDs. Regression cases cover nonempty history, positive evidence and
  changed/duplicate command histories. Live acceptance is still pending.
- All 119 tooling regressions pass. Documented the explicit empty-history-only
  reconciliation command and retained-ID safeguard. Started that guarded live
  run; it must refuse if any previous send actually committed. No domain data,
  clinical fixture, stored file or existing message is reset by this workflow.
- Live browser messaging acceptance now passes all 48 assertions with real
  Chromium, Gateway, Kafka and both private streams. The fresh run confirmed
  empty history before reconciling one abandoned command ID, then the actual UI
  sent one immutable message. Its exact recipient frame and Kafka-notification
  frame are privately recorded; persisted history/inbox, socket-only reconnect,
  full-page recovery, unrelated-doctor denials, context-switch cleanup and all
  three viewports pass with no mocked response/frame. Sessions, Chromium, Vite,
  all seven apps and every owned helper stopped before the report was written.
  Updated the app-wide review with the verified origin/routing/CSRF/reconnect
  repairs. Next task: complete the separate fresh-process retained-message and
  notification recovery run (started); Phase 6/cloud readiness remain open.
- Fresh-process browser recovery now passes all 45 assertions with the same
  message and notification; freshDelivery is false and no duplicate is created.
  Together the real live/recovery commands pass 93 assertions. Both reports are
  written only after successful cleanup. Final listener/process audit: zero
  project listeners and zero owned synthetic runtimes, shared PostgreSQL 5432
  retained; unrelated IDE tooling is not stopped. All 119 tooling tests, 226
  frontend tests and production build, 113 affected backend tests and executable
  package, runner syntax and scoped diff/whitespace checks pass. Updated context,
  bootstrap/operator guidance and app review; the Phase 6B messaging live gate is
  verified without claiming full Phase 6 or Azure readiness. One clear next task:
  finish the older Phase 1 ordered native setup/demo gate with prerequisite,
  retained-repeat and cleanup verification; clean-machine evidence stays distinct.

### 2026-09-19 - Selected-sharing live acceptance and browser follow-up

- Resumed after the approval-service usage window prevented the selector-label
  patch; that rejected command did not run. The retained final Clinical job has
  now completed successfully and stopped every owned application/helper.
- Native selected-sharing acceptance passes 81 Gateway assertions in serial
  seven-app batches: Clinical/source/expiry 28, File/revocation 29, and fresh
  Clinical revoked-grant repeat 24. The same synthetic records and commands are
  retained. Verified selected file bytes, unselected-file and wrong-role/tenant
  denials, one-time token replay denial, immediate revocation including an
  already-issued file token, and Clinical denial after a fresh restart.
- Browser-contract verification found ambiguous exact labels on the two new
  nested selects. Added accessible names matching their visible labels; targeted
  tests, production rebuild and desktop/mobile browser rerun follow. The prior
  full frontend suite passed 225 tests; the unfinished browser run is not a pass.
- Next task: live two-doctor browser/WebSocket acceptance. Phase 6 and cloud
  readiness remain open; no Docker or Azure work is authorised by this slice.
- The label repair passes all nine conversation-form regressions and the
  production/typechecked build. Desktop source-picker browser acceptance passes.
  The mobile run correctly hides the existing compact header badge by design;
  corrected that test assumption to require the visible page-level no-access
  explanation and false access contract instead. No responsive layout changed.
- Source-picker browser checks now pass at 1440 and 375 pixels. The full browser
  rerun encountered a cancelled-animation promise in its existing viewport helper;
  it now waits for animation settlement before checking the current dialog bounds.
  This changes only the test wait, not rendering, API responses or layout criteria.
- Reconciled the context, native-development guide, synthetic bootstrap commands
  and app review with the 81 verified live checks and the remaining boundaries.
  The previous claim that no referral seed exists is superseded. The remaining
  browser/WebSocket/full-demo and clean-machine gates are still explicitly open.
- Final browser-contract rerun passes all 34 desktop/mobile scenarios, including
  the source picker, reviewed referral send/draft, recipient previews, denial
  disposal, multi-role routing and clinical administrative-role denial. These
  use intercepted synthetic HTTP and blocked real sockets, not live delivery.
  Tooling rerun passes 108 tests; Node syntax and scoped git diff --check pass.
  Final listener audit finds zero project listeners (including frontend, Redis,
  Kafka, storage, isolated PostgreSQL and service ports). Shared PostgreSQL 5432
  remains available for unrelated databases. All synthetic data is retained.

### 2026-09-18 - Explicit post-finalisation collaboration source

- Confirmed the workflow mismatch: author-owned finalised referral sources are
  available in Clinical/UI, while Communication creation/send requires an active
  appointment. Completing the encounter therefore blocks the documented handoff.
- Started a narrow repair: optional sourceConsultationId is checked through
  Clinical's existing internal metadata endpoint and its live original-author
  membership gate. Require the exact organisation, patient, author and FINALIZED
  source. No clinical content, permanent care authority or implicit grant is
  returned; selected access still requires consent, acceptance and current grants.
- Added the bounded non-redirecting Clinical client, explicit context selector,
  optional request fields and Communication-owned additive V3 source-reference
  migration with immutability constraints. Existing no-source commands retain the
  Scheduling care check; explicit-source denials/outages never fall back to it.
  Implementation/tests/native acceptance are in progress, not marked complete.
- Next task: finish immutable command integration and the frontend source field,
  then verify the repair and the patient-linked selected-sharing live journey.
- Wired conversation/referral creation and draft send to the explicit source
  selector. The stored source participates in idempotency checks and is immutable;
  it is deliberately absent from recipient DTOs/events. The existing referral
  composer now sends its reviewed finalised consultation ID with the frozen
  command; no layout or recipient access policy changed. Legacy appointment-only
  requests retain their existing path. Regression/build/live gates are pending.
- Added client metadata/boundary/privacy/outage regressions and real owned-schema
  HTTP/persistence tests for completed-care mentions, draft send/revalidation,
  no implicit grant, recipient source-ID suppression, source-bound retries,
  exact denial/no-fallback behavior and database source immutability. Existing
  Scheduling-only regressions remain in place; full verification follows.
- Frontend verification passes 49 focused tests across five files and the
  production/typechecked build. Clinical passes all 84 tests and packages; shared
  session passes 27. Communication discovers 75 tests: the 12 new source/client/
  HTTP cases pass, but its existing native Redis cache test cannot connect because
  global Redis is deliberately stopped. Added optional environment-only test
  authentication so the existing port override can use the private 16379 helper;
  rerun with that owned helper, without skipping the test or restarting global Redis.
- Implemented a separate API-only referral acceptance runner in bounded seven-app
  Clinical/Communication and File/Communication batches. It journals source-bound
  mentions, exact diagnosis/file selections and a separate short medication expiry;
  tests pre-acceptance denial, minimal selected content, role/tenant isolation,
  unchanged originals, unselected files and outstanding-token revocation. A final
  Clinical rerun verifies the same revoked grant. No source/care bypass, replacement
  resources, cross-service SQL or real patient data. Live verification is pending.
- Communication rerun passes all 75 tests, shared session 27, and packaging with
  authenticated private Redis 16379; the owned helper stops afterward. Together
  with Clinical's 84 tests, 186 backend tests pass for this repair. Added strict
  referral journal/command/response and shared-download tooling regressions.
  The seven-app live batch intentionally excludes Scheduling, so it does not
  count a missing Scheduling dependency as evidence of active-care denial.
- All 108 tooling tests pass. The active synthetic generation revalidates 38
  service-owned migrations (Communication now V3), with 101 isolation assertions.
  The real Clinical/Communication acceptance batch is running. Also wired the
  existing conversation form to optional paginated author-owned finalised source
  metadata, without loading clinical content. Context changes discard form state;
  source eligibility is rechecked before submission and unchanged retries retain
  their command ID. Frontend regressions/build for this additional gap are pending.
- Added focused conversation-form regressions for optional metadata-only sources,
  unchanged active-care/unlinked commands, no fallback after source denial/outage,
  source-bound recovery retries and organisation-switch state disposal. Existing
  shared form controls/styles are reused; no frontend redesign or new authority.
- Live Clinical/Communication gate passes 28 real Gateway assertions: explicit
  patient mention without access, pre-acceptance denial, exact diagnosis read,
  separate medication expiry, role/record denials and unchanged signed originals.
  All seven applications and helpers stop afterward. File/revocation gate follows.
  The full frontend suite passes 225 tests in 44 files and the production build.
  Added desktop/mobile browser-contract coverage for the source picker; this uses
  intercepted synthetic contracts, explicitly blocks real sockets, and does not
  substitute for the separately tracked live browser/WebSocket acceptance.

### 2026-09-18 - Protected-file recovery and live messaging verification

- Resumed after the approval service usage window prevented the previous patch.
  That patch did not execute. All isolated helper/application ports are closed;
  shared PostgreSQL 5432 and a separately started listener on 6379 remain active.
  No process has been stopped by name or adopted into the synthetic environment.
- The previous bounded File diagnostic confirmed STORED/PENDING: upload committed
  before the response assertion failed. Missing-CSRF PUT returned 403 and anonymous
  GET 401, both without cookies. Existing file bytes and quarantine state remain
  intact; recovery must reuse the same file, not upload a replacement.
- Binary handling now permits only the configured demo CSRF cookie to be refreshed
  or cleared, matching the SPA contract; auth, servlet-session and unknown cookies
  remain denied with redacted status/category diagnostics. The initial successful
  upload cookie name was not captured, so its exact cause is not yet verified.
  Added allowlist regression coverage and anonymous-client cleanup protection.
- Next task: run tooling and the protected-file recovery/repeat gate, then clinical
  repeat and messaging/Kafka-inbox checks. No cloud readiness or new phase claimed.
- All 95 tooling tests and whitespace checks pass. Started the guarded serial
  file recovery/repeat, clinical repeat and messaging first/repeat sequence.
- Identified the separately auto-started Memurai service as the documented Sahha
  native cache. Rechecked its exact executable/service PID/listener ownership,
  no application clients, no replicas and an empty keyspace, then gracefully
  stopped it with SAVE. Port 6379 is closed; no data was deleted, startup policy
  changed or unrelated/shared PostgreSQL service stopped.
- Added regression coverage for anonymous CSRF-cookie disposal without logout and
  malformed-cookie redaction. Existing exact status, storage and sharing checks
  remain unchanged; live file verification is still pending its batch result.
- File recovery passed 22 real Gateway/storage checks and a fresh-process repeat
  passed 20, retaining the original document and bytes. Quarantine, owner/role,
  stolen-grant and one-time download boundaries passed; all owned helpers stopped.
  Synthetic scan only, not malware-scanner validation. Clinical repeat is running.
- Added an explicit files-unselected seed for a second, separately journalled
  synthetic attachment needed by selected-versus-unselected referral denials.
  The primary is preserved; only the two known fixture names are allowed, with
  duplicate/changed metadata refused. This also enables a genuinely fresh upload
  response check after the earlier committed-response failure. Added preservation/
  refusal tests and counts-only CSRF-update evidence; live validation remains pending.
- All 98 tooling tests and whitespace checks pass. Updated native/bootstrap guides
  with verified primary-file recovery/repeat evidence and the explicitly pending
  unselected fixture. The original upload response's cookie name remains unknown;
  successful recovery is not misreported as a fresh-upload transport recheck.
- The next-day fresh-process clinical repeat passed the same 31 Gateway/Kafka
  assertions, retaining the signed record/correction and completed appointment.
  All owned helpers stopped. Messaging first/repeat verification is now running.
- The first messaging run stopped safely before creating its journal/conversation:
  Communication's existing page DTOs use content, while Notification uses items.
  The harness reused the identity/notification parser incorrectly. Added a strict
  service-specific content parser and corrected fake contracts, with empty/full/
  wrong-shape/truncated-page regression coverage. Production contracts are unchanged;
  rerun tooling and live messaging before claiming success. All helpers stopped.
- All 99 tooling tests and whitespace checks pass after the pagination repair;
  the guarded messaging and fresh-file sequence is running. Strengthened the
  two-document fixture check to reject duplicate resource IDs as well as filenames,
  so a malformed response cannot pass the selected/unselected identity boundary.
- The corrected messaging run created its conversation/message but Notification
  returned 401 before an inbox checkpoint. All owned helpers stopped. Source
  review found a real production configuration mismatch: Notification used
  AUTH_ACCESS_TOKEN_COOKIE_NAME and AUTH_SECURE_COOKIES instead of the shared
  AUTH_ACCESS_COOKIE_NAME and AUTH_COOKIE_SECURE used by Auth and other services.
- Notification now prefers canonical settings, retaining legacy names only as
  fallbacks. Added shipped-property binding, configured-cookie resolver, secure
  CSRF-cookie, canonical-precedence and invalid-value refusal tests. No role,
  tenant or resource permission was relaxed. Build/full Notification regression
  and live recovery/repeat remain required before this fix is marked verified.
- Notification's first full regression discovered 87 tests with one failure in
  the new SameSite header assertion (cookie binding, resolver and Secure checks
  passed). Corrected the assertion to compare cookie attribute names/values
  case-insensitively while still requiring Lax; no production cookie policy was
  changed. Shared-session's 27 tests passed. Full Notification rebuild and live
  workflow verification are still pending.
- The second run ruled out attribute casing. Local dependency bytecode confirms
  Spring Security supplies SameSite via Servlet 6 Cookie.setAttribute, while
  Spring's mock response serializes it only for MockCookie. The regression now
  asserts the actual cookie attribute, root path and SPA-readable CSRF setting;
  production behavior is unchanged. Rerun required before claiming success.
- Notification/shared-session Maven verify now passes all 114 tests (87 + 27),
  zero failures/errors/skips, and packages Notification in 46 seconds. All five
  shipped-cookie configuration regressions and 99 tooling tests pass; whitespace
  checks pass. Started the serial messaging recovery/repeat, unselected fresh
  upload, primary preservation and unselected repeat gates. Live results pending.
- Added a tooling source-contract regression across Auth, Gateway and seven
  resource APIs: shipped properties must prefer the same canonical access/CSRF/
  secure-cookie settings that the isolated launcher supplies. Inherited legacy
  settings cannot escape the clean child environment. This complements, rather
  than replaces, Notification's real Spring binding and HTTP integration tests.
- All 100 tooling tests pass. Live messaging now reaches and persists Doctor B's
  real Kafka inbox notification using the repaired cookie namespace. The batch
  then failed at the patient denial expectation: Communication's principal needs
  org_id, so a context-free patient is rejected with 401, not the harness's 403.
  Confirmed the retained notification checkpoint and source principal contract;
  changed only that exact harness expectation/fake, with separate 401/403/404
  role-denial coverage. No production authorisation changed. Helpers stopped;
  full recovery/repeat and the queued fresh-file gates still require rerunning.
- Messaging recovery now passes 51 real Gateway/Kafka assertions: the same
  conversation, immutable message and private recipient notification are reused;
  conflicting replay, roles, unrelated doctor and other-organisation access are
  denied. All owned helpers stopped. All 101 tooling tests and whitespace checks
  pass. Fresh-process messaging repeat and fresh-file verification are running;
  no WebSocket, patient-mention or referral acceptance claim is made.
- The fresh-process messaging repeat also passes 51 assertions, retaining the
  same conversation/message/notification, with no duplicates. Both collaboration
  batches fully stopped. The serial second-document upload, primary preservation
  and second-document repeat are now running. Messaging REST/Kafka acceptance is
  verified; WebSocket and patient-context/referral acceptance remain separate.
- Fresh second-document upload passes 24 real Gateway/storage assertions. Its
  private report confirms a distinct file ID on the same consultation, cleared
  upload credentials and eight allowlisted CSRF-cookie updates; no auth/session
  cookie was accepted. The historical first-upload cookie name remains unknown.
  Both-document repeats are still running. Focused frontend Notification REST,
  Communication REST, Notification realtime-client and notification-centre
  regressions pass (13 tests across four files, one worker); no frontend source
  or design changed. The synthetic scan hook is not a malware scanner.
- The original-file preservation repeat passes another 20 Gateway/storage checks
  after the second upload, with identical bytes and retained identity. The final
  second-file fresh-process repeat is running. Reconciled context, README and
  native/bootstrap guides with verified clinical, messaging, fresh-upload and
  targeted regression evidence; the remaining repeat and larger referral/browser/
  clean-machine gates stayed open pending their own results.
- Final second-file fresh-process repeat passes 20 checks. The full serial
  sequence passed 166 Gateway/Kafka/storage assertions (51 + 51 + 24 + 20 + 20),
  preserving both documents and the same conversation/message/notification.
  Reports agree on the active generation and distinct file IDs on one consultation.
  Final listener audit finds zero project application/frontend/Redis/Kafka/storage/
  isolated-PostgreSQL listeners; shared PostgreSQL 5432 remains deliberately active.
- Updated context, README, native/bootstrap guidance and application review with
  verified evidence and remaining limitations. No frontend design, patient-data
  access policy, Docker setup or Azure resources changed. No whole-platform fresh
  regression, live browser/WebSocket, real scanner or cloud-readiness claim follows.
  Next: the patient-linked messaging/selected-referral demo, including the explicit
  post-finalisation care handoff; current completed appointments do not imply
  ongoing care or permit a test-only authorisation bypass.

### 2026-09-17 - Kafka startup regression and remaining application batches

- Resumed from the completed three-service rebuild. All eight Auth/Organisation/
  Patient application-context assertions pass, including producer auto-wiring in
  each affected service. All three executable JARs rebuilt successfully (80 s).
  Full affected-service regression and live Kafka-enabled startup remain pending.
- 59 tooling tests pass. The native dependency-occupied reset refusal passed,
  preserving the active generation and unrelated listener; the destructive/reset
  lifecycle gate was deliberately not enabled. No generation was replaced.
- Next: rerun collaboration/Kafka and Audit, then complete workflow seeding and
  remaining pre-cloud acceptance. No cloud readiness or deployment is implied.
- Auth's two Redis-enabled integration contexts now accept an optional test-only
  password environment variable, allowing the broader regression to reuse the
  authenticated generation-owned helper. No credentials enter command arguments
  or test source; existing uncredentialled developer-test defaults are unchanged.
  Broader regression pending after the current application batch releases its lock.
- Started the next foundation seed slice: duplicate-aware synthetic registration,
  explicit patient account link, two doctors' availability and an idempotent booked/
  confirmed/checked-in/started appointment, all through real Gateway contracts.
  Existing data is checked rather than overwritten; the booking command is saved
  before submission for interrupted-run recovery. Implementation validation pending;
  no workflow completion claim yet. The launcher uses the seven-app foundation batch.
- Added workflow tooling tests for repeat/no-duplicate behavior, committed-response
  loss and stable booking recovery, edited-data refusal, foreign context rejection,
  argument restrictions and all-client logout cleanup. Fake-contract tests do not
  replace the pending real Gateway/database run.
- Collaboration passed 63 operational checks with Kafka publishing/consuming
  enabled; Audit passed 54. Both verified Config consumption and Gateway role
  boundaries and stopped every owned helper. All four batches now cover twelve
  distinct applications (243 operational assertions across 27 application starts).
- All 67 tooling tests and whitespace checks pass. Running full Auth/Organisation/
  Patient regression with authenticated disposable Redis, followed by first/repeat
  scheduling workflow checks. No intercepted-browser/mock result is counted as
  real workflow acceptance.
- Updated bootstrap instructions with verified application-batch coverage, the
  dependency-aware reset safety boundary, and the new scheduling seed command
  clearly labelled pending live validation. Full clinical and notification
  acceptance remains separate; no completed phase was inferred from smoke tests.
- Full affected-module regression and packaging passed in 177 seconds: 346 tests
  (175 Auth, 87 Organisation, 57 Patient, 27 shared session), no failures/errors/skips.
  The authenticated Redis helper stopped before the real scheduling seed started.
- Prepared the subsequent clinical seed as another seven-application batch:
  structured synthetic draft, finalisation, attributable append-only correction,
  immutable-write/role denials, clinical summary and real Kafka appointment
  completion. It requires the verified scheduling report and never rewrites
  existing non-fixture draft/final content. Validation remains pending.
- First live scheduling seed passed 40 Gateway assertions: patient duplicate
  detection/link, two availability schedules, one replay-safe appointment through
  IN_PROGRESS, patient status visibility and five resource/role denials. All owned
  helpers stopped. The fresh-process repeat is running; clinical content not yet seeded.
- Added clinical tooling coverage for immutable first/repeat results, interrupted
  finalisation/correction recovery, changed-content refusal and mandatory Kafka
  completion evidence. Generation/scope reports are validated before startup.
- The fresh-process scheduling repeat passed 32 Gateway assertions without
  replacing the patient, availability or appointment. Both batches stopped all
  owned applications, Kafka, Redis and isolated PostgreSQL. All 74 tooling tests
  and whitespace checks pass. Starting first/repeat clinical/Kafka acceptance.
- Implemented the following protected-file seed in its own seven-service batch:
  deterministic synthetic PDF, checksum upload through Gateway, CSRF/quarantine
  denials, explicit local synthetic scan, author-bound one-time download, stolen-
  grant/role denials and retained-object repeat verification. Upload tokens remain
  private and are removed from the journal after stored metadata is verified.
  Lost/expired negotiation without a usable ticket fails closed without replacing
  the existing file. This is not a malware-scanner claim; validation is pending.
- The first clinical run created/finalised/corrected its synthetic record, but the
  deep-equality immutability check failed; helpers stopped. The harness compared
  an in-memory command response to a reloaded record, where Instant precision can
  be normalised by the database. Changed the check to establish a persisted baseline
  before denied writes and require exact equality with another persisted read.
  Added timestamp-normalisation coverage; real recheck is required before success.
- Added protected-file tooling tests for retained bytes/identity, response-loss
  recovery, changed metadata and unusable-ticket refusal, private header-bound
  Gateway transfers, deterministic PDF structure and redacted errors. Synthetic
  scan evidence explicitly reports that malware scanning is not verified.
- All 84 tooling tests and whitespace checks pass. Reconciled the project snapshot
  and README with the verified patient seed, application batches and Kafka fix;
  unverified clinical/file/full-demo work remains explicitly open.
- The persisted-baseline recheck passed immutable-write denial and verified real
  Kafka appointment completion, then exposed an incorrect harness expectation:
  Scheduling deliberately grants patient-summary access only for CONFIRMED,
  CHECKED_IN or IN_PROGRESS care, not COMPLETED. The harness now tests active-care
  summary access before completion, denial afterward and continued author-only
  signed-record access. No production read permission was broadened. An explicit
  follow-up/care participation is needed for the later referral journey.
- After a terminal session became unavailable, checked saved reports and listeners
  before restarting: no owned helpers remained; shared PostgreSQL was preserved.
  The restarted clinical gate stopped cleanly on its patient-token denial check.
- Corrected clinical/file harness expectations to match their staff-context JWT
  validators: context-free patient 401, wrong staff role 403, unrelated doctor 404.
  Exact denial statuses remain asserted; no production authorisation changed.
  Tooling and live rechecks are required before marking this slice verified.
- A sandbox helper ACL failure prevented normal commands and patching. Continuing
  only scoped repository work through approved elevated execution and the installed
  patch tool; no sandbox ACL, unrelated service or machine setting was changed.
- All 84 tooling tests and whitespace checks pass after the exact-status repair.
  The live clinical/file sequence is running with automatic ownership cleanup.
- Prepared the subsequent seven-app collaboration seed: persisted request IDs,
  replay-safe immutable message, real Kafka private-inbox projection, metadata
  minimisation, role/participant/tenant denials and owned read markers. No patient
  reference is attached and no patient-record or WebSocket acceptance is claimed.
  Tooling/live validation remains pending; current next task is still the clinical/
  file gate, followed by verification of this foundation demo slice.
- Added messaging tooling coverage for unchanged repeat identities, committed
  conversation/message/read response loss, changed-content refusal, missing Kafka
  projection, notification-content leakage, foreign journal context and cleanup
  even when logout fails. Included this suite in the root tooling command; its
  execution and the real collaboration seed remain pending.
- Clinical live recovery/repeat verification passed 31 Gateway/Kafka assertions;
  its owned applications and dependencies stopped before the file gate began.
  Corrected a syntax error in the new messaging test file; rerunning tooling.
- All 94 tooling tests and whitespace checks pass. Reconciled bootstrap/review
  documents with completed application batches, 346 affected backend regression
  tests, patient seed and clinical recovery evidence. Documented file/message
  commands as implemented but not yet live-verified. The next task is the running
  protected-file first/repeat gate, followed by clinical repeat/messaging verification.
- The first live file gate failed at the binary-response no-cookie assertion;
  every owned helper stopped and the repeat was skipped. The private journal
  still contains an upload ticket (only existence booleans inspected, no secrets).
  Running a bounded metadata/denial diagnostic that emits only status codes and
  allowlisted cookie names. No authorised upload, deletion, reset or replacement
  is performed by this diagnostic; file completion remains unverified.

### 2026-09-16 - Native infrastructure restart and listener-boundary review

- Resumed the explicitly requested pre-cloud work after the previous approval
  service usage window elapsed. All project/helper ports were stopped at resume;
  shared PostgreSQL remained running. No unrelated service was stopped.
- All 53 tooling tests and `git diff --check` pass. The new strict storage listener
  recheck failed and automatically stopped its owned process. Investigating the
  actual socket boundary before marking the storage bootstrap complete; only
  allowlisted numeric listener diagnostics may be printed, never credentials.
- Next: resolve/verify exact storage listeners, run infrastructure repeat/refusal
  gates, and document the native setup before continuing remaining V1 work.
- Added the opt-in three-component infrastructure gate: repeated real probes,
  unchanged identity/config fingerprints, retained S3 sentinel (not recreated),
  occupied-port and edited-config refusals, and injected callback-failure cleanup.
  Native results are pending; no service is marked complete from TCP checks alone.
- The listener failure identified SeaweedFS 4.41's default Iceberg catalog on
  localhost 8181. Disabled it explicitly (`-s3.port.iceberg=0`), following installed
  help and upstream command documentation. All eight intended HTTP/gRPC endpoints
  were already loopback-bound. No catalog endpoint is needed for Sahha V1.
- Documented native installation boundaries, explicit binary paths, full ordered
  database/infrastructure/identity setup, isolated ports, retained data, private
  credentials and the difference from the normal development launcher. This is
  not a claim of clean-machine/full clinical workflow acceptance. The real
  three-component repeat/refusal gate is running sequentially with bounded helpers.
- The opt-in infrastructure gate passed in 147.7 seconds: all three real probes
  twice, retained cluster/credential/sentinel identities, occupied-port refusal
  preserving the unrelated listener, changed-config refusal with restoration,
  and injected callback-failure cleanup. All eleven helper ports released; only
  ephemeral probe keys/objects were removed, no application data or generation.
  53 tooling tests pass. Next: isolated application batches and workflow seeding.
- Started platform-mode app orchestration while preserving the verified default
  four-service seed mode. Expanded allowlisting requires the batch's own Config
  Server, pins each owned datasource/import, and adds exact PID/listener checks.
  Service-specific environments isolate Redis/S3/HMAC credentials; event delivery
  and synthetic scanning require explicit harness options. Validation is pending.
- Added four bounded temporary app batches covering all twelve applications,
  each with at most seven JVMs. They use generation-owned dependencies, required
  Config Server imports, service-specific secrets and reverse-order cleanup.
  Smoke checks reuse the nine operational-policy assertions per service and add
  consumed Config markers and live Gateway receptionist/patient role checks.
  Full clinical/notification journeys remain separate; batch validation is pending.
- Platform tooling initially passes 57 tests. Updated operational probes to use
  the actual demo access-cookie namespace when checking stale credential isolation,
  and made logout cleanup attempt every temporary client even if one logout fails.
  The first live foundation batch is running; production app code is unchanged.
- Reconciled README and the earlier app review with verified identity/dependency
  completion and Phase 2 status; full-platform/workflow/clean-machine gaps remain
  explicit. All 58 tooling tests and `git diff --check` pass after the launcher
  changes. No normal development data, frontend design or cloud resource changed.
- First isolated foundation batch passed: 63 operational assertions, consumed
  `native-v1` Config markers, real receptionist context/profile denial, protected
  Patient directory routing and non-staff denial. All seven apps and their Redis/
  database helpers stopped. Clinical/File, collaboration/Kafka and Audit batches
  are running sequentially. Documented commands and exact secret-routing boundaries;
  these checks are not end-to-end clinical/referral/notification acceptance.
- Clinical/File passed another 63 operational assertions, consumed Config markers
  and live Gateway role checks; its seven applications and owned helpers stopped.
  The collaboration batch failed at Auth startup, then cleaned up all its helpers.
  Root cause: Auth, Organisation and Patient used the bare Kafka library without
  Boot 4's Kafka auto-configuration starter. Changed those three dependencies and
  added application-context producer-wiring regression assertions; validation pending.
- Added an init/reset refusal for all eleven isolated dependency ports, protecting
  retained Kafka/storage generations even after an interrupted launcher. Unit and
  native refusal-only coverage added; no reset or data deletion is needed to test it.
  Next: verify these fixes and rerun collaboration/Audit application batches.

### 2026-09-15 - Persistent pre-cloud completion and synthetic role seed started

- The user explicitly requested continued work through all pre-cloud gates.
  No Azure provisioning or Docker is authorised; proceed through verified slices
  without treating the database foundation as a completed demo or full phase.
- Added an offline Auth-owned synthetic account seed (not compiled into its
  production JAR), guarded by exact loopback database/owner/generation markers,
  fixed synthetic identities, generated passwords and transactional audit/outbox
  metadata. Re-runs validate existing state without changing passwords or roles.
  Auth's event enum recognizes the two attributable bootstrap event types.
- Added a temporary four-service identity launcher reusing exact JAR/PID ownership
  checks, clean child environment, isolated cookie names and generation-specific
  datasource files. No local secret-file import, SMTP or Kafka publishing is
  enabled. A Gateway-only cookie/CSRF client supports subsequent API-driven setup.
- Implementation and validation are in progress. Next: finish real API org/staff
  seeding and repeat/denial verification, then continue remaining pre-cloud gates.
- Auth packaging/regression passed: 174 Auth tests plus 27 shared session-security
  tests, zero failures/errors/skips. All 44 tooling tests passed before the live
  seed. Added pre-launch exact datasource-file/manifest comparison and malformed
  Gateway JSON redaction; their revalidation and native seed gate are in progress.
- First live run created eight Auth accounts, then exposed a startup race: local
  health was UP before Gateway could discover Organisation. All four applications
  and the owned database stopped on failure. Added a bounded read-only routing
  probe (503 retries only); commands and authentication denials are never retried.
- Added an opt-in native seed/repeat gate with expected synthetic row counts,
  in-memory credential/aggregate preservation fingerprints, logout verification,
  wrong database/owner/generation/password refusals, edited datasource refusal
  before launch and stopped-port assertions. This gate is not yet verified.
- Corrected seed pagination to the existing Organisation API's `items` contract,
  with explicit malformed/multi-page refusal instead of assuming Spring `content`.
  The retry confirms Auth `created=0`; role seeding remains under live validation.
- The native test reports only allowlisted redacted seed errors, not captured
  subprocess contents or account credentials. Default tooling now passes 46 tests.
- First corrected native role run passed 57 real Gateway assertions and expected
  isolated Auth/Organisation row counts. Full opt-in gate passed in 288 seconds:
  repeated setup passes 51 assertions, changes no credentials/identity/staff data,
  creates no duplicate bootstrap audit/outbox intent, logs out all demo sessions,
  rejects five offline unsafe inputs and edited app datasource settings, and
  stops every temporary app/database. Two startup/contract defects found during
  verification were corrected without changing production authorisation.
  Phase 2's seed/authenticated-role exits are complete; deferred onboarding remains
  out of scope. No cloud-readiness claim is made.
- Started the next foundation slice: generation-scoped, authenticated temporary
  Redis with bounded memory/no persistence, exact executable/config/PID ownership,
  scoped-key verification and automatic stop. Native verification now passes:
  anonymous access denied, authenticated write/read/TTL and only-owned-key removal,
  then exact owned-process shutdown. All 49 tooling tests pass. No global service
  or existing Redis configuration is modified. Next: Kafka/SeaweedFS bootstrap.
- Implemented a generation-isolated Kafka 4.3.1 bootstrap candidate: explicit
  installation path, loopback 19092/19093, fresh-empty-only KRaft formatting,
  stable cluster marker, private generated config and exact Java/marker/config
  process ownership. Added a pinned-client probe for cluster identity, nine
  explicit topics and acknowledged producer/consumer roundtrip. Native Kafka
  validation is pending; the Windows-only no-compaction workaround is not a
  production configuration. Existing broker data/configuration is never adopted.
- First Kafka native check passed exact cluster identity, nine explicit topics and
  an acknowledged producer/consumer roundtrip; owned shutdown passed. Restart
  verification is running. Added a SeaweedFS 4.41 bootstrap/probe candidate with
  private generated S3 credentials, separate HTTP/gRPC loopback ports, confined
  filer/object configuration, signed SDK reads, anonymous/wrong-key denials and
  retained generation sentinel. Storage validation remains pending. Redis now
  also uses a unique per-launch config path as its process ownership marker.
- Kafka restart passed without reformatting or duplicate topics. First storage
  native check passed signed roundtrip, anonymous/wrong-key 403s, retained marker
  and deletion of only the temporary probe object. Added actual PID-owned listener
  inspection (all and only expected loopback ports), plus refusal of unmarked
  nonempty storage. Revalidation/restart/negative bootstrap gate is pending.
- Added repeatable API creation/lookup for two organisations, separate admins,
  departments, invitation acceptance, department placement and doctor profiles.
  Eight deterministic synthetic identities include a patient and unrelated
  doctor; Doctor A has a Receptionist role in the second organisation to exercise
  real context switching and stale-token denial. No clinical record access is
  inferred from the seed. Added isolated-environment/Gateway/client/seed guard tests.

### 2026-09-15 - Isolated synthetic database bootstrap and recoverable reset verified

- Added Windows-native PostgreSQL init/start/stop/status/verify/migrate and
  explicitly confirmed generation reset. Fixed port 15432 and private UUID state
  cannot target shared PostgreSQL 5432 or existing development credentials.
- Generates separate restricted database logins and service settings, SCRAM-only
  loopback authentication, bounded memory, no SQL/error-detail logging, operator
  markers and actual cluster identity checks. Shutdown requires exact binary,
  PGDATA, PID record and port; it never changes Windows services or kills by name.
- Reset creates a new independent generation only after applications/old instance
  stop; previous data remains recoverable. No destructive purge/drop is provided.
- Added an offline migration command using the packaged pinned Auth Flyway/JDBC
  runtime, existing service-owned scripts and only the selected service's login;
  production beans, HTTP authorisation and domain schemas are unchanged.
- Added safety/tooling regressions and included them in the root tooling test
  command. All 34 tests pass: the existing 16 and 18 new boundary/process/logging
  cases, including corrupt-manifest redaction and Windows slash normalization.
- Native gate `SAHHA_SYNTHETIC_DB_TEST=true node --test
  scripts/synthetic-db.integration.test.mjs` passes in 157 seconds. Its 45
  lifecycle assertions cover real migrations for all nine services, repeat
  validation, wrong reset confirmation, occupied-port refusal, running-reset
  refusal, fresh generation identity, old data preservation/recovery, clean new
  data, fresh migrations and shutdown. Each isolation pass performs 101 checks
  including all 72 ordered cross-database denials and nine denied marker writes.
  The same gate is skipped by default, never run as an implicit destructive test.
- Native verification exposed a Windows `pg_ctl` inherited-pipe hang. Control
  processes now use ignored stdio and bounded waits; a new regression covers
  this mode. The exact partial synthetic instance was stopped using its verified
  PID/PGDATA; the partial directory was retained. Shared PostgreSQL was untouched.
- Added `docs/SYNTHETIC_BOOTSTRAP.md` and README/native-guide links with commands,
  private-credential handling, recoverable reset and the unfinished seed boundary.
- Three generated directories remain (active, previous and initial partial),
  approximately 705 MiB including extracted pinned migration libraries/cache. All data
  is retained; no purge is provided. All postmaster PID files/listeners are gone.
- Found the known Memurai service auto-started after the prior session; verified
  its exact loopback listener and absence of clients. Windows denied service
  manager access, so used its own graceful `SHUTDOWN SAVE`; port 6379 is released,
  the service is stopped, startup type unchanged and persisted cache data retained.
  Shared PostgreSQL 5432, unrelated processes and all development data remain.
- No application source, service schema, dependencies or frontend changed. Existing
  backend/frontend build evidence remains the 2026-09-14 result, not a new full
  application regression claim. The offline Java helper compiles/runs in the real
  migration gate. Root tooling tests and `git diff --check` pass.
- Follow-up hardening: cache the migration runtime by the packaged Auth JAR's
  SHA-256 instead of mixing extracted libraries after a dependency change; reuse
  this non-secret cache across generations. Its fingerprint/path regression and
  final native migration rerun pass: all 37 migrations across nine services
  validate with zero pending, after the 101-check isolation matrix. Final process
  inspection confirms no project listeners/processes, Redis stopped and shared
  PostgreSQL retained. Older generated library copies remain recoverable runtime
  state rather than being deleted during this task.
- Next task: deterministic synthetic identities and API-driven organisation/staff
  setup using an explicitly isolated application launcher. No full seed, phase or
  cloud completion claimed; Redis/Kafka/storage bootstrap remains additional work.

### 2026-09-14 - Selected referral previews verified

- Reused the approved referral drawer and protected Clinical/File APIs for exact
  recipient selections, including read-only finalised consultations/corrections
  and explicitly authorised file downloads. No schema, role expansion, shared
  treatment, message attachment or broader patient-record access was introduced.
- Added component-memory isolation, protected rechecks, expiry/denial cleanup,
  lifecycle-safe downloads and boundary validation. Expanded desktop/mobile
  browser contracts for accepted previews, download headers, denial/retry and
  completion. All 216 frontend tests/43 files, TypeScript/production build and
  32 desktop/mobile intercepted-Gateway browser scenarios pass. Browser scenarios
  are not live multi-service/Kafka acceptance. Backend evidence is the passing
  full regression below; no backend sharing policy changed in this UI slice.
- Reconciled project context, app review and native-operation docs with the
  verified API/health/UI work and remaining cloud-readiness gates. Temporary Vite,
  browser and Redis helpers are stopped; all twelve applications are down.
  Shared PostgreSQL and existing data are preserved. `git diff --check` passes.
- Next task: isolated synthetic bootstrap/reset; the live Phase 6 journey and
  remaining shared-treatment/attachment/notification work stay open.

### 2026-09-14 - Cross-service API convention repair verified

- Added framework-only error handlers to the eight implemented HTTP APIs so
  malformed input, missing parameters, unsupported formats/methods, oversized
  uploads and missing mappings retain appropriate HTTP status instead of falling
  into a domain 500 catch-all. Domain ownership and security policies unchanged.
- Added safe correlated edge errors for Gateway discovery/connection/timeouts;
  downstream responses are not rewritten. No exception/query/cookie/body echo.
- Added service-owned OpenAPI correlation/problem conventions, explicit recovery
  of method-level CSRF/file requirements and AND semantics for V1 credentials.
  Internal endpoints are omitted. Notification now has an OpenAPI enable switch.
- Added imported safe-error/logging defaults without exposing diagnostic endpoints.
  Phase 7 structured observability and complete sensitive-log acceptance remain open.
- All 177 new protocol/generated-contract/correlation/log-redaction/Gateway tests
  pass, including real generated OpenAPI and random-port Gateway HTTP checks.
  Auth also adds an isolated HTTP two-organisation Doctor/Receptionist context
  switch regression. Reconciled the older admin-only clinical denial checkbox
  against existing passing Clinical security tests, not role-name assumptions.
- Full native Maven `verify` succeeded across all 14 projects in 11m07s:
  168 suites, 889 tests discovered, 888 passed, no failures/errors, one existing
  opt-in SeaweedFS test skipped. All twelve executable applications packaged.
  Test JVM heap was capped at 512 MB, Maven at 256 MB. Evidence:
  `infrastructure/.state/health-policy-validation/api-conventions-verify.log`.
- Sixteen native/tooling tests pass, including policy/convention drift checks;
  `git diff --check` passes. No new dependency or shared domain library.
  The owned non-persistent Redis helper on 16379 was shut down in `finally`;
  shared PostgreSQL and all existing data were preserved. No full-stack restart.
- Next task: isolated synthetic bootstrap/reset, followed by the remaining
  Phase 6/7/8 pre-cloud gates. Cloud readiness is not claimed.

### 2026-09-14 - Pre-cloud completion request and final native health checks

- Reconciled the remaining V1 gates; Phase 6 is still active and cloud readiness
  is not claimed. Actual Azure provisioning remains a separate user decision.
- Under the renewed completion request, started only Discovery/Config and then
  Audit and Gateway individually using the existing packaged JARs. Ran
  `node scripts/health-smoke.mjs audit-service` and the Gateway equivalent:
  nine assertions each passed, bringing native evidence to 108 across all twelve.
- Both returned status-only UP readiness/liveness/aggregate, safe info access,
  closed component/private Actuator paths and denied mutations with no cookies.
  These are operational checks, not clinical/event end-to-end acceptance.
- A finally block stopped each application and both configuration helpers;
  `node scripts/sahha.mjs status all` confirmed all twelve DOWN/unmanaged.
  Redis, Kafka, storage and frontend were not started. Shared PostgreSQL retained.
- Next task: close the cross-service API convention gaps with focused regression
  tests, then resume bootstrap and the remaining Phase 6/7/8 pre-cloud gates.

### 2026-09-13 - Health/readiness implemented; final native gate deferred

- Every application now imports its own shipped `health-policy.properties` so
  standalone/local operation does not depend on Config for safe probe defaults.
  Liveness contains only application liveness. Readiness requires accepting
  traffic plus owned PostgreSQL for the nine stateful services, and Config's
  repository for Config Server. Required contributor membership is validated;
  DOWN/OUT_OF_SERVICE map to HTTP 503, with no public components/details.
- Documented deliberate partial-capacity decisions in `docs/HEALTH_READINESS.md`:
  remote Auth/resource authorities still fail closed per request, but do not
  create recursive health checks. Redis fallback, SMTP workflows, Kafka delivery
  freshness and S3 byte availability are separate from local serving capacity.
  This is not end-to-end readiness, complete dependency monitoring or production
  hardening. Hikari acquisition/validation are 3s/1s; total driver/network outage
  timing still needs deployment-specific validation.
- Added high-priority Actuator-only security chains for Gateway and the eight
  existing resource/Auth APIs; Audit retains its closed business policy.
  Discovery/Config use an Actuator-only access filter. Only exact operational
  GETs are public; component/other paths and mutations are denied. Operational
  requests ignore browser credentials and create no session, without weakening
  business permissions, CSRF, session authority or resource checks.
- Native runner now gates on liveness AND readiness instead of aggregate health.
  Added `scripts/health-smoke.mjs` for read-only deployed probe checks and safe
  status-only output. `node --test scripts/sahha.test.mjs`: 14 tests passed,
  including per-application policy/import drift and smoke-check failure cases.
- Targeted policy run: 50 passed across Discovery/Config/Gateway/Audit. Full
  `mvnw.cmd verify -Dsahha.test.redis.port=16379`, with
  `AUTH_TEST_REDIS_PORT=16379`: BUILD SUCCESS across all 14 reactor projects;
  711 tests discovered, 710 passed, zero failures/errors, one existing opt-in
  SeaweedFS live-storage test skipped (no storage code changed or storage helper
  started). All twelve executable JARs and the shared library packaged. Runtime:
  17m29s. Includes all 154 new policy integration cases across twelve applications,
  with simulated required/optional failures, recovery, 503 mapping, redaction,
  invalid-credential isolation and denied operational writes/paths. Existing
  session, clinical, sharing, file and real WebSocket regressions pass.
  Evidence: `infrastructure/.state/health-policy-validation/backend-verify.log`
  and each module's Surefire reports. No frontend code changed or suite rerun.
- Native JAR smoke checks passed 90 assertions across Discovery, Config, Auth,
  Organisation, Patient, Scheduling, Clinical, Communication, Notification and
  File, in small batches. Domain batches were stopped after checking. Cleanup,
  referral expiry, mail and event processing were disabled as applicable; no
  patient/business API calls were made. These checks do not prove event delivery
  or physical dependency black-hole recovery.
- The user requested immediate shutdown because of resource use. Did not start
  the final packaged Gateway/Audit smoke batch; those two rechecks remain open
  even though both automated policy suites and JAR builds passed. Do not claim
  the complete twelve-application native gate or Phase 1/6 completion.
- Stopped the exact launcher-owned Discovery/Config processes and owned,
  non-persistent Redis test helper (port 16379). Verified all twelve applications
  DOWN, no matching project JVM/Node/Redis/Kafka/SeaweedFS helpers and no expected
  project/frontend/infra listeners. Memurai Windows service is stopped. Shared
  PostgreSQL stays running for its other databases; development data and private
  logs are retained. No Docker/Azure resources provisioned.
- Updated README, native guide, context, review and tracker. `git diff --check`
  passes; unrelated worktree changes are preserved.
- Next task: perform only the remaining Gateway/Audit packaged health checks
  when a brief restart is agreed; keep all project services stopped meanwhile.

### 2026-09-13 - Audit owned persistence foundation completed

- Closed the remaining Phase 1 stateful-service persistence gap. Audit connects
  only through its own `AUDIT_DB_*` settings; `local` loads ignored native
  credentials, while non-local deployment requires external settings. Added
  JDBC/PostgreSQL/Flyway and V1 metadata-only `audit_event`, scoped attribution,
  source-event uniqueness, indexes and statement-level UPDATE/DELETE/TRUNCATE
  rejection. No cross-service database writes, raw payload storage or backfill.
- This is schema-only persistence: no entity/CRUD repository, Kafka ingestion,
  central query API, Gateway route or Audit permission assignment. Source trust,
  event adapters, conflicting replay handling, authorised queries and operational
  hardening remain Phase 7. Database-owner DDL can bypass triggers; do not claim
  administrator-proof immutability. See `docs/AUDIT_PERSISTENCE.md`.
- Added a deny-all business HTTP policy with only exact operational GETs public,
  redacted health and database-dependent readiness. No generated login or browser
  session. Native smoke caught default CSRF creating a session on rejected POST;
  disabled that session-producing mechanism only for this entirely closed API,
  with four real-HTTP write-method regressions. Authorised cookie APIs must add
  normal CSRF and session/resource checks before Phase 7 exposure.
- `mvnw.cmd -pl audit-service -am verify`: BUILD SUCCESS, 50 tests passed,
  zero failures/errors/skips, executable Audit JAR packaged (41s final run).
  Evidence: `infrastructure/.state/phase6d-validation/audit-foundation-verify.log`
  and Audit's Surefire reports. Includes 19 real PostgreSQL cases, eight guard
  cases, 22 HTTP/security/health cases and the application context. Synthetic
  inserts roll back; only `audit_test` is migrated and Flyway clean is disabled.
  Wrong database/login, extra/non-test schemas and clean-enabled targets fail
  before migration. Database-health failure is simulated through the health
  contributor; the shared PostgreSQL server was not stopped.
- `node --test scripts/sahha.test.mjs`: 12 passed. Audit now uses `local,platform`
  and participates in the native PostgreSQL preflight with all nine stateful
  services. README, native guide, project context and review reflect the boundary.
- Native smoke: Discovery/Config/Audit JARs started; owned application-schema V1
  migration and repeat validation passed. Audit shows Eureka UP and
  `config=native-v1`; all three health probes return redacted UP responses.
  GET/POST/PUT/PATCH/DELETE to the unfinished business API return 403 without
  cookies. No Redis, Kafka, storage, frontend, Auth or other domain helper needed.
- Cleanup verified: the exact managed Audit/Config/Discovery processes were
  stopped; all twelve project applications report DOWN and expected project/
  Redis/Kafka/storage/frontend ports are closed. No matching helper remains.
  Memurai stays stopped; shared PostgreSQL remains running for its other
  databases. No existing data was deleted, and native logs are retained.
- `git diff --check` passes; unrelated worktree changes are preserved.
- Relevant scope was tested; the full backend reactor/frontend suites were not
  rerun. Phase 1/2/6 still have their remaining gates; central Audit is not done.
- Next task: standardise health/readiness across all twelve applications, with
  dependency-failure tests and redacted public probes.

### 2026-09-12 - Independent backend permission catalogue completed

- Completed the Phase 2 carry-over: define service-owned, operation-oriented permission
  catalogues and enforce them at HTTP/WebSocket entry points. Existing roles map
  to fixed permission bundles; no custom-grant editor, new database or JWT
  permission claim is introduced.
- Keep global `roles` separate from `org_roles` with a valid active `org_id`.
  The shared technical library handles immutable claim conversion only; each
  service owns its permission names and mappings. No shared domain policy/data.
- Preserve authoritative session checks, live membership/resource decisions,
  patient-account links, author ownership, state machines, consent/grants,
  revocation/expiry, CSRF and append-only records. Administrative roles do not
  gain clinical permissions. Messaging is not record access.
- Implemented 47 operation authorities in nine service/edge catalogues plus
  generic immutable conversion. All targeted compilation and 90 permission/
  security primitive tests pass (86 new tests plus four retained regressions).
- Full native `mvnw.cmd verify -Dsahha.test.redis.port=16379` with
  `AUTH_TEST_REDIS_PORT=16379`: BUILD SUCCESS across all 14 reactor projects;
  508 tests discovered, 507 passed, zero failures/errors, one intentionally
  skipped opt-in live SeaweedFS storage round-trip (storage code unchanged;
  SeaweedFS was not started). All twelve executable applications and the shared
  library packaged successfully. Runtime: 9m09s. Local evidence:
  `infrastructure/.state/phase6d-validation/permission-catalogue-verify.log` and
  each module's Surefire reports.
- The passing suite includes three new production-filter HTTP regressions:
  admin+doctor own consultation creation, admin/wrong-scope/forged clinical
  permission denial before resource clients, and Gateway denial of an
  organisation-scoped platform role plus forged permission claims. Existing
  session invalidation, direct-service, CSRF, live membership, appointment state,
  clinical immutability, sharing/expiry/revocation, protected file and real
  WebSocket transport regressions pass. No frontend code changed or frontend
  suite rerun; full live Phase 6/Kafka acceptance remains separate.
- Added `docs/BACKEND_PERMISSIONS.md` and clarified the technical library boundary
  in the session-security guide and README. Updated the review and project context.
- Cleanup verified: the owned non-persistent Redis helper on port 16379 was
  stopped after tests; no project JVM/Node/storage/Redis/Kafka process or expected
  project listener remains. Memurai Windows service stays stopped. Shared
  PostgreSQL remains running for its other databases; no existing data was
  deleted. No Docker/Azure resources or development application servers started.
- `git diff --check` passes. Phase 1/2 and Phase 6 remain open for their remaining
  gates; this catalogue does not implement shared treatment or central Audit.
- Next task: complete Audit Service's owned PostgreSQL/Flyway foundation, with
  isolated schema tests; central Audit ingestion/query/authorisation stays Phase 7.

### 2026-09-12 - Explicit multi-role frontend access completed

- Completed the current Phase 2 carry-over: retain the default landing role but
  derive workspace access and UI permissions from all explicitly assigned roles
  in the server-selected organisation, plus global platform roles.
- Added a workspace navigation selector without changing backend authority or
  organisation context. Administrator-only membership remains non-clinical.
- Doctor overview, patient list, schedule and clinical queue select only the
  signed-in doctor's rows from administratively authorised organisation-wide
  responses; shared query caches retain the full response for administrative
  observers. Reception presentation follows its authorised route, not the default
  landing role. Existing single-role demo contracts remain compatible.
- Verified: 181 frontend tests in 41 files pass with `--maxWorkers=2`;
  TypeScript/production build and `git diff --check` pass. Tests exercise the real
  REST adapter/provider/route integration, permission unions and admin-only
  denials, login deep links, organisation changes, role removal on cross-tab
  restoration and scheduled renewal, clinical cache/draft disposal, and all four
  doctor appointment consumers without narrowing shared administrative caches.
- Final browser run: all 32 checks pass at 1440/375 widths, including the 28
  existing cases, two multi-role journeys and two administrator-only clinical
  denials. Verified navigation/reload across admin, doctor and reception, own-only
  doctor appointments, retained reception queue data, no authority mutations,
  no clinical calls from denied routes, selector visibility and no horizontal
  overflow. Screenshots/report are in `%TEMP%/sahha-frontend-repair-check`.
  These are synthetic intercepted Gateway contracts, not live backend/Kafka
  end-to-end acceptance; no backend code changed or backend suite was rerun.
- Corrected two new browser harness assumptions during verification:
  in-progress visits do not belong in a check-in queue, and development StrictMode
  may repeat session restoration. Denied routes must still make no clinical API
  call. No application policy was relaxed to make these assertions pass.
- Cleanup verified: the temporary loopback Vite server and browser/test helpers
  are stopped; no Sahha backend, frontend, Kafka, Memurai or SeaweedFS process or
  expected listener remains. Memurai Windows service is stopped. Shared
  PostgreSQL remains running (also hosts `userdb`/`mydb`); no existing data was
  removed. No Docker or Azure resources were started.
- Updated the review and project context. Phase 1/2 carry-overs and Phase 6 remain
  open; completing this frontend slice does not complete those phases.
- Next task: implement the independent backend permission catalogue while
  preserving explicit roles, organisation boundaries and resource-level checks.

### 2026-09-11 - Authoritative session invalidation and requested shutdown

- Continuing the older-phase security backlog before shared-care expansion.
- Source review confirmed that domain JWT checks did not consult current Auth
  session/account state, and Auth's cache-first decision could be stale.
- Implemented and verified an Auth-owned, uncached session check after local JWT
  validation at Gateway and each implemented resource service, including
  WebSocket frames. No domain database ownership or clinical access was broadened.
- Auth's 130-test suite now passes, including captured-token revocation, stale
  positive Redis projections, password reset, context changes and removed
  platform authority. The shared client's 22 protocol/transport tests pass.
  Subsequent full-reactor and frontend regression results are recorded below.
- Gateway signed-token tests and direct Organisation HTTP denial tests pass;
  issuer/role boundaries remain enforced. Frontend rerun with `--maxWorkers=2`
  passes all 146 tests after four failures in an unrestricted concurrent run;
  typecheck/production build and all 11 native-runner tests pass. No frontend
  source change was needed in this security slice.
- Added a final live STOMP regression: revoke the decoder decision after a real
  subscription is established, then prove a newly committed notification closes
  the socket without delivering its payload while retaining the durable inbox.
  All three live WebSocket tests pass. The full Notification rerun passed 39 tests
  and the shared library rerun passed 22, with executable packaging successful.
  Combined with the full reactor, 419 distinct current backend tests are verified,
  with zero failures/errors/skips. The decoder decision is mocked in the STOMP
  transport test; Auth's real persistence and the uncached HTTP client have their
  own integration tests. This is not a live two-doctor Kafka acceptance journey.
- Full native `mvn.cmd '-Dsahha.test.redis.port=16379' verify` with
  `AUTH_TEST_REDIS_PORT=16379` and `SEAWEEDFS_LIVE_TEST=true`: all 14 reactor
  projects succeeded, 418 tests passed with zero failures/errors/skips, and all
  twelve executable application JARs plus the technical library were packaged.
  The live storage test removed only its unique synthetic test object.
- Added `docs/SESSION_SECURITY.md` with trusted internal address configuration,
  fail-closed outage behavior, no-cache challenge protocol, WebSocket frame
  revalidation and the boundary for requests already authorized before revocation.
- User requested shutdown of all project applications and native infrastructure
  after verification. Preserve data and verify process ownership before stopping.
- Shutdown inspection found two Sahha Vite servers and the native SeaweedFS
  process. Prepared an ignored one-off ownership-checked shutdown helper for
  administrator-owned SeaweedFS/Kafka processes; it deletes no data and is not
  a general infrastructure management command. PostgreSQL also hosts `userdb`
  and `mydb`; leave the shared server running unless the user confirms otherwise.
- Requested shutdown verified: both Sahha Vite servers (5173/5174), temporary
  Memurai/Redis (16379) and administrator-owned SeaweedFS (8333/9333/18080/18888)
  stopped. Gateway, all backend services, Discovery, Config Server and Kafka
  are not running; their known ports have no listeners. The Memurai Windows
  service is also stopped. Two administrator-owned Java processes were verified
  as unrelated to Sahha/Kafka and left untouched. Shared PostgreSQL (5432) stays
  running because it hosts other databases and no broader shutdown was confirmed.
  No application files, database contents, Kafka state or stored medical files
  were deleted. The live storage test cleaned up only its own synthetic object.
- Next task: implement the explicitly assigned multi-role frontend mapping above.
  Phase 1/2 carry-overs and Phase 6 shared care remain in progress; no Docker or
  Azure resources were created.

### 2026-09-11 - Native verification and Clinical review fixes continued

- Published `docs/APP_REVIEW_2026-09-11.md`: verified repairs, real carry-overs,
  already-integrated screens, deliberate deferrals and remaining acceptance
  gates. Phase 1/2 remain in progress and Phase 6 is not declared complete.

- User asked to continue. Config Server contract tests and client-enabled
  Gateway/Auth/Organisation/Patient/Scheduling verification pass. Clinical's
  new membership-denial checks pass; three audit-count assertions needed to
  include the additional authorisation-decision events, without removing the
  original read audits. Updated those assertions; full rerun remains pending.
- Fixed a fresh-checkout frontend configuration gap: adapters defaulted to mocks
  and the unversioned API prefix, and the example still named Aegis. Defaults
  now use real adapters and `/api/v1`, the native Vite proxy forwards only that
  prefix to Gateway, and explicit mock flags remain available for development.
  Added regression tests; no frontend design was replaced.
- Added `docs/NATIVE_DEVELOPMENT.md` and refreshed root commands and the context's
  current snapshot. Documented native process ownership, explicit event flags,
  private configuration and remaining seed/reset/clean-machine work. No Docker
  or Azure resource was started or created.
- All six foundation applications now report aggregate/readiness UP; Eureka
  reports Config Server plus all four foundation clients, with `native-v1`
  configuration metadata. Live Vite-to-Gateway CSRF proxy contract returns 200.
- Native smoke inspection found Oracle's Windows Java PATH shim forks a child
  JVM. The runner now resolves Java 21's real executable and safely handles
  matching legacy shim children during shutdown, with ownership rechecks and
  port-release verification. Shutdown and corrected-runtime restart now pass:
  all six recorded PIDs own their service ports directly, report ready, and
  retain the expected Eureka configuration marker. A missing required Config
  Server correctly fails client startup.
- The shutdown smoke also identified Windows-created console-host children;
  only the exact system `conhost.exe` is left to Windows lifetime management.
  It is never targeted by PID. Unknown application children still fail closed.
- Latest component/service evidence: 374 backend tests pass across the split
  reactor verification, including the opt-in native SeaweedFS round trip;
  frontend 146 tests pass and its production build succeeds. All 28 synthetic
  desktop/mobile browser checks pass against the existing IPv6 localhost-bound
  frontend. Root native tooling has 11 passing tests; all 12 JAR packages pass
  through the new root build command. `git diff --check` passes.
- Review also confirms a multi-role frontend gap: an explicitly assigned
  admin+doctor membership currently maps to only the admin presentation role.
  Added this to Phase 2 without granting administrators implicit clinical access.
- Validation cleanup completed: both native start/stop cycles released ports
  8079, 8081, 8082, 8083, 8761 and 8888; the temporary Redis helper on 16379 was
  stopped without saving its disposable test cache. Existing frontend processes
  on 5173/5174, PostgreSQL on 5432 and SeaweedFS on 8333 were left running. No
  application database, existing object, broker data or unrelated file was deleted.
- Next task: verify and enforce domain-wide session/account invalidation, then
  complete remaining older-phase tasks before the Phase 6 shared-care extension.

### 2026-09-10 - Older-phase review and native foundation repair started

- Source review confirms current Sahha branding, deferred-route isolation,
  implemented-domain Gateway routing and domain JWT verification. Reconciled
  those stale unchecked items; resource authorisation remains separate from
  token validation and the permission-catalogue task is still open.
- Found Config Server's native repository empty and domain clients not consuming
  it. Added non-secret operational defaults and a server contract test; client
  wiring, native developer commands and live validation are in progress.
- Docker is excluded from the current workflow and test requirements. No cloud
  resources or cost-bearing services are being created.
- Validation baseline: frontend 144 tests pass; backend reactor succeeds with
  366 passed tests and one explicitly disabled opt-in SeaweedFS live test (367
  discovered). Native command unit checks pass. The new Config Server HTTP test
  exposed a missing test dependency, now corrected; changed-code reruns and
  live native-readiness verification are still pending.
- Next task: verify native developer commands and remote configuration consumption.

Review follow-up in the same task:

- Found an older Clinical author-route gap: historical authorship and JWT claims
  alone did not revalidate the author's live organisation membership. Added a
  resource-scoped live author gate to consultation reads, draft writes,
  finalisation, corrections and the File attachment-context endpoint; denial
  audit survives the rejected request. Original membership identity must match.
  Regression tests are being added; this is not yet marked verified.
- This gate does not claim platform-wide immediate session revocation. Audit the
  domain-wide session/logout/account-revocation contract separately before delivery.

### 2026-09-10 - App review started; Azure and shared-care decisions recorded

- User authorised a full app review, closure of older tasks, tracker correction
  and Phase 6 completion, then explicitly removed Docker from the workflow in
  favour of Azure deployment. Replaced Docker-specific requirements with native
  local reproducibility and Azure-ready deployment verification; no Azure
  resources, Dockerfiles or Compose configuration were created.
- Recorded the agreed same-organisation distinction: second opinion leaves
  Doctor A treating; a treatment referral means both doctors provide care.
  Broader recipient clinical access remains an unimplemented Phase 6 task.
- Reconciled Phase 1/2 headings with their existing in-progress dashboard and
  remaining tasks, and Phase 4's heading with its recorded 2026-08-24 acceptance.
  No unverified backlog checkbox was marked complete.
- Review baseline: all 144 frontend tests pass across 38 files. Backend-wide
  rerun, complete review findings and old-task implementation remain pending.
- Docker Desktop startup had been requested before the user's clarification;
  its graceful stop timed out on a build helper. The subsequent forced Desktop
  stop succeeded and the helper exited. No container, image or volume was deleted.
- Next task: finish the app-wide review and evidence-based older-phase backlog.

### 2026-09-10 - Referral creation verified; recipient previews are next

- Implemented the authorised Phase 6E sender slice: real owned-finalised source
  discovery, explicit clinical/clean-file selections, eligible colleague paging,
  React Hook Form/Zod consent/purpose/expiry validation, draft/send review and
  first-attempt authority/version revalidation. Preserved the approved design.
- Retained the same frozen creation body/UUID after uncertain POST results;
  clinical form data remains memory-only. Recorded retry/reload limitations above.
- Fixed recipient visibility of unsent drafts, including withdrawn drafts, and
  suppressed recipient events for unsent withdrawals. Source-list reads are
  audited and constrained to the original current doctor membership.
- Verified 144 frontend tests, 87 backend tests (Clinical 32, Communication 19,
  Gateway 36), production build, both service packages and 28 intercepted browser
  checks. Fixed a Playwright wrapping-select locator and gave an existing
  initial-load test a bounded 3-second deadline after a parallel-build timing
  failure; the complete reruns pass without removing assertions.
- Updated the frontend audit repair record and marked only sender creation
  complete. Browser checks are synthetic contract/layout checks, not live
  multi-service acceptance. Temporary Redis and Vite helpers stopped; neither
  port 16379 nor 5173 remains listening. Final `git diff --check` passes.
- Next task: recipient previews for exact selected Clinical resources and
  protected files, cleared on denial/revocation/expiry/context changes.

### 2026-09-10 - Referral creation implementation started

- User authorised the next task: sender creation from owned finalised resources.
- Added Clinical source-list metadata with live Organisation doctor verification,
  original-author membership binding, bounded pagination and per-result read audit.
  Existing owner-side exact-sharing enforcement is retained. No clinical contents
  or storage credentials enter the discovery DTO.
- Next: implement the selection/consent form, duplicate-safe create/retry, and
  validate the complete sender slice before marking it complete.

### 2026-09-10 - Referral inbox verification and drawer containment repair

- Continued the authorised frontend repairs and Phase 6E first slice. All 126
  frontend tests and 210 backend tests (Auth 119, Organisation 40, Gateway 35,
  Communication 16) passed; executable packages and frontend build passed.
- Twenty-four intercepted browser contract checks passed across twelve routes
  at desktop/phone widths, including referral acceptance and reload readback.
- Screenshot inspection found fixed drawers clipped by the retained page-entry
  transform. Disable that transform only while a workflow drawer is open; add
  browser assertions that profile/referral overlays cover the whole viewport
  and their content has no horizontal overflow. Full reverification passed:
  `npm.cmd test -- --maxWorkers=1` — 37 files, 126 tests; `npm.cmd run build`;
  `node scripts/frontend-repair-check.mjs` — 24 checks; `git diff --check`.
- Also corrected filtered directory empty states and blocked account lookups
  while a status mutation is pending. Referral command success cancels any
  older in-flight detail read before publishing its authoritative response.
- Temporary test Redis was shut down without persistence; its failed sandbox
  launch was also stopped. The validation Vite server was stopped after browser
  checks. The normal Windows service and unrelated processes were not changed.
- Next: implement referral creation from owned finalised Clinical/File
  selections with explicit purpose, consent evidence and expiry.

### 2026-09-09 - Frontend repair continuation and missing profile contracts

- Session/request isolation and real check-in queue regression tests passed
  (14 focused tests). Real dashboards, patient appointment-linked views,
  colleague/patient-safe doctor search, account lookup and device sessions are
  wired; deferred prototype routes no longer expose local-only operations.
- Added account-owned and active-organisation-admin profile update APIs to
  replace fake Save controls. They use explicit versions, validation and
  transactional audit/outbox records; no clinical data or permissions change.
- Frontend profile forms call those APIs. Auth (119), Organisation (40) and
  Gateway (35) suites pass; eight new component tests cover authoritative
  counts, persisted saves and errors. The repair gate passed all 114 frontend
  tests and twenty intercepted desktop/mobile browser checks before Phase 6E.
- Started Phase 6E's real participant inbox/detail and versioned lifecycle
  decisions. Subsequent suites expanded to 126 frontend and 210 backend tests.
- Next: sender creation from explicit owned finalised resource selections.

### 2026-09-08 - Frontend repair implementation started

- User authorised fixing the audited frontend issues and then starting the
  next milestone. Preserving the approved design and existing real API pages.
- Started isolated per-auth-context query clients, sensitive component-state
  remounting, request cancellation/generation checks, and stale auth-operation
  suppression. Login/logout now notify other tabs as organisation changes do.
- Verification pending; no new frontend completion claimed yet.
- Next: complete and verify frontend data repairs, then start Phase 6E.

### 2026-09-08 - Phase 6D owner enforcement verified and frontend audit delivered

- Added exact shared Clinical reads and shared private-file metadata/downloads
  with owner-database checks, actual sender binding, live grant validation,
  selected-only serialisation, and audit migrations Clinical V5 / File V3.
- Added Communication-owned five-second selection caching with after-commit
  eviction and authoritative PostgreSQL/live membership gates on every read;
  Redis is optional and cannot extend a revoked/expired grant.
- Verified the four affected backend suites: 106 tests passed, zero failures
  or errors, and one existing opt-in SeaweedFS live test skipped. Packaged all
  four executable artifacts. Used isolated PostgreSQL test databases and a
  temporary Memurai instance; no development services were restarted.
- Verified frontend production build and 98/98 tests using one worker; the
  concurrent default-worker run had four timing/loading failures documented
  in the Phase 6D evidence.
- Added `docs/FRONTEND_DATA_AUDIT.md`: root-cause analysis, active route
  inventory, already-integrated pages, prioritised repairs and deferred
  navigation. Preserved the approved frontend and unrelated Phase 6C/Gateway
  worktree changes.
- Next: fix the P0 frontend auth/query-cache boundary and its account/context
  switching regression tests before the Phase 6E referral workspace.

### 2026-09-07 - Phase 6D started and frontend data audit requested

- Confirmed the next milestone and inspected the existing referral, clinical,
  private-download, and frontend data boundaries.
- Preserved the existing uncommitted Phase 6C foundation.
- Identified original-resource-owner verification and download-time grant
  revalidation as necessary before exposing shared content.
- Next: complete and verify Phase 6D resource-owner enforcement and record the
  frontend integration audit.

### 2026-09-04 - Phase 6C referral and selected-sharing foundation implemented

- Added the Communication-owned referral, exact selected-item, and bounded
  sharing-grant schema with consent evidence, purpose, absolute expiry, and
  optimistic state transitions.
- Added doctor-only participant APIs for drafts, sending, acceptance,
  rejection, completion, revocation, and exact-resource access decisions,
  plus automatic expiry and append-only allowed/denied audit evidence.
- Extended the transactional outbox with per-event destinations and
  privacy-minimised referral lifecycle events on
  `sahha.communication.referrals.v1`; preserved configurable conversation
  topic routing.
- Routed referral and sharing requests through Gateway and verified 9/9
  Communication tests, 23/23 focused Gateway tests, and affected executable
  artifact builds.
- Deferred clinical/file reads, Redis decision caching, notification
  consumption, and React UI until the next vertical slice so Communication
  Service never becomes an owner of medical content.
- Next: enforce exact active grants in Clinical and File services, validate
  each selected resource's patient ownership, and add a short invalidated Redis
  decision cache before exposing shared data in the UI.

### 2026-09-04 - Phase 6B recoverable message notifications implemented

- Added Notification Service consumption of privacy-minimised
  `message.sent.v1` records, with schema validation, conversation-key
  validation, idempotent consumed positions, and fingerprint-only rejection
  records.
- Added Flyway V3 to generalise the existing inbox for constrained
  `MESSAGE_RECEIVED` conversation alerts while preserving all appointment
  notification shapes and behavior.
- Kept message bodies and patient identifiers out of Notification Service;
  persisted alerts contain only the recipient and conversation routing data.
- Reused the existing after-commit private Notification WebSocket and REST
  inbox recovery path. Extended the doctor UI with unread-count updates,
  message presentation, mark-read behavior, and `/doctor/messages` navigation.
- Enabled the consumer in the shared IntelliJ Notification Service local run
  configuration. Deliberately added no Redis cache to this infrequent durable
  inbox workflow.
- Excluded the local SeaweedFS S3 identity file from Git before the milestone
  push; local object-storage credentials remain workstation-only.
- Verified Notification Service 37/37 tests and package build, frontend 98/98
  tests, TypeScript typecheck, production build, and whitespace checks.
- Next: restart Communication and Notification services and run the live
  two-doctor Phase 6B acceptance path with Kafka, PostgreSQL, WebSocket, and
  recipient-isolation evidence.

### 2026-09-02 - Phase 6A secure doctor conversations implemented

- Started Phase 6 with a complete direct doctor-conversation vertical slice in
  Communication Service, including its owned schema, API, security, audit, and
  transactional outbox boundaries.
- Added a minimal doctor-only Organisation collaboration directory without
  weakening the stricter scheduling directory, and enforced equality with the
  JWT active organisation.
- Made patient context consent-safe by validating the sender's existing care
  relationship while explicitly creating no recipient clinical access. Message
  bodies and patient identifiers are excluded from Kafka metadata.
- Routed conversations through Gateway and replaced the doctor mock messenger
  with the real API workflow. Split the page into an 8.22 kB lazy chunk and kept
  the main bundle at 497.24 kB.
- Verified Communication 5/5, the focused Organisation collaboration suite
  1/1 after the complete 38/38 regression run, Gateway 22/22, frontend 97/97,
  TypeScript/Vite build, and changed-module packaging without interrupting the
  user's running services.
- Next: implement Phase 6B recipient notifications from Communication Kafka
  events through the recoverable Notification/WebSocket workflow.

### 2026-09-01 — Phase 5 accepted and closed

- Completed the live receptionist-to-doctor journey through booking,
  confirmation, check-in, retry-safe consultation creation, structured clinical
  entry, medication, finalisation, Kafka-driven appointment completion,
  append-only correction, private upload, local clean decision, one-time
  download, and receptionist Clinical/File denial.
- Correlated the browser results with service-owned PostgreSQL state, audit and
  outbox rows, Kafka partitions/offsets, Notification consumption, and the
  private SeaweedFS object without recording tokens, credentials, storage keys,
  or clinical payloads in the plan.
- The user accepted the Phase 5 manual journey and explicitly deferred creating
  a second live doctor account. Unrelated-doctor, cross-organisation, immutable
  record, stale-version, invalid-grant, and replay denials remain supported by
  the passing automated security/integration suites; the deferred browser check
  is not represented as live evidence.
- Retained autosave write-count tuning as measured optimisation debt rather than
  weakening optimistic versions or append-only audit. Phase 5 and Phase 5E are
  now complete.
- Next: define Phase 6A's conversation/participant ownership, patient mention
  boundary, APIs, events, permission matrix, migrations, and acceptance tests.

### 2026-09-01 — Phase 5E live environment made ready

- Corrected the missing MockMvc `header` matcher import that prevented Auth test
  sources from compiling. `BrowserSessionHttpIntegrationTests` now passes
  11/11, and all ten services required by the Phase 5 path package successfully.
- Moved the local SeaweedFS filer endpoint from its conflicting default `8888`
  to `18888`, retained the private S3 adapter on `8333`, updated the local guide,
  and passed the explicit live object-storage adapter round trip 1/1.
- Recovered native Kafka from Windows retention-file locking without deleting or
  reformatting its data. For this acceptance run only, compaction is disabled,
  retention deletion is disabled, and the retention scan interval is extended;
  both Clinical and Scheduling topics and their two expected consumer groups are
  visible.
- Started Discovery, Config, Auth, Organisation, Patient, Scheduling, Clinical,
  Notification, File, and Gateway from the current packaged sources. All report
  `UP`, and Eureka contains the nine expected registered applications in addition
  to the registry itself.
- Preserved the existing mock-enabled frontend on `5173` and started a separate
  live frontend on `5174`; its served environment proves both application and
  authentication mocks are disabled. The pre-journey databases contain no
  consultation or medical-file rows, providing a clean evidence baseline.
- The headless live-auth smoke passed against `5174`/Gateway at a 375 px
  viewport: real Auth mode was active, an unknown account returned safe `401`,
  CSRF and request-ID contracts held, no access cookie was issued, registration
  fields were present, and neither the document nor body overflowed.
- Live doctor and receptionist sessions restored the same active organisation.
  Reception booked a published slot for an existing active patient: PostgreSQL
  holds the new appointment as `REQUESTED` version 0, its outbox row published
  once, Kafka partition 0 offset 10 was consumed as `NOTIFICATION_CREATED`, and
  the doctor received and read the corresponding in-app notification.
- The doctor confirmed the same request through the live UI. Scheduling records
  `REQUESTED` to `CONFIRMED` at version 1 with append-only audit evidence; the
  confirmation outbox published once and Kafka partition 0 offset 11 was handled
  as `NO_ELIGIBLE_RECIPIENT`, which is expected because this synthetic patient
  has no portal account. No service logged a runtime error.
- Reception checked in the confirmed patient and the waiting list reflected the
  change. Scheduling records `CONFIRMED` to `CHECKED_IN` at version 2; its outbox
  published once, Kafka partition 0 offset 12 produced `NOTIFICATION_CREATED`,
  and the doctor's `PATIENT_CHECKED_IN` notification is present and unread.
- The doctor marked the visit started and the UI navigated through the retry-safe
  Clinical creation call. Scheduling is `IN_PROGRESS` version 3 with a
  `CHECKED_IN` to `IN_PROGRESS` audit transition; Clinical contains exactly one
  matching `DRAFT` version 0 and one successful creation audit row. No Gateway,
  Scheduling, or Clinical runtime error was logged.
- Structured synthetic clinical entry produced 18 attributable full-draft
  updates before finalisation, exposing version 19 after the finalisation write.
  All 20 Clinical outbox rows published once. Scheduling consumed the
  `consultation.finalised.v1` event from partition 0 offset 19 as `APPLIED`, moved
  the appointment from `IN_PROGRESS` to `COMPLETED` at version 4, and retained
  its completion audit. The observed autosave write count is a post-gate tuning
  candidate; optimistic versioning and audit history remain required.
- The doctor attached a 1,749,783-byte synthetic PNG to the finalised record
  through Gateway. File metadata is `STORED/PENDING`, declared and streamed byte
  counts match, the computed checksum matches, and append-only negotiation and
  storage audits succeeded. SeaweedFS returns the same object length from its
  private filer while File has correctly emitted no availability outbox event
  before a clean scan decision.
- The explicit local scan hook moved the file to `STORED/CLEAN` version 3 and
  retained its availability timestamp and clean-scan audit. The
  `medical-file.available.v1` outbox row published once to the one-partition
  `sahha.file.medical-files.v1` topic; its sole replica is in sync and the local
  acceptance broker retains the topic without time-based deletion.
- The doctor downloaded the clean object through Gateway. File Service issued
  one bounded grant, its expiry is after issuance, and that one grant is marked
  consumed. `DOWNLOAD_GRANT_ISSUED` and `DOWNLOADED` audits each occur once, and
  Gateway, Clinical, and File logs contain no runtime errors. Neither the token
  nor private object key was inspected or recorded as acceptance evidence.
- The doctor appended a consultation-level clinical-assessment correction. The
  record remains `FINALIZED`, advances to version 20, and the root assessment
  still equals the correction's old value rather than its new value. The
  separate row retains both values, the actor, reason, time, and version; its
  successful audit and `consultation.corrected.v1` outbox event each exist and
  the event published once.
- A live receptionist session requested the exact final clinical-record resource
  through Gateway and received `403 Forbidden` without clinical content.
  Gateway and Clinical recorded no runtime error, proving this was an enforced
  role denial rather than a service failure.
- The same live receptionist session requested File Service's exact
  consultation listing through Gateway and received `403 Forbidden` without a
  filename, checksum, grant, object key, or storage endpoint.
- Next: complete the checked-in appointment through finalisation and correction
  in the live browser, then record persistence, object, event, audit, denial, and
  latency evidence before closing Phase 5.

### 2026-08-30 — Phase 5E clinical frontend integration implemented

- Replaced the doctor clinical mock route with a lazy-loaded, responsive,
  Gateway-backed clinical queue and consultation workspace while preserving the
  approved Sahha visual system.
- Connected checked-in appointment start to retry-safe consultation creation,
  removed direct in-progress appointment completion from the scheduling UI,
  and added safe re-entry for existing in-progress consultations.
- Added React Hook Form/Zod structured clinical drafting, bounded autosave,
  explicit optimistic versions, completeness-checked finalisation, immutable
  final rendering, and append-only correction UI.
- Integrated the minimum-necessary patient summary and private file listing,
  upload, development-only synthetic clean decision, one-time-grant download,
  and lifecycle feedback without exposing object-storage infrastructure.
- Added form-contract, workspace, scheduling-transition, and File REST coverage.
  Focused tests passed 17/17; the complete frontend suite passed 95/95;
  TypeScript and the Vite production build passed. Lazy loading reduced the
  main minified chunk to 496.09 kB and produced a separate 39.03 kB clinical
  chunk with no chunk-size warning.
- Kept Phase 5E in progress because no local service, PostgreSQL, Memurai,
  SeaweedFS, or Kafka listener was running for the live acceptance gate.
- Next: start the local stack and run the complete Phase 5 browser, persistence,
  object-storage, Kafka/outbox, audit, denial, and response-time acceptance
  path before Phase 6.

### 2026-08-30 — Phase 5D protected-file milestone completed

- Added live Clinical-revalidated file discovery and two-minute, 256-bit,
  digest-only download grants bound to one doctor, organisation, and file.
- Added one-time clean-file streaming through Gateway with the bearer grant in
  `X-Download-Token`, safe response metadata, `no-store`, resource hiding, and
  no direct SeaweedFS URL or storage identifier.
- Added append-only evidence for grant issuance, authorization, replay, invalid
  grants, expiry, revoked clinical access, unavailable state, and private-object
  failure. Missing storage fails closed and leaves the grant consumed.
- Completed the File transactional-outbox publisher for minimal availability
  and rejection events on `sahha.file.medical-files.v1`, including short claim
  transactions, acknowledgement-aware completion, lease recovery, and bounded
  retry backoff. File Service's IntelliJ local configuration enables it against
  native Kafka while automated tests keep external publication disabled.
- Added Gateway forwarding/CORS coverage and typed frontend metadata, upload,
  grant, and Blob-download contracts. The shared HTTP client now supports raw
  bodies and versioned returned Gateway paths without bypassing the Gateway.
- Verified the combined Gateway/File reactor with 33 and 25 tests respectively
  (the File count includes one intentionally skipped opt-in live test), both
  packaged successfully. The separately enabled SeaweedFS test passed 1/1.
  Frontend medical-file/HTTP tests passed 6/6, the bounded-worker complete suite
  passed 87/87, and the production build succeeded. The first unconstrained
  frontend run had two unrelated loading-state timeouts; both passed 9/9 in
  isolation before the complete bounded-worker rerun passed.
- Next: implement Phase 5E's backend-integrated doctor consultation,
  patient-summary, and protected-file workspace and run the complete Phase 5
  browser/database/SeaweedFS/Kafka/audit/security/performance acceptance path.

### 2026-08-29 — Phase 5D pending-scan slice completed

- Added an explicit local-only synthetic `CLEAN`/`REJECTED` endpoint for the
  owning doctor, protected by the existing cookie JWT, active organisation,
  doctor role, resource scope, and double-submit CSRF boundaries.
- Kept object-store existence checks and rejected-byte removal outside database
  transactions. Each state decision, audit event, and minimal availability or
  rejection outbox row commits atomically under a scoped pessimistic lock.
- Made same-decision retries idempotent without duplicate audit/outbox rows;
  opposite or pre-storage decisions return a safe conflict. A rejected retry
  can repeat physical cleanup if the first object-store removal failed.
- Preserved pending/rejected unavailability, retained clean bytes, removed
  rejected bytes, and excluded filename, checksum, storage key, and clinical
  content from file events.
- Added a production-default-disabled context test plus HTTP integration tests
  for clean, rejection, idempotency, conflict, role denial, audit/outbox, and
  storage effects. The complete File Service suite passed 15 ordinary tests
  with zero failures/errors; the live SeaweedFS adapter remains a separate
  opt-in test already verified 1/1 in this milestone.
- Next: implement short-lived authorised download grants and one-time download
  streaming through Gateway, with clean-state enforcement, expiry, resource
  hiding, and audit evidence.

### 2026-08-29 — Phase 5D authorised upload slice completed with SeaweedFS

- Replaced the unverified local MinIO adapter with the provider-neutral
  SeaweedFS S3 adapter, AWS SDK client configuration, synthetic loopback-only
  credentials, and a native Windows setup guide.
- Downloaded and MD5-verified SeaweedFS `4.41`, started its loopback master,
  filer, S3 gateway, and volume server, and passed a real private bucket
  create/put/get/existence/delete integration test.
- Added Clinical's minimum doctor-owned consultation attachment decision and
  File Service's JWT/role/active-organisation, double-submit CSRF, request ID,
  Problem Details, OpenAPI, and Eureka-aware Clinical client boundaries.
- Added one-time digest-only upload tickets, exact scoped pessimistic claims,
  bounded streaming through File Service, type/size/checksum checks, random
  storage keys, failure cleanup, append-only upload audit, and pending scan
  state. No storage endpoint, credential, bucket, key, or permanent URL is
  returned to the browser.
- Routed the API through Gateway and enabled only the required upload-ticket
  CORS header. Added negative tests for receptionist, missing CSRF, unrelated
  consultation, downstream identity mismatch, unsafe type, ticket replay, and
  checksum mismatch.
- Verified 11 ordinary File Service tests plus 1/1 explicit live SeaweedFS
  test, 19/19 targeted Gateway routing/security tests, 4/4 targeted Clinical
  tests, and compilation of the affected four-project reactor.
- Marked only the Clinical decision/security/upload slice complete. Scan,
  rejection, download grants/streaming, frontend integration, and live browser
  acceptance remain open.
- Next: implement the pending-scan workflow, explicit synthetic local clean
  hook, and rejection path without claiming production malware scanning.

### 2026-08-24 — Phase 5D private file foundation started

- Upgraded the empty File Service scaffold with JPA, Flyway, PostgreSQL,
  security/resource-server, Kafka, OpenAPI, Lombok, and the official MinIO Java
  SDK 9.0.1 dependency.
- Added service-owned medical-file, one-time download-grant, append-only audit,
  and minimal outbox tables with immutable ownership, bounded states, digest,
  size, scan, expiry, claim, and payload constraints.
- Added the typed metadata lifecycle plus private object-storage port and
  conditional MinIO/in-memory adapters. MinIO bucket access remains lazy and no
  object URL is exposed to the browser.
- The first validation correctly found PostgreSQL `char(64)`/Hibernate
  `varchar(64)` drift. Preserved applied migration history and normalized all
  digest columns through forward-only Flyway V2.
- File Service passed all 4 tests against `sahha_file.file_test`, covering both
  migrations, Hibernate validation, append-only audit, immutable ownership,
  private storage round-trip, one-time grants, unsafe names, and integrity
  mismatches. Live MinIO is not yet running and is not claimed verified.
- Next: add Clinical's attachment decision and the authenticated, bounded upload
  negotiation/streaming path through Gateway.

### 2026-08-24 — Phase 5C clinical summary and completion completed

- Added Scheduling's live minimum-necessary patient-care decision and
  Clinical's bounded finalised patient-summary projection with explicit
  organisation, actor, registration, and patient matching.
- Added append-only clinical read auditing and verified granted and denied
  access evidence without storing clinical values.
- Added bounded Clinical finalisation event decoding, Scheduling's idempotent
  consumed-event ledger, appointment completion, durable conflict evidence, and
  the version-checked REST recovery path.
- Preserved the existing payload-free appointment notification projection and
  enabled the Clinical publisher/Scheduling consumer in local IntelliJ profiles.
- Added typed frontend summary/recovery contracts. Verified Gateway 29/29,
  Scheduling 36/36, Clinical 14/14, frontend 84/84, the production build, and
  clean diff checks; live native-Kafka delivery remains part of the Phase 5
  end-to-end acceptance gate.
- Marked Phase 5C complete and Phase 5D in progress.
- Next: build File Service's independently owned metadata/audit persistence and
  private object-storage foundation before exposing upload negotiation.

### 2026-08-24 — Phase 5B structured record integrity completed

- Added the relational structured consultation aggregate, typed whole-draft
  replacement, completeness validation, finalisation, and effective record API.
- Enforced finalised-source immutability and append-only attributable
  corrections in both the service model and PostgreSQL triggers.
- Added minimal schema-versioned Clinical events and a leased transactional
  outbox publisher that does not hold database transactions open while waiting
  for Kafka.
- Extended the frontend model and Gateway REST adapter for record read, draft
  replacement, finalisation, and correction without claiming the Phase 5 UI
  complete.
- Verified all 11 Clinical tests, all 83 frontend tests, the frontend production
  build, and clean targeted diff checks.
- Marked Phase 5B complete and Phase 5C in progress.
- Next: implement the live minimum-necessary clinical-summary access decision,
  then idempotent Scheduling completion from the finalisation event with REST
  recovery.

### 2026-08-24 — Phase 5A authorised consultation foundation completed

- Connected Clinical Service to its independently credentialed PostgreSQL
  database and isolated test schema with Flyway and Hibernate validation.
- Added the consultation draft root, append-only Clinical audit, transactional
  outbox, retry-safe appointment uniqueness, version-protected draft commands,
  cookie JWT/CSRF security, request IDs, Problem Details, OpenAPI, and discovery.
- Added Scheduling's minimum-necessary treating-doctor appointment decision;
  Clinical accepts only an appointment ID and derives every ownership field
  server-side from the signed caller context.
- Routed only the public consultation API through Gateway and added a typed
  frontend consultation REST adapter without claiming the clinical UI complete.
- Verified 31 Scheduling tests, 6 Clinical tests, 28 Gateway tests, all 82
  frontend tests, and the frontend production build. The first Clinical client
  test run exposed only mock-expectation ordering; registering both expected
  requests before execution fixed it and the rerun passed.
- Marked Phase 5A complete and Phase 5B in progress.
- Next: implement the Phase 5B relational content model and whole-draft
  replacement command before finalisation and append-only corrections.

### 2026-08-24 — Phase 5 implementation boundary designed

- Inspected the empty Clinical/File executable scaffolds and the completed
  Scheduling appointment controller, response, status, security, and event
  contracts before defining the next slice.
- Split Phase 5 into five bounded milestones: authorised draft foundation,
  structured immutable clinical records, summary/appointment completion,
  protected file storage, and React/end-to-end acceptance.
- Selected Scheduling's live appointment decision as the initial care-
  relationship authority; Clinical will derive ownership server-side and will
  not trust browser-supplied patient, doctor, or organisation identifiers.
- Kept file bytes out of Kafka and direct browser-to-MinIO access out of V1;
  File Service will stream through Gateway and use short-lived opaque download
  grants after Clinical authorization.
- No schema, API, configuration, service code, or Phase 5 status changed during
  this design task.
- Next: review and confirm Phase 5A, then implement only its Clinical Service
  foundation and test gates.

### 2026-08-24 — Phase 4 acceptance gate closed

- Recorded the developer-run credentialed browser gate after both passwords
  were entered only through masked prompts.
- Verified six real doctor/receptionist routes through Gateway across 1440,
  1024, and 375 px viewports. All widths matched, Sahha branding and titles were
  correct, the doctor notification panel passed, and no API error was observed.
- Marked the combined UI consistency and pre-Phase-5 acceptance checks complete.
- Marked Phase 4 complete; no Phase 5 implementation was started by this
  documentation update.
- Next: define and review the bounded Phase 5A care-relationship, consultation,
  immutability/correction, authorisation, persistence/API/event, and test design
  before changing Clinical Service code.

### 2026-08-24 — Sahha frontend identity and live-role gate prepared

- Completed the focused product-identity pass without replacing the approved
  frontend design or renaming compatibility-sensitive CSS/storage identifiers.
- Normalised the live platform organisation workflow and its accessible form
  terminology, then updated affected tests.
- Added repeatable Sahha identity checks to the 11 prepared browser scenarios
  and added a credential-safe six-scenario doctor/receptionist live browser
  harness with automatic logout.
- Verified TypeScript, 9 focused tests, all 81 frontend tests, the production
  build, and all 11 prepared responsive browser scenarios.
- Subsequently verified the real non-mutating Auth browser smoke through
  Gateway after starting Vite on port 5173. The safe unknown-login and mobile
  registration checks passed without issuing an access cookie.
- Did not mark the combined Phase 4 UI gate complete because the credentialed
  doctor/receptionist browser scenarios still require the developer's two
  masked password entries.
- Next: start Gateway and the real-auth frontend, run
  `scripts/performance/Test-SahhaFrontendRoles.ps1`, record the sanitized
  results, and close Phase 4 only if all six live scenarios pass.

### 2026-08-24 — Instrumented Gateway and PostgreSQL baseline verified

- Verified the complete implemented backend stack, both native dependencies,
  all direct health endpoints, and seven Eureka application registrations.
- Captured a five-database statement call-count baseline, then compared it with
  30 warm samples for every receptionist and doctor scenario. All 300 measured
  requests passed with zero errors and warm p95 values below 68 ms.
- Classified 48 changed statements into endpoint reads, expected Auth
  login/logout writes, audit writes, transaction control, and the Scheduling
  outbox poll. No endpoint read averaged more than 0.057 ms and no statement
  used temporary blocks.
- Captured non-mutating actual plans for one representative read in each active
  database plus the outbox poll. The plans used the expected lookup indexes and
  executed in at most 0.206 ms except for one 1.594 ms Auth cold-page plan.
- Applied no migration, index, cache, or query change because the evidence does
  not identify a database bottleneck.
- Reverified all service health, Memurai `PONG`, the one-partition appointment
  topic, leader/ISR, and Notification consumer offset 10/10 with lag zero.
- Next: finish the remaining Phase 4 frontend terminology and live browser
  coverage consistency gate, then reassess Phase 4 closure.

### 2026-08-24 — Native Windows Kafka recovery verified

- Diagnosed and removed an embedded newline from the current PowerShell
  `KAFKA_LOG4J_OPTS`, allowing the Kafka launcher to reach Java and KRaft.
- Confirmed no competing listener on ports 9092 or 9093, identified read-only
  attributes on 158 stale tombstones and 51 KRaft checkpoints, and cleared the
  attributes without deleting or reformatting Kafka data.
- Diagnosed the later broker shutdown as the Windows log cleaner failing to
  move an in-use `__consumer_offsets` time index, rather than a topic, network,
  or application error.
- Verified the local-only `--override log.cleaner.enable=false` recovery with
  Kafka listening on port 9092. This workaround must not be copied to Azure or
  another production broker.
- The full readiness check still reports Memurai stopped and Auth plus
  Organisation unavailable; the other implemented services are healthy and
  registered in Eureka.
- Next: start Memurai, Auth, and Organisation, verify complete Eureka readiness,
  then run the controlled receptionist and doctor Gateway workload.

### 2026-08-24 — PostgreSQL statement observability activated

- Verified the Administrator restart loaded the statement extension, explicit
  query IDs, and query I/O timing with no pending restart.
- Retained PostgreSQL's conservative local defaults: 5,000 statements,
  top-level tracking, persistence and utility tracking enabled, and planning
  tracking disabled.
- Installed and queried `pg_stat_statements` 1.12 only in Auth, Organisation,
  Patient, Scheduling, and Notification; no future-service/test database or
  service-account grants were changed.
- Recorded the collector reset timestamp and confirmed no application database
  connections were active during verification, preventing setup SQL from being
  mistaken for workload evidence.
- Next: start the backend stack, run controlled receptionist and doctor reads
  through Gateway, and capture top statements plus selected execution plans.

### 2026-08-22 — PostgreSQL observability settings staged

- Used PostgreSQL `ALTER SYSTEM` to stage `pg_stat_statements` preload and enable
  explicit query IDs plus query I/O timing without editing protected files.
- Reloaded and verified query IDs and I/O timing are active; validated the
  preload entry is syntactically valid and waiting for its required restart.
- Attempted the planned service restart, but Windows Service Control rejected
  it because the tool process was not elevated. PostgreSQL stayed running on
  port 5432 and no extension was installed.
- Next: run `Restart-Service postgresql-x64-18` once from an Administrator
  PowerShell, then verify preload and create the extension in the five active
  service databases.

### 2026-08-21 — PostgreSQL observability preflight recorded

- Verified PostgreSQL 18.1 service/port health and queried active configuration
  safely through `pg_settings` without reading protected configuration files.
- Confirmed `pg_stat_statements` 1.12 is available but not installed in any
  Sahha database; preload libraries are empty, query IDs are automatic, and I/O
  timing is disabled.
- Recorded database sizes, connections, transactions, buffer-cache ratios,
  temporary-file/deadlock counters, and aggregate table statistics for the five
  implemented service databases.
- Confirmed no temporary files or deadlocks and at least 99.92% cumulative
  buffer hits on active service databases, while keeping I/O timing explicitly
  unknown until tracking is enabled.
- Made no PostgreSQL configuration, extension, statistics, schema, or service
  change in this preflight.
- Next: enable query IDs, I/O timing, and the statement preload through one
  planned restart, then install the extension in the five implemented databases.

### 2026-08-21 — Memurai performance and health baseline recorded

- Verified Memurai 4.2.3/Redis protocol 7.4.9 health, configuration, cumulative
  statistics, memory, keyspace, safe TTL metadata, slow log, and latency state.
- Recorded a native 322-sample latency check and 500 persistent PING round trips;
  p95 was 0.1133 ms against the 5 ms target with a 0.2496 ms maximum.
- Confirmed 1.41 MB of 256 MB used, fragmentation 1.00, zero evictions/rejected
  connections/blocked clients, and an empty slow log.
- Recorded a 67.92% cumulative hit ratio and 19 expiring session tombstone
  candidates using 10,296 bytes without reading or publishing their values.
- Marked the Memurai inspection gate complete. No Redis optimisation is
  justified by this local synthetic-data snapshot.
- Next: run the read-only PostgreSQL observability preflight before deciding
  whether `pg_stat_statements` requires a planned configuration restart.

### 2026-08-19 — Doctor cold-stack first pass recorded

- Restarted the relevant application services and recorded the explicit doctor
  first-request pass separately from 30 following warm samples per scenario.
- Verified all five first observations returned `200`; Scheduling availability
  and Notification inbox exposed expected first-use costs of 793.09 and 842.09
  ms while Auth, membership, and later appointment reads remained below 100 ms.
- Verified the following 150 warm requests completed without errors and every
  p95 remained within target, with the highest at 103.49 ms.
- Documented the authentication and sequential-scenario limitations so the
  first observations are not mislabeled as pure JVM or production startup SLAs.
- Next: collect safe Memurai latency, cache-efficiency, memory, keyspace, and
  slow-log evidence without reading or publishing cached session values.

### 2026-08-19 — Doctor Gateway warm baseline recorded

- Ran the authenticated doctor sampler through Gateway with 30 warm samples
  each for session, memberships, availability, appointment history, and the
  notification inbox.
- Recorded five successful first observations, 150 successful measured
  requests, and zero HTTP or transport errors.
- Verified every warm p95 passes its local target; doctor availability was the
  highest at 89.87 ms and the notification inbox was 79.06 ms against its
  stricter 250 ms target.
- Kept cold evidence open because the services were not restarted before this
  run and retained the results as a sequential synthetic-data baseline only.
- Next: restart the local stack once and run the doctor sampler with the explicit
  cold-first label before investigating any endpoint.

### 2026-08-19 — Receptionist Gateway warm baseline recorded

- Ran the authenticated receptionist sampler through Gateway with 30 warm
  samples each for session, memberships, patient directory, available doctors,
  and appointment history.
- Recorded p50/p95/p99/maximum values with five successful first observations,
  150 successful measured requests, and zero HTTP or transport errors.
- Verified every p95 passes its local target; the highest was the cross-service
  Patient directory at 104.82 ms against the 500 ms target.
- Kept cold evidence open because the services were not restarted before this
  run and avoided speculative optimisation from a small synthetic dataset.
- Next: run and record the 30-sample doctor Gateway warm baseline.

### 2026-08-19 — Secure Gateway baseline sampler added

- Added a role-aware, sequential PowerShell 5.1 Gateway sampler for safe Phase
  4 reads with masked credentials and memory-only cookies.
- Added sanitized temporary JSON output, automatic temporary-session logout,
  first-request separation, one warm-up, nearest-rank percentiles, error counts,
  and explicit local p95 target evaluation.
- Corrected the observability guide's unsupported web-session constructor and
  documented the preferred command and cold-label rule.
- Verified the script with PowerShell AST parsing and a live 60.39 ms Gateway
  CSRF probe that did not authenticate or create a session.
- Next: run the sampler with the synthetic receptionist account and record its
  30-request p50/p95 results.

### 2026-08-19 — Live Phase 4 care lifecycle accepted

- Verified the History view exposes the preserved confirmed appointment and
  the receptionist can check it in through the real Gateway-backed UI.
- Verified realtime `PATIENT_CHECKED_IN` delivery, immediate bell-count
  decrement, and persisted notification `read_at` state.
- Verified the doctor started and completed the same appointment, producing
  versions 2 through 4 with attributable audit and single-attempt outbox rows.
- Correlated Kafka partition 0 offsets 7 through 9 with Notification outcomes;
  the consumer group is at 10 of 10 with zero lag and zero rejected events.
- Marked the live multi-role Phase 4 journey and remaining Phase 4 exit criteria
  complete. Phase 4 remains in progress only for its documentation,
  measurement, and targeted UI-consistency gate.
- Next: record the repeatable cold/warm Gateway response-time baseline with p50
  and p95 results before making any performance changes.

### 2026-08-19 — Appointment history, notification badge, and form consistency

- Replaced the implicit rolling appointment cutoff with explicit bounded
  Upcoming and History views.
- Made single-notification reads decrement the bell badge optimistically with
  safe cache rollback on failure.
- Consolidated active V1 creation/edit forms and existing management drawers
  on one accessible, responsive frame while retaining the approved design.
- Passed 25 focused tests, all 81 frontend tests in 27 files, TypeScript, the
  production build, whitespace validation, and 11 responsive browser checks
  without document overflow.
- Next: verify History, check-in notification delivery, and badge decrement in
  the live authenticated receptionist/doctor workflow.

### 2026-08-19 — Disposable appointment cancellation correlated

- Recorded manual confirmation that the preceding reschedule notification
  arrived in the doctor's open browser without a refresh.
- Verified the receptionist-authored `RESCHEDULED -> CANCELLED` transition,
  version 2, required reason, and append-only audit entry.
- Verified single-attempt outbox publication at Kafka partition 0 offset 6,
  exactly one persisted cancellation notification, no rejected events, and
  zero consumer lag at committed/log-end offset 7.
- Recorded manual confirmation that the cancellation notification arrived in
  the doctor's open browser without a refresh.
- Next: add explicit upcoming/history date-range controls so the preserved
  confirmed appointment can be checked in through the React workflow.

### 2026-08-19 — Third appointment reschedule correlated

- Verified the receptionist-authored transition from `REQUESTED` version 0 at
  2026-08-25 10:30 to `RESCHEDULED` version 1 at 2026-08-26 09:00, including
  the required reason and append-only old/new schedule audit.
- Verified single-attempt outbox publication, Notification consumption from
  Kafka partition 0 offset 5, exactly one persisted reschedule notification,
  and zero consumer lag at committed/log-end offset 6.
- Realtime browser delivery remains a manual observation and is not marked as
  verified from persistence alone.
- Next: confirm exactly one reschedule notification arrived in the open doctor
  browser without a page refresh.

### 2026-08-19 — Third appointment request and rolling-range finding

- Verified the receptionist created a third future appointment and the doctor
  received its request notification in realtime.
- Verified Scheduling state, single-attempt outbox publication, Notification
  consumption at partition 0 offset 4, and consumer-group lag returning to
  zero.
- Confirmed PostgreSQL retains all three appointments. The board shows two
  because its rolling query begins at the exact current time minus one day,
  excluding the older confirmed appointment; no record was deleted.
- Next: reschedule the third appointment to another published slot with a
  required reason and correlate the resulting event and notification.

### 2026-08-18 — Terminal appointment transition denied

- Verified the owning doctor receives `409` when attempting to start an
  appointment already in terminal `REJECTED` state.
- Verified the denied command is side-effect free: status, version, reason, and
  total audit/outbox counts are unchanged.
- Confirmed the remaining positive appointment begins at 09:30 Africa/Tunis;
  the local clock was 00:01, so check-in remains intentionally unavailable.
- Verified the owning doctor's pre-start no-show attempt returns `409
  Appointment has not started`; appointment status/version/timestamp and the
  total audit/outbox counts remain unchanged.
- Next: exercise receptionist reschedule and cancellation with reasons on a
  separate disposable appointment while retaining the confirmed appointment.

### 2026-08-17 — Patient-originated request and doctor rejection verified

- Verified a linked patient without an organisation membership booked a
  different published slot, while doctor realtime delivery and receptionist
  recovery both exposed the new request.
- Verified patient booking attribution has no fabricated staff membership and
  doctor rejection attribution uses the correct doctor membership. The required
  rejection reason is identical in appointment state and append-only audit.
- Correlated the request and rejection outbox IDs to Kafka partition 0 offsets
  2 and 3 and Notification's consumed-event rows. Both published once, consumer
  lag is zero, and no event was rejected or duplicated.
- Confirmed the request creates one doctor inbox notification; the doctor-authored
  rejection intentionally has no eligible in-app recipient, while the patient
  uses REST status recovery.
- Verified patient and receptionist REST recovery both show the rejected state
  and reason after refresh.
- Next: execute resource-hiding, role-denial, CSRF, and invalid-transition
  checks while retaining the confirmed appointment for time-gated check-in.

### 2026-08-17 — Patient resource-hiding denial verified

- From the authenticated patient session, queried the appointment projection
  with another existing but unlinked synthetic registration ID through Gateway.
- Verified the backend returned non-disclosing `404`, exposed no foreign
  patient fields or appointments, and the portal recovered only the correct
  linked patient's data after navigation.
- Next: distinguish CSRF rejection from backend role rejection by attempting a
  doctor-only confirmation command as the receptionist without and then with a
  valid CSRF token.

### 2026-08-17 — CSRF and receptionist role denials verified

- Verified the receptionist's confirmation request returns `403` without a
  CSRF header and still returns `403` with a valid CSRF token because only the
  owning doctor may confirm.
- Verified both denied commands are side-effect free: the first appointment is
  still `CONFIRMED` version 1, with no additional audit or outbox row.
- Next: attempt to start the terminal rejected appointment as the authorised
  doctor and require a side-effect-free `409` invalid-transition response.

### 2026-08-17 — First appointment correlated through Kafka and Notification

- Verified the receptionist-created appointment, its append-only booking audit,
  and the doctor's subsequent confirmation audit with distinct actors and
  request IDs.
- Verified both Scheduling outbox records published once without an error and
  matched Kafka partition 0 offsets 0 and 1 by event ID, appointment key, event
  type, and resource version.
- Verified Notification consumed both offsets with zero group lag, created one
  doctor inbox notification for the request, advanced its per-appointment
  cursor through confirmation, and rejected no records. The confirmation's
  `NO_ELIGIBLE_RECIPIENT` result is intentional for the doctor-authored action.
- Recorded the user's successful realtime browser observation, subsequent
  doctor inbox recovery after a full reload, and patient-side recovery of the
  confirmed appointment status.
- Next: request a second appointment from the linked patient portal using a
  different published slot, then verify doctor and receptionist projections.

### 2026-08-17 — Patient-owned registration link verified

- Verified the browser-created account link joins the matching patient identity
  to the expected verified Auth user and records that same user as the linking
  actor.
- Confirmed the appointment and outbox baselines remain zero, preserving a
  clean correlation point for the first receptionist booking.
- Clarified during acceptance that the portal/account link is optional and must
  never block receptionist registration, appointments, or care. The current
  manual claim is an internship mechanism; an opt-in, expiring invitation flow
  is the preferred future UX.
- Next: create the first receptionist appointment while the doctor's realtime
  notification client is connected, then correlate the resulting evidence.

### 2026-08-17 — Matching patient registration verified

- Verified the receptionist-created synthetic patient registration is active,
  belongs to the selected clinic, and uses the exact normalized email of the
  verified patient Auth account.
- Captured its generated registration ID and medical-record number plus its
  date of birth for the one-time patient-owned linking operation.
- Confirmed no `patient_account_link` exists yet, which is the expected state
  before patient authentication. No diagnostic query mutated service data.
- Next: log in as the patient, link the registration through the React page,
  and verify the private doctor/slot projection.

### 2026-08-17 — First doctor availability persisted

- Verified the browser-published doctor schedule exists in Scheduling Service's
  database under the active synthetic clinic and correct doctor membership.
- Verified its timezone, duration, lead time, horizon, location, and both
  weekly windows; no break or time-off rows were created.
- Confirmed the clean appointment baseline remains zero appointments and zero
  outbox events. No database row was created or edited through diagnostics.
- Next: create a fresh receptionist-owned synthetic patient registration using
  the exact verified patient Auth email, then record its linkage inputs.

### 2026-08-17 — Phase 4 readiness completed and fixtures audited

- Verified the React application returns HTTP 200 on `localhost:5173`; Vite is
  listening on IPv6 loopback in this run, explaining the earlier IPv4-only
  false negative.
- Completed the infrastructure/application readiness gate with all required
  services, Gateway, discovery registrations, Kafka consumer assignment, and
  frontend reachability verified.
- Used read-only service-owned database queries to confirm the existing active
  verified role accounts, clinic, memberships, departments, and doctor profile.
  No password hashes, tokens, cookie values, or database credentials were read
  into evidence.
- Confirmed Scheduling starts clean with zero schedules, appointments, and
  outbox events. Found that the existing unlinked patient registration email
  does not match the verified patient Auth account, so a new matching synthetic
  registration is required through the application before patient linking.
- Next: publish the doctor's first organisation-scoped availability through the
  React application and verify it was persisted.

### 2026-08-17 — Backend readiness and Kafka assignment verified

- Verified Auth, Organisation, Patient, Scheduling, Notification, and Gateway
  health endpoints all report `UP`.
- Verified Eureka lists all six applications as `UP` and Kafka reports an
  active Notification consumer assigned to appointment-topic partition 0.
- Confirmed the appointment topic remains empty, so the unset committed offset
  is expected and no delivery claim is made yet.
- The frontend is not listening on port 5173. No appointment or other test data
  was created, and the live acceptance test remains paused at readiness.
- Next: start the React frontend, verify port 5173, then prepare the synthetic
  receptionist and doctor sessions for the first correlated appointment.

### 2026-08-16 — Live Phase 4 preflight executed

- Verified PostgreSQL on port 5432, Memurai on port 6379, and Kafka on port
  9092; PostgreSQL accepts connections and Memurai returns `PONG`.
- Verified `sahha.scheduling.appointments.v1` still has one healthy partition
  with broker 1 as leader and in-sync replica.
- Confirmed all required Sahha application ports, Eureka, Gateway, and the
  frontend were stopped, so no application readiness or end-to-end delivery is
  claimed from this check.
- Confirmed the absent `sahha-notification-appointments-v1` group is consistent
  with Notification being stopped before its first committed event. No data or
  runtime configuration was changed.
- Next: start the required applications and frontend in dependency order, then
  repeat health, discovery, Gateway, and consumer-group checks.

### 2026-08-14 — Live Kafka producer and consumer infrastructure verified

- Corrected the user-applied Spring Boot 4 dependency coordinates in both
  Scheduling and Notification to use `spring-boot-starter-kafka`, restoring
  Boot's `KafkaTemplate` and listener-container auto-configuration.
- Enabled only Scheduling's outbox publisher and Notification's appointment
  consumer in their local IntelliJ configurations; both target the local
  broker without placing environment-specific behavior in base properties.
- Verified both service health endpoints, the one-partition appointment topic
  leader/ISR, and the active Notification consumer-group assignment. The topic
  currently has zero records, so delivery is not yet claimed.
- Verified the affected Maven reactor: all 29 Scheduling and 31 Notification
  tests pass with zero failures, errors, or skips; `git diff --check` passes.
- Next: create one authenticated appointment through Gateway and correlate its
  outbox row, Kafka record, Notification inbox row, and realtime or REST
  recovery result.

### 2026-08-14 — Native local Kafka broker started

- User-verified Apache Kafka 4.3.1 running locally in KRaft mode on port 9092
  without Docker, WSL, or ZooKeeper.
- Recorded the Windows launcher accommodations: a short `SUBST` path for the
  expanded classpath, explicit Log4j configuration URLs, and a bounded
  256-512 MiB local heap that bypasses the removed `wmic` command.
- No Sahha topic, application producer/consumer, or event-delivery claim is
  complete yet.
- Next: create and verify `sahha.scheduling.appointments.v1`, enable both Kafka
  application paths, and capture one correlated appointment event.

### 2026-08-14 — Phase 4 workflow and observability guide drafted

- Added the consolidated Phase 4 workflow, performance, and observability
  guide with the actual service boundaries, synthetic role journey, expected
  appointment states, authorisation denials, realtime path, and REST recovery.
- Explained the approximately 504 kB minified frontend main-chunk warning and
  recorded route-level lazy loading as a measured future optimisation rather
  than hiding the Vite warning.
- Added repeatable browser and PowerShell response timing, Kafka topic/event
  and consumer-lag inspection, safe Memurai key/TTL/latency inspection, and
  PostgreSQL statement and execution-plan timing instructions.
- Separated official browser responsiveness guidance from provisional Sahha
  local p75/p95 budgets so no target is represented as a healthcare regulation
  or measured production result.
- Verified all 22 PowerShell examples parse and `git diff --check` passes. The
  live acceptance gate remains open because Kafka is not installed/running,
  application services were stopped during inspection, and no live percentile
  or end-to-end event evidence has been captured.
- Next: install and start a native Kafka broker, enable the Scheduling and
  Notification Kafka paths, and capture one correlated appointment event
  through PostgreSQL, Kafka, Notification, and WebSocket using the guide.

### 2026-08-14 — Limited patient appointment boundary verified

- Added Patient Service's durable verified Auth-account link, minimum
  self-registration and scheduling-context projections, transactional
  audit/outbox record, Flyway version 3, safe Problem Details, and focused
  ownership/security coverage.
- Added Organisation's minimum patient-visible active-doctor directory and
  Scheduling's patient-owned doctor/slot, booking, and appointment-status
  contracts. Scheduling Flyway version 6 distinguishes patient actors without
  fabricating an organisation membership and preserves staff attribution.
- Connected the approved patient visits route to the real Gateway APIs with a
  one-time ownership link, published-slot selection, idempotent appointment
  request, status history, safe error/retry behavior, responsive styling, and
  no clinical or mock-only fields.
- Corrected the new TanStack Query test to assert mutation variables without
  depending on its internal callback context. Hardened the existing staff
  directory async test after the full parallel frontend suite exposed a
  one-second timing flake; isolated behavior was already correct.
- Verified the full affected backend reactor: 38 Organisation, 12 Patient, and
  29 Scheduling tests passed with no failures, errors, or skips. Verified all
  77 frontend tests in 26 files, the TypeScript/Vite production build, and
  `git diff --check`. The build's approximately 504 kB main-chunk warning is
  recorded for measured optimisation.
- Next: execute and document the complete live Phase 4 Gateway workflow for
  all five roles, including realtime/recovery and denial checks plus the
  required response-time, Kafka, Redis, and PostgreSQL evidence.

### 2026-08-14 — Appointment care-flow frontend and UI audit verified

- Connected the approved appointment board to the verified check-in, start,
  complete, and no-show Gateway commands with state-, role-, time-, and
  optimistic-version-aware controls.
- Added the receptionist's non-clinical waiting list and preserved the owning
  doctor's exclusive start/complete boundary. No receptionist clinical fields
  or actions were introduced.
- Added three lifecycle component tests, expanded the REST adapter contract
  test, and verified all 72 frontend tests in 25 files plus TypeScript and the
  production Vite build.
- Ran the full mock-role browser regression across 11 phone, tablet, and
  desktop captures. Every viewport matched its document/body width and the
  tested drawers and mobile notification panel behaved correctly.
- Audited all 40 frontend form call sites, 402 button call sites, the three
  global style layers, shared management drawers, inline composers, and
  workflow drawers. Added a safe shared hover response for the main button
  primitives and recorded the remaining form, branding, typography,
  interaction, and focus inconsistencies for targeted consolidation.
- Recorded a mandatory pre-Phase-5 gate requiring the full application test
  guide, live role workflow, response-time baseline, Kafka/Redis inspection,
  PostgreSQL query timing, security denials, and targeted UI consistency pass.
  These items are deliberately not marked complete from mock browser evidence.
- Next: integrate the limited patient appointment request/status view through
  Gateway with explicit patient-account identity linkage and focused
  authorisation tests.

### 2026-08-12 — Care-delivery appointment lifecycle verified

- Added the check-in, start, complete, and no-show Scheduling commands with an
  explicit state matrix, active-organisation/resource authorization, owning
  doctor rules, operational check-in authority, and a scheduled-start guard
  for no-show.
- Extended aggregate mutation, safe Problem Details, append-only audit event
  types, minimized transactional outbox events, and Scheduling Flyway version
  5. Replayed commands remain single-write and stale versions remain safe
  conflicts.
- Extended Notification's version-1 event decoder and Flyway version 2 so the
  new events are consumed rather than rejected. Receptionist check-in creates
  one minimal doctor notification; doctor care actions do not self-notify or
  invent a patient account recipient. Updated the React notification contract
  and title for `PATIENT_CHECKED_IN`.
- Added policy, HTTP lifecycle, temporal eligibility, mapper, decoder,
  projection, and migration coverage. The first gate found only a synthetic
  `LocalTime.MAX` PostgreSQL rounding issue; restoring the stable fixture
  window resolved it.
- Fresh `clean verify` passed 27 Scheduling and 31 Notification tests and
  packaged both JARs. All 69 frontend tests, TypeScript, Vite build, XML, and
  whitespace checks also pass.
- The Phase 4 UI/live exit criteria remain open because reception and doctor
  controls are not yet connected to these new commands in the browser.
- Next: integrate receptionist check-in/waiting and doctor start/complete/
  no-show controls into the real React appointment board with focused tests.

### 2026-08-12 — Doctor notification frontend integrated

- Added the real doctor notification inbox, typed REST contracts, shared CSRF
  access for STOMP `CONNECT`, and a dependency-free native STOMP WebSocket
  adapter with heartbeats, bounded reconnect, validation, and teardown.
- Made persisted REST recovery authoritative after initial connection and
  every reconnect. Realtime messages update unread state, invalidate the
  active organisation's appointment queries, and navigate to the real doctor
  appointment board without exposing patient or clinical data.
- Bound the connection and TanStack Query caches to the current user and
  active organisation. Organisation switching closes the previous socket;
  mock role previews deliberately perform no private network calls.
- Added eight focused tests. All 69 frontend tests, the TypeScript/Vite build,
  `git diff --check`, and the responsive browser suite pass. The 375 px browser
  check also opens and bounds-checks the notification panel.
- Kept the live full-stack doctor-receives-notification exit criterion open;
  it requires a manual run with all infrastructure and participating services.
- Next: implement the check-in, start, complete, and no-show backend lifecycle
  with actor permissions, idempotent audit, outbox events, and tests.

### 2026-08-12 — Organisation-bound WebSocket backend gate completed

- Inspected the fresh captured `clean verify` results: all 27 API Gateway and
  all 28 Notification Service tests passed with zero failures, errors, or
  skips.
- Confirmed fresh executable packages at 00:43: the 67,264,413-byte Gateway
  JAR and 110,185,134-byte Notification JAR.
- Marked authenticated in-app WebSocket delivery complete. The verified path
  covers Gateway proxy upgrade, signed-cookie authentication, active
  membership revalidation, raw CONNECT CSRF, subscription authorisation,
  post-commit minimum-data delivery, reconnect-safe REST persistence, and
  same-user organisation isolation.
- Phase 4 remains in progress: the browser notification experience,
  receptionist check-in, start/complete/no-show lifecycle, and limited patient
  projection are not yet complete.
- Next: integrate doctor notifications in the approved React frontend with
  Gateway STOMP, REST recovery, reconnect handling, organisation switching,
  and focused automated tests.

### 2026-08-12 — WebSocket subscription readiness check corrected

- Inspected the post-CSRF-fix gate. All 27 Gateway tests still passed and the
  Notification WebSocket client successfully reached STOMP `CONNECTED`,
  proving authentication and raw CSRF validation now work.
- The remaining error was a test-only timeout at the SUBSCRIBE receipt wait;
  the Spring simple broker registered the subscription but did not return the
  optional receipt assumed by the test.
- Replaced that receipt assumption with a bounded `SimpUserRegistry` wait for
  the exact user-plus-organisation principal and notification destination.
  Notification publication starts only after the authorised subscription is
  visible on the server.
- Static validation passes. Phase 4G remains pending until the full fresh gate
  verifies delivery and same-user cross-organisation isolation.
- Next: rerun the captured Phase 4G clean verification command and inspect all
  fresh reports before starting frontend notification integration.

### 2026-08-12 — STOMP CSRF format mismatch corrected

- Inspected the fresh reports: all 27 Gateway tests passed, while Notification
  ran all 28 tests with one `ConnectionLostException` before STOMP
  `CONNECTED`; all other Notification tests passed.
- Traced Spring Security 7.1 configuration and confirmed that
  `@EnableWebSocketSecurity` defaults to `XorCsrfChannelInterceptor`. Sahha's
  CSRF endpoint and frontend intentionally echo the raw token from the readable
  cookie, so the valid CONNECT header was decoded as an XOR value and rejected.
- Registered the plain constant-time `CsrfChannelInterceptor` using the
  framework's override bean name and removed the duplicate manual
  `CsrfTokenHandshakeInterceptor`; the framework still bridges the HTTP token
  into the WebSocket session automatically.
- Static validation remains clean. Phase 4G is still pending until the focused
  raw-token success, missing-token rejection, tenant isolation, and full
  Notification/Gateway gates pass unrestricted.
- Next: rerun the captured Phase 4G clean verification command and inspect all
  fresh reports before starting frontend notification integration.

### 2026-08-11 — Spring 7 forwarded-header compile break corrected

- Inspected the captured unrestricted build log. Gateway stopped before test
  compilation with one error: Spring 7 no longer provides
  `HttpHeaders.FORWARDED`.
- Replaced only the removed constant with the standard `Forwarded` header
  literal. The Gateway continues stripping that untrusted browser-supplied
  forwarding header before proxying.
- `git diff --check` passes; Phase 4G remains unverified until a fresh clean
  Notification/Gateway gate completes.
- Next: rerun the captured Phase 4G clean verification command and inspect the
  new log for any later compilation, startup, or assertion failures.

### 2026-08-11 — Organisation-bound WebSocket delivery added; gate pending

- Added authenticated native STOMP delivery, exact-origin handshake policy,
  live Organisation membership validation, cookie-bound CONNECT CSRF, and a
  user-plus-active-organisation principal namespace in Notification Service.
- Added post-commit, minimum-DTO user delivery that cannot affect committed
  Kafka processing; REST history and unread count remain the explicit
  reconnect recovery contract.
- Audited the installed Gateway MVC implementation and confirmed it has no
  WebSocket proxy handler. Migrated the small edge module to Gateway Server
  WebFlux while preserving its existing security and REST behavior, then
  added the load-balanced Notification WebSocket route.
- Migrated the 26 existing Gateway checks to reactive test contracts and added
  focused Notification/Gateway tests for CSRF, live membership, post-commit
  failure isolation, same-user tenant isolation, and real proxy upgrade.
- `git diff --check` passes. Managed compilation remains unavailable because
  the sandbox cannot resolve Spring Boot 4.1 and elevated Maven access was
  rejected; all new work remains explicitly unverified.
- Next: run
  `.\mvnw.cmd -pl notification-service,api-gateway -am clean verify` in the
  unrestricted project terminal, inspect every fresh result, and fix all
  failures before starting frontend notification integration.

### 2026-08-11 — Notification REST recovery gate completed

- Inspected the fresh unrestricted Notification reports generated at 19:56:
  all 18 tests passed with zero failures, errors, or skips, including all five
  inbox HTTP integration tests.
- Confirmed the 109,681,855-byte executable Notification JAR was freshly
  packaged and contains the REST controller, resource-server configuration,
  OpenAPI configuration, and inbox service classes.
- Marked authenticated REST history, unread count, idempotent mark-one,
  tenant/recipient-scoped mark-all, live membership revalidation, CSRF,
  Problem Details, OpenAPI, and Gateway forwarding complete.
- Phase 4 remains in progress because authenticated WebSocket delivery,
  frontend notification integration, patient routing, check-in, and the
  remaining appointment lifecycle commands are separate slices.
- Next: implement authenticated, active-organisation-scoped WebSocket/STOMP
  delivery through Gateway with post-commit publication, reconnect-safe REST
  recovery, and focused isolation tests, without frontend integration yet.

### 2026-08-11 — Notification access-denial test restubbing corrected

- Inspected the fresh unrestricted reports: all 26 Gateway tests passed, while
  Notification compiled and ran all 18 tests with 17 passes and one error in
  `authenticationPaginationAndLiveMembershipFailuresAreSafe`.
- The production exception mapping was not the failure. The test first stubbed
  the Organisation context mock to throw access denied, then attempted to
  replace it with `when(mock.resolve(...))`; that restubbing call triggered the
  already-installed exception before Mockito could replace it.
- Changed both failure-path stubs to `doThrow(...).when(...)`, which replaces
  behavior without invoking the already-throwing method. `git diff --check`
  passes; the corrected Notification test still requires an unrestricted
  rerun.
- Next: run
  `.\mvnw.cmd -pl notification-service -am clean verify`, then inspect all 18
  fresh Notification results before marking Phase 4F complete.

### 2026-08-11 — Notification REST recovery implementation added; gate pending

- Added independent Notification resource-server validation, active
  organisation extraction, live Organisation membership revalidation,
  cookie/header CSRF enforcement, request IDs, safe Problem Details, and
  non-cacheable responses.
- Added bounded inbox history, unread count, idempotent owner-scoped mark-one,
  and tenant/recipient-scoped mark-all APIs. Browser input cannot select a user
  or organisation, and response DTOs exclude internal ownership/source IDs and
  sensitive appointment-event fields.
- Added Springdoc security documentation and the authenticated load-balanced
  Gateway route for `/api/v1/notifications/**`.
- Added seven Notification and one Gateway test methods for claim validation,
  authentication, CSRF, live membership, tenant/recipient isolation,
  pagination, response minimisation, read idempotency/scoping, OpenAPI, and
  forwarding.
- `git diff --check` and POM XML/static route/test discovery pass. Maven could
  not resolve Spring Boot `4.1.0` inside the restricted workspace, and elevated
  access to the external Maven cache/network was rejected, so the new slice is
  deliberately not marked complete.
- Next: run
  `.\mvnw.cmd -pl notification-service,api-gateway -am clean verify` in the
  unrestricted project terminal, then inspect and resolve all fresh failures
  before starting WebSocket delivery.

### 2026-08-11 — Appointment Notification consumer gate completed

- Inspected the fresh unrestricted `clean verify` outputs produced between
  05:05 and 05:06: all 22 Scheduling and 11 Notification tests passed with
  zero failures, errors, or skips.
- Confirmed the packaged Scheduling and Notification executable JARs and their
  compiled Flyway version 4 and version 1 migration resources are present.
- Marked appointment outbox publication and Notification Service appointment
  consumption complete. Durable event-ID deduplication, stale-version
  suppression, safe invalid-message receipts, minimum doctor projections, and
  recipient-boundary behavior are now covered by the passing gate.
- Phase 4 remains in progress because authenticated REST inbox recovery,
  read/unread commands, WebSocket delivery, frontend notification integration,
  patient routing, and the remaining appointment lifecycle commands are
  separate slices.
- Next: implement the authenticated, active-organisation-scoped Notification
  REST API for inbox history, unread count, and read-state changes through
  Gateway without starting WebSocket delivery yet.

### 2026-08-10 — Scheduling gate passed; Notification fixture corrected

- Inspected fresh unrestricted reports: all 22 Scheduling tests passed with
  zero failures, errors, or skips, so the Scheduling appointment outbox is now
  marked verified.
- Notification reached all 11 tests with ten passes and one error in the
  stale-version scenario: the test created one appointment under two random
  organisation IDs, and the production cursor correctly rejected that tenant
  change before evaluating event age.
- Corrected only the test data so every related event shares one explicit
  organisation ID. Also corrected the other helper calls so organisation,
  patient, and actor UUIDs follow the declared parameter order. The production
  tenant guard was preserved.
- The corrected fixture passes whitespace/static inspection. The agent-side
  clean Maven run remains prohibited from accessing the external Maven cache
  and local PostgreSQL test schema, so no new Notification result or package
  build is claimed.
- Next: rerun
  `.\mvnw.cmd -pl scheduling-service,notification-service -am clean test` in
  the unrestricted project terminal, then inspect the fresh 22 Scheduling and
  11 Notification results before packaging.

### 2026-08-10 — Appointment Notification consumer implemented; joint gate pending

- Connected Notification Service to its owned PostgreSQL database with JPA,
  Flyway, Hibernate schema validation, UTC timestamps, and Kafka consumer
  configuration.
- Added Flyway version 1 for consumed-event deduplication, rejected-message
  receipts, aggregate-version cursors, and minimum doctor inbox projections.
- Added strict Scheduling appointment-event decoding and Kafka-key validation,
  transactional consumption, persistent event-ID idempotency, stale-version
  suppression, and safe no-recipient outcomes.
- Limited doctor notifications to externally authored request, reschedule, and
  cancellation events. Patient delivery is not inferred from a Patient Service
  identity that is not linked to an Auth account.
- Added safe poison-message handling that stores only Kafka coordinates, a
  reason code, and the payload SHA-256 fingerprint; raw event content is not
  persisted or logged.
- Added 11 Notification tests for migration, contract validation, consumer
  delegation/rejection, idempotency, stale events, data minimisation, recipient
  rules, and rejection fingerprints.
- Verified POM parsing, whitespace, test discovery, and the production inbox
  field boundary. The focused Maven run could not resolve Spring Boot parent
  `4.1.0` because the restricted workspace cannot access Maven Central/cache;
  the elevated run was denied. No backend gate is marked complete.
- No REST notification API, WebSocket/STOMP delivery, frontend change, or
  patient notification routing was added.
- Next: run
  `.\mvnw.cmd -pl scheduling-service,notification-service -am clean test`,
  verify 22 Scheduling and 11 Notification tests with zero failures, and fix
  any compilation, Flyway, Hibernate-validation, or behavior failure before
  starting notification delivery APIs.

### 2026-08-06 — Appointment outbox implementation added; backend gate pending

- Added Scheduling Flyway version 4 and the appointment outbox persistence
  model with one event per appointment audit row, stable IDs, aggregate
  versions, attempt state, and expiring claims.
- Coupled appointment booking and lifecycle event recording to their existing
  local transactions while preserving command idempotency and rollback
  behavior.
- Added a minimized schema-version-1 event mapper. It excludes registration and
  membership identifiers, transition reasons, patient contact information,
  and clinical content.
- Added the keyed Kafka publisher, idempotent producer configuration,
  `FOR UPDATE SKIP LOCKED` claim batches, bounded acknowledgement waits,
  expiring-lease recovery, exponential retry, and claim-token ownership checks.
- Added seven focused test methods, bringing Scheduling to 22 source test
  methods, including PostgreSQL claim recovery and HTTP outbox persistence.
- Verified `git diff --check` and the sensitive-field boundary scan. Maven could
  not begin dependency resolution in the restricted workspace, so Flyway
  version 4 and the new tests are not yet marked verified.
- No Notification consumer, WebSocket delivery, or patient projection was
  added.
- Next: run `.\mvnw.cmd -pl scheduling-service -am clean test`, inspect the
  fresh reports for all 22 Scheduling tests with zero failures, and resolve any
  compilation, migration, or test failure before consuming the events.

### 2026-08-06 — Appointment lifecycle backend gate completed

- Verified fresh Surefire reports generated by the unrestricted clean Maven
  run: all 38 Organisation, 15 Scheduling, and 25 Gateway tests passed with
  zero failures, errors, or skips.
- Confirmed the compiled Scheduling output contains Flyway version 3 plus the
  new lifecycle HTTP integration and transition-policy test classes.
- Marked the explicit transition matrix, actor-specific permissions,
  confirm/reject/reschedule/cancel commands, mandatory reasons, real
  receptionist scheduling UI, real doctor appointment board, and safe
  transition/version conflicts complete.
- Phase 4 remains in progress because check-in/start/complete/no-show,
  transactional appointment events, Notification consumption, WebSocket
  delivery, and the limited patient projection are separate remaining slices.
- Next: implement the Scheduling transactional outbox for minimal appointment
  lifecycle events, an idempotent Kafka publisher with retry-safe claiming,
  and focused persistence/publishing tests without starting the Notification
  consumer yet.

### 2026-08-05 — Appointment lifecycle implementation added; backend gate pending

- Added Scheduling Flyway version 3, current status reasons, unique
  organisation-scoped lifecycle command identifiers, prior/new schedule
  snapshots, and append-only confirm/reject/reschedule/cancel audit events.
- Added the explicit transition matrix, doctor-ownership and operational-role
  policy, tenant-scoped appointment queries, optimistic versions, idempotent
  command replay, mandatory reasons, exact-slot rescheduling, and safe `404`,
  `409`, validation, and authorisation Problem Details mappings.
- Extended Organisation's minimum scheduling directory so a doctor can
  revalidate their own active doctor membership but cannot resolve another
  doctor; receptionist and Organisation Administrator behavior is unchanged.
- Replaced the doctor and receptionist mock appointment routes with the real
  Scheduling API lifecycle page, preserved the existing design language, and
  sourced reschedule choices from live availability. Reception has no
  confirm/reject controls.
- Added focused matrix, Organisation directory, Scheduling HTTP/security,
  audit/idempotency/version, frontend REST, and role-aware component tests.
- Verified frontend TypeScript, 61 Vitest tests across 22 files, the Vite
  production build, and `git diff --check`.
- Maven validation could not start in the restricted sandbox because the
  Spring Boot parent was unavailable and external/cache access was denied;
  elevated execution was also rejected. Backend completion remains
  deliberately unclaimed.
- Next: run the unrestricted Scheduling, Organisation, and Gateway Maven suites
  against local PostgreSQL and resolve any compilation, migration, or test
  failure before starting the appointment outbox/Kafka slice.

### 2026-08-05 — Appointment booking backend validation completed

- Inspected the fresh unrestricted Surefire reports produced between 04:07
  and 04:09. All 38 Organisation, 10 Scheduling, and 25 Gateway tests passed
  with zero failures, errors, or skips.
- Verified Organisation's minimum scheduling-doctor contract, Scheduling
  Flyway version 2 and Hibernate schema validation, availability-backed and
  idempotent booking, patient/doctor/actor revalidation, CSRF and role denial,
  append-only booking audit, occupied-slot subtraction, Gateway forwarding,
  and the concurrent PostgreSQL exclusion-constraint race.
- Marked overlap prevention, the double-booking concurrency test, and the
  receptionist booking outcome complete. Phase 4 remains in progress because
  lifecycle transitions, check-in, outbox/Kafka, notifications, and patient
  projections are still separate milestones.
- Next: define and implement the explicit appointment transition matrix plus
  versioned confirm, reject, reschedule, and cancel commands with actor-specific
  permissions and mandatory reasons where applicable.

### 2026-08-05 — Appointment booking foundation implemented

- Added Scheduling Flyway version 2, the appointment aggregate and status
  vocabulary, booking request idempotency, local append-only booking audit,
  relevant organisation/patient/doctor indexes, and a PostgreSQL GiST
  exclusion constraint that rejects overlapping doctor time ranges.
- Added the availability-backed booking orchestrator and transactional
  persistence boundary. It accepts only an exact calculated slot, checks the
  current booking horizon/lead time/breaks/time off, revalidates the actor,
  doctor, and patient through their owning services, and maps stale or
  concurrent bookings to safe conflicts.
- Added a minimum Organisation scheduling-doctor endpoint that returns only
  active membership ID, organisation/user IDs, display name, and membership
  version to authorised receptionists/administrators; the full staff record is
  not exposed or copied.
- Routed appointment commands through Gateway and removed booked intervals
  from subsequent availability results.
- Integrated active-patient search, slot selection, idempotent booking, error
  states, and successful slot refresh into the receptionist React workflow.
- Added persistence/Flyway, HTTP/security, idempotency, local-audit,
  occupied-slot, Organisation-directory, Gateway-routing, REST-adapter, UI,
  and true two-transaction database exclusion tests.
- Verified all 21 frontend test files and 58 tests, TypeScript checking, the
  Vite production build, Maven XML parsing, and `git diff --check`.
- Backend verification remains open because the restricted environment cannot
  resolve the Spring parent or access the user's Maven cache. No backend task
  is marked complete until the unrestricted test command passes.
- Next: run
  `.\mvnw.cmd -pl organisation-service,scheduling-service,api-gateway -am test`
  from unrestricted local PowerShell and resolve any reported failure.

### 2026-08-05 — Doctor availability backend validation completed

- Inspected the fresh unrestricted Surefire reports produced at 03:36. All 7
  Scheduling Service tests and all 24 Gateway tests passed with zero failures,
  errors, or skips.
- Verified Scheduling application startup, Flyway version 1, Hibernate schema
  validation, availability persistence, deterministic slot subtraction,
  doctor ownership, receptionist read access, cookie CSRF rejection,
  optimistic-version conflicts, and Gateway forwarding.
- Marked the Phase 4A availability model, slot calculation, real frontend
  integration, and doctor-configuration outcome complete. Phase 4 remains in
  progress because appointments, transitions, check-in, events, and real-time
  notifications are separate remaining slices.
- Next: implement the Scheduling-owned appointment aggregate, Flyway version
  2, initial booking command, and transaction-safe prevention of overlapping
  appointments for one doctor and slot.

### 2026-08-05 — Doctor availability vertical slice implemented

- Replaced the empty Scheduling Service scaffold with PostgreSQL/JPA/Flyway,
  resource-server and cookie-CSRF security, live Organisation-context checks,
  safe Problem Details, request IDs, OpenAPI, and an organisation-scoped
  availability aggregate with weekly windows, breaks, time off, location,
  timezone, duration, lead time, horizon, audit metadata, and optimistic
  locking.
- Added doctor-owned `GET/PUT /api/v1/availability/me`, authorised published
  doctor discovery, and deterministic slot calculation endpoints. The slot
  algorithm removes breaks and full/partial time off and rejects past,
  excessive, reversed, and out-of-horizon ranges.
- Routed Scheduling through Eureka-aware Gateway rules and added Gateway,
  HTTP/security, persistence/migration, and slot-calculation tests.
- Replaced the doctor's browser-local availability form with a real TanStack
  Query integration and added a receptionist read-only doctor/slot browser.
  Availability and slot caches are keyed by active organisation and discard a
  doctor selection that is not published in the newly selected organisation;
  appointment creation intentionally remains the next bounded slice.
- Verified all 19 frontend test files and 56 tests, `npm.cmd run typecheck`,
  `npm.cmd run build`, Maven XML parsing, and `git diff --check`.
- Backend verification remains open because the restricted execution
  environment cannot read the user's Maven dependency cache or test
  PostgreSQL. The attempted reactor compile reached compilation before that
  policy denial and produced no Java diagnostic.
- Next: run
  `.\mvnw.cmd -pl scheduling-service,api-gateway -am test` from unrestricted
  local PowerShell and resolve any reported failure before live browser smoke
  testing.

### 2026-08-05 — Phase 3 live validation and Scheduling handoff

- Recorded the user's successful live browser verification after the shared
  CSRF recovery correction; repeated department creation now completes through
  Gateway with the active Organisation Administrator context.
- Closed Phase 3 because its patient registration, search, duplicate handling,
  administrative projection, cross-organisation denial, automated backend and
  frontend checks, synthetic test fixtures, and live workflow evidence are all
  present.
- Selected doctor availability and deterministic slot calculation as the first
  bounded Phase 4 milestone. Appointment persistence, lifecycle transitions,
  Kafka events, and real-time notifications follow after this foundation.
- Next: define the Scheduling Service availability model, API/security
  contract, and Flyway migration before implementation.

### 2026-08-05 — Shared frontend CSRF recovery

- Confirmed from the authoritative local state that the tested Organisation
  Administrator membership is active, the Auth session contains the same
  active organisation and `ORGANIZATION_ADMIN` role, and the first department
  was persisted. The misleading second-create `403` was therefore not an
  organisation-authority failure.
- Moved stale-CSRF recovery from Auth-only mutations into the shared Gateway
  HTTP client. Every unsafe Auth, Organisation, and Patient request now clears
  its cached token, obtains the current CSRF cookie/header value, and retries
  exactly once after a `403`; safe requests are never retried and a repeated
  denial is returned normally.
- Removed the redundant Auth-specific retry and added focused tests for a
  successful refreshed-token retry, the one-retry limit, and safe-request
  behavior.
- Verified all 53 frontend tests, TypeScript checking, the Vite production
  build, and the earlier focused 14-test Auth/Department/HTTP-client suite.
- Next: reload the frontend and retry adding the second department through the
  running Gateway to confirm the live browser workflow.

### 2026-08-05 — Gmail plus-alias identity lookup correction

- Reproduced the live Organisation Administrator assignment failure against
  the authoritative local databases: the target plus-alias account was active
  and verified, and the actor retained the persisted `PLATFORM_ADMIN` role.
- Corrected Organisation Service's Auth directory request to expand the email
  as an encoded URI-template value. This preserves `+` as `%2B` instead of
  allowing query parsing to interpret it as a space and return a misleading
  account-not-found response.
- Added a focused client regression test using
  `ffaresjebali+sahha-org-admin@gmail.com`. `git diff --check` passes. The
  focused Maven run reached Java compilation but the restricted sandbox denied
  the compiler access to the user's external Maven cache, so backend validation
  and the live assignment retry require the updated Organisation Service to be
  rebuilt and restarted locally.
- Next: rerun Organisation Service tests, restart the service, and retry the
  live administrator assignment before continuing the Phase 3 browser flow.

### 2026-08-05 — Patient and Gateway backend validation completed

- Inspected the fresh Surefire reports after applying Patient Flyway version
  2. All 10 Patient Service tests and all 23 Gateway tests passed with zero
  failures, errors, or skips.
- Verified migration and Hibernate schema validation, Patient application
  startup, HMAC identifier protection, registration/search/detail, duplicate
  decisions, cross-organisation hiding, receptionist projection boundaries,
  CSRF/role/version denial, OpenAPI, and Gateway routing.
- Marked the now-verified Phase 3 implementation and security tasks complete.
  Phase 3 itself remains in progress until the real services and frontend pass
  the live receptionist workflow through Gateway.
- Next: start the required local services and perform the live Phase 3 browser
  workflow with synthetic patient data.

### 2026-08-05 — Administrative patient registry implementation started

- Corrected the first local backend validation failure with forward-only
  Patient Flyway version 2. PostgreSQL exposed the fixed-length identifier and
  country columns as `bpchar`, while their JPA mappings require `VARCHAR`;
  version 2 aligns all three affected columns without changing the already
  applied version 1 migration. The persistence test now expects schema version
  2. Gateway tests had passed; the apparent Patient-wide failure was one
  shared application-context startup error followed by Spring's context
  failure-threshold skips.
- Replaced the database-free Patient scaffold with a service-owned PostgreSQL
  configuration, Hibernate validation, and Flyway version 1 for stable patient
  identity, tenant registration/contact records, append-only audit, and a
  transactional outbox.
- Added keyed HMAC identifier protection and last-four masking; neither API
  responses, local audit metadata, nor outbox payloads contain a submitted
  national ID/passport, patient name, address, phone, or email.
- Added weighted duplicate detection for strong identifier,
  name/date-of-birth, phone, and email matches. Masked candidates require an
  explicit same-person link or enumerated distinct-person reason; an exact
  strong-identifier match cannot be overridden.
- Added tenant-scoped create, duplicate-check, list/search, detail, optimistic
  update, and administrative-history endpoints with safe Problem Details and
  OpenAPI documentation.
- Added Patient resource-server validation, cookie CSRF enforcement, coarse
  receptionist/Organisation Administrator policy, live Organisation Service
  membership revalidation, and cross-organisation `404` resource hiding.
- Added acknowledgement-aware Patient outbox publication code and a minimal
  PII-free event mapper. Publication remains disabled by default until Kafka is
  intentionally started.
- Routed `/api/v1/patients` through Gateway and added a routing integration
  test.
- Added backend integration tests for registration/search/detail, masked exact
  matching and cross-organisation linking, reviewed possible duplicates,
  clinical-field serialization boundaries, CSRF/role/version denial, Flyway,
  append-only audit, identifier protection, and OpenAPI.
- Added the frontend administrative patient model and REST adapter separately
  from the legacy clinical/mock `Patient`, then connected the receptionist
  directory/detail and registration/duplicate-review screens with TanStack
  Query, React Hook Form, and Zod.
- Verified `npm.cmd run typecheck`, all 50 frontend tests, the Vite production
  build, and `git diff --check`. The offline Maven check also confirmed the
  blocker is environmental: Spring Boot parent `4.1.0` is absent from the
  local cache and Maven Central is unavailable inside the restricted sandbox.
  No Patient or updated Gateway backend test is marked complete yet.
- Next: run the Patient Service and Gateway Maven suites against local
  PostgreSQL and fix any reported failures before live browser validation.

### 2026-08-05 — Phase 2 backend validation fixes

- Inspected the fresh unrestricted Surefire reports instead of relying on the
  earlier sandbox compilation attempt. All 22 Gateway tests passed.
- Traced all 30 initial Organisation context errors to one missing test-only
  configuration value: `StaffInvitationProperties.validity` was `null`
  because the test `application.properties` overrides the main resource.
- Added `sahha.organisation.staff-invitation.validity=P7D` explicitly to the
  Organisation test configuration. The next Organisation run started Flyway
  version 6, validated seven migration resources, and passed 35 of 36 tests.
- Traced the sole remaining `401`/`404` mismatch to a malformed four-segment
  mocked JWT in `StaffInvitationHttpIntegrationTests`; the production resolver
  correctly requires three segments. Corrected only the fixture and preserved
  the expected cross-organisation `404` hiding behavior.
- The fresh unrestricted rerun completed at 00:39 on 2026-08-05: all 22
  Gateway tests and all 36 Organisation tests passed with zero failures,
  errors, or skips. The organisation staff lifecycle slice is verified.
- Next: inspect the Patient Service skeleton and existing frontend registration
  contracts, then define the tenant-scoped administrative patient-registry
  contract before implementing its first migration.

### 2026-08-04 — Organisation staff directory and membership lifecycle

- Added Organisation Service Flyway version 6 with tenant-constrained staff
  department assignments and organisation-specific doctor profiles. Composite
  foreign keys prevent cross-organisation membership/department references;
  partial unique indexes allow only one active placement per department and
  one active primary placement per staff membership.
- Added active-organisation administrator APIs to list/read accepted doctors
  and receptionists, assign/end department placement, suspend/reactivate
  access, and permanently remove a membership. Removal deactivates the staff
  role and ends active assignments; a removed membership cannot be restored.
- Added doctor-owned create/read/update professional-profile APIs. The
  administrator can read a doctor's organisation profile but cannot edit it;
  receptionists cannot use the doctor endpoint. External documentary licence
  verification remains deferred and examples use synthetic data.
- Enforced controller roles plus live membership/role/organisation checks,
  tenant resource hiding, CSRF on mutations, optimistic versions, safe Problem
  Details, append-only audit records, and minimal outbox payloads that omit
  professional and identity details.
- Added Gateway routes and OpenAPI coverage, expanded the Organisation Swagger
  guide, and added migration, HTTP lifecycle, role-denial, cross-tenant,
  audit/outbox, Gateway, frontend REST-adapter, and page tests.
- Replaced the Organisation Administrator's mocked Clinical teams and Staffing
  surfaces with the real staff directory while leaving non-admin Operations
  views unchanged. Added the doctor Professional profile route and preserved
  organisation-keyed TanStack Query caches.
- Verification passed for all 45 frontend tests, frontend TypeScript, the Vite
  production build, and Organisation Service production compilation of all
  119 sources. Backend test compilation remains unverified
  because this restricted Java process cannot access the external Maven cache;
  the requested elevated read was denied. No backend test is marked passed.
- Next: run the Organisation and Gateway staff-directory, invitation,
  migration, OpenAPI, and security suites in an unrestricted local terminal,
  resolve any failures, and only then mark the Phase 2 staff lifecycle slice
  complete.

### 2026-08-04 — Staff invitation and membership onboarding implementation

- Added Organisation Service Flyway version 5 and a tenant-owned staff
  invitation lifecycle for `DOCTOR` and `RECEPTIONIST`, including normalized
  email targeting, seven-day expiry, renew/revoke/accept/reject actions,
  optimistic locking, and one unresolved invitation per organisation/email.
- Added active-organisation-scoped administrator APIs plus caller-owned
  invitation APIs. The invited account is resolved through Auth's new
  caller-only `/api/v1/auth/account` projection; administrators cannot browse
  arbitrary Auth identities through this workflow.
- Kept the Auth network lookup outside the Organisation database transaction.
  Acceptance then creates the membership, assigns exactly the invited role,
  resolves the invitation, and stores append-only audit/outbox records in one
  Organisation transaction.
- Enforced live organisation-administrator membership checks, exact invited
  email binding, resource hiding across organisations/accounts, CSRF on
  mutations, safe Problem Details, and minimal secret-free outbox payloads.
- Added Gateway routes, OpenAPI assertions, Auth client coverage, and
  Organisation lifecycle/security integration tests.
- Replaced the mocked organisation access screen with real invitation
  management and added invitation accept/reject to organisation selection so a
  new staff member can join before an active organisation exists. Invitation
  responses include the authoritative organisation display name so the user
  knows which organisation they are joining before deciding.
- Verification passed for frontend TypeScript, all 38 frontend tests, Vite
  production build, and `git diff --check`. Backend production compilation
  produced the affected classes and reported `BUILD SUCCESS`, but backend test
  compilation could not run because the restricted Java process receives
  `AccessDeniedException` for the external Maven cache. No backend test is
  marked verified from that attempt.
- Next: run the Auth, Organisation, and Gateway invitation test suites in an
  unrestricted local terminal, resolve any failures, and mark the onboarding
  slice complete only after they pass.

### 2026-08-01 — Organisation-scoped department management

- Added Organisation Service Flyway version 4 with tenant-owned departments,
  organisation-local normalized-name/code uniqueness, active/inactive state,
  audit metadata, indexes, constraints, and optimistic locking.
- Added create, paginated list, read, update, and status-change APIs under
  `/api/v1/departments`. The organisation ID comes only from the signed
  `org_id` claim; it is absent from request forms and resource paths.
- Enforced both `ORGANIZATION_ADMIN` authority and a live database check for
  the caller's active membership, active role, and active organisation.
  Cross-organisation resource IDs return `404`; global `PLATFORM_ADMIN` or
  doctor roles alone return `403`; suspended memberships remain denied even
  when presented with a previously issued role-bearing token.
- Made every department mutation atomic with an append-only audit event and a
  minimal transactional outbox intent containing identifiers, status, and
  event metadata but no department description or organisation contact data.
- Added duplicate conflict and stale-version Problem Details, CSRF enforcement,
  OpenAPI operations, Gateway discovery routing, and full lifecycle/security
  integration coverage.
- Replaced the mocked Organisation Administrator department page with a real
  Gateway-backed React screen using TanStack Query cache keys scoped by active
  organisation, React Hook Form/Zod validation, create/edit/status workflows,
  safe error states, search, and responsive styling.
- Verification passed: Organisation Service 27 tests, Gateway 20 tests,
  frontend 32 tests, TypeScript typecheck, and Vite production build, with no
  failures, errors, or skips.
- Next: model the staff-invitation lifecycle and implement active-organisation
  doctor/receptionist invitation and membership onboarding with tenant-denial
  coverage.

### 2026-08-01 — Eureka client isolation and Gateway port alignment

- Diagnosed live healthy Auth and Organisation processes that created Eureka
  clients but never opened a connection or registered, while Gateway registered
  normally on port `8079`.
- Separated a primary plain `RestClient.Builder`, used by Eureka's bootstrap
  HTTP transport, from each explicitly qualified load-balanced builder used for
  Auth-to-Organisation and Organisation-to-Auth calls. This prevents service
  discovery from depending circularly on an initially empty service registry.
- Aligned the frontend local/example environment, smoke script, README, and
  current Auth/Gateway guides with the user's Gateway port `8079`.
- Live verification registered Auth on `8081`; an isolated Organisation
  instance registered on `9082` and was then stopped. Both application-context
  tests, frontend typecheck, and all 27 frontend tests passed. The existing
  IntelliJ Organisation process requires one restart to load the compiled fix.
- Next remains: model departments and implement active-organisation-scoped
  department management with cross-organisation denial tests.

### 2026-08-01 — Active organisation and scoped session context

- Added authenticated Organisation Service context APIs that list and resolve
  only the caller's active memberships in active organisations with active
  organisation roles; the user ID always comes from the verified JWT subject.
- Added Auth Service Flyway version 7 and persisted a validated active
  organisation plus canonical role snapshot on each `UserSession`, while
  retaining PostgreSQL as authority and upgrading the Redis projection schema.
- Added `POST /api/v1/auth/active-organisation`. Auth validates the requested
  context through the Eureka-aware Organisation Service client, locks the
  caller-owned session, updates Redis only after commit, records an append-only
  security event/outbox intent, and issues a new access cookie without creating
  or rotating a refresh token.
- Added `org_id` and `org_roles` access-token claims and context-bound Auth
  validation. A token carrying the previous context is rejected as soon as the
  session selection changes; Gateway and Organisation Service also reject
  malformed or unpaired scoped claims.
- Added Gateway routing for authenticated organisation APIs and kept
  Organisation Service's resource-server and membership checks authoritative.
- Added the React organisation selector, TanStack Query context discovery,
  canonical role-to-workspace routing, no-membership handling, safe error
  states, and a storage event that makes other tabs restore the changed
  server-side context without placing an organisation ID in browser storage.
- Verification passed: Auth Service 115 tests, Organisation Service 22 tests,
  Gateway 19 tests, frontend 27 tests, TypeScript typecheck, and Vite production
  build. The final Auth constructor refinement also compiled successfully.
- Next: model departments and implement active-organisation-scoped department
  management with cross-organisation denial tests.

### 2026-07-31 — Organisation Administrator membership assignment

- Added an exact-email Platform Account directory endpoint in Auth Service
  that returns only the identity fields required for membership eligibility;
  password, credential-version, session, and token data are never returned.
- Added Organisation Service Flyway version 3 with organisation memberships,
  separate multi-role assignments, lifecycle constraints, organisation/user
  uniqueness, lookup indexes, and target/resource-aware audit metadata.
- Added an Eureka-aware Auth account client that forwards only the current
  access credential, never a refresh or CSRF cookie, and keeps Organisation
  Service out of the Auth database.
- Added platform-protected assign/list/read administrator APIs beneath
  `/api/v1/platform/organisations/{organisationId}/administrators`, including
  exact account resolution, active/verified eligibility, duplicate denial,
  CSRF enforcement, safe Problem Details, and OpenAPI documentation.
- Made administrator assignment atomic across the membership, active
  `ORGANIZATION_ADMIN` role, append-only audit event, and secret-free Kafka
  outbox event; email and display-name snapshots are excluded from the event.
- Added the real Platform Admin assignment panel with TanStack Query,
  React Hook Form/Zod validation, identity and eligibility error states,
  membership list/read details, and cache invalidation after assignment.
- Verification passed: Auth Service 114 tests, Organisation Service 21 tests,
  Gateway 18 tests, frontend 25 tests, TypeScript typecheck, and Vite production
  build, with no failures, errors, or skips.
- Next: implement validated active-organisation selection and renew the
  authenticated session/token context with its scoped membership roles.

### 2026-07-31 — Platform organisation frontend integration

- Assigned the existing verified local development user a global
  `PLATFORM_ADMIN` role through a trusted manual database bootstrap; no
  password was created, recovered, or stored in plaintext.
- Added typed Organisation Service create/list/read frontend contracts and a
  Gateway-only REST adapter that inherits cookie authentication and CSRF
  protection from the shared HTTP client.
- Added TanStack Query at the application root with bounded staleness and
  conservative retries, then replaced the fake Platform Organizations screen
  with a searchable real directory, selected-resource details, organisation
  metrics, and a validated creation workflow.
- Added safe expired-session, missing-role, duplicate-name, loading, empty, and
  service-unavailable states without exposing backend internals.
- Kept the Gateway address environment-driven through `VITE_API_BASE_URL`, so
  the user's local Gateway port can change without editing feature code.
- Added REST and component coverage for Gateway URLs, credentialed requests,
  CSRF headers, create/list/read behaviour, real-data rendering, form mapping,
  and 403 guidance.
- Verification passed: TypeScript typecheck, six focused tests, 22 complete
  frontend tests, and the Vite production build.
- Next: implement platform-controlled Organisation Administrator membership
  assignment and persistence in Organisation Service.

### 2026-07-30 — Platform-created organisation vertical slice

- Replaced the immediate organisation-registration/review milestone with the
  user's narrower internship workflow: a global `PLATFORM_ADMIN` directly
  creates an active hospital, clinic, or private practice.
- Added Organisation Service Flyway migrations for the organisation aggregate,
  append-only audit events, and retryable outbox events. Hibernate validates
  the schema and tests use the isolated `organisation_test` schema.
- Added validated create, paginated list, and read APIs at
  `/api/v1/platform/organisations`, with safe Problem Details, duplicate-name
  protection, request IDs, no-store responses, and OpenAPI/Swagger examples.
- Added Organisation Service JWT validation against Auth issuer, audience,
  access-token claims, and global roles. Non-platform users are denied.
- Added explicit double-submit CSRF enforcement for unsafe
  cookie-authenticated requests in Organisation and Auth. This closes the
  Resource Server bearer exemption for Sahha's cookie-carried bearer token.
- Added Gateway routing and coarse `PLATFORM_ADMIN` enforcement for the
  organisation APIs.
- Added a manual Swagger guide and updated the durable project context.
- Verification passed: Organisation Service 14 tests, Gateway 17 tests, and
  Auth Service 112 tests, with no failures, errors, or skips.
- Deferred public organisation applications, regulatory-document submission,
  licence authenticity checks, and approve/reject processing.
- Next: connect the Platform Administrator organisations screen to the real
  create/list/read Organisation Service APIs.

### 2026-07-30 — Organisation approval and staff-ownership clarification

- Confirmed that an organisation registration is submitted for platform
  review; the `PLATFORM_ADMIN` is the only role that approves or rejects it.
- Confirmed that approval activates the designated Organisation
  Administrator, who then manages departments, doctors, receptionists, and
  other staff only within that approved organisation.
- Kept platform administration separate from organisation membership and from
  clinical access.
- No implementation code changed.
- This earlier proposed workflow is superseded for the current internship
  slice by direct Platform Administrator creation; it remains historical
  context for the deferred production review workflow.

### 2026-07-30 — Session-first restoration and cross-tab refresh coordination

- Added protected `GET /api/v1/auth/session`, which returns safe metadata from
  the already validated access cookie without setting authentication cookies,
  changing `UserSession`, or inserting/consuming a refresh-token row.
- Changed React startup restoration to call the non-rotating endpoint first.
  `/refresh` is now used only after access rejection or inside the 30-second
  access-renewal window.
- Added the browser-wide `sahha-auth-refresh-v1` Web Lock. A waiting tab
  rechecks `/session` after acquiring the lock and skips refresh when another
  tab already replaced the shared cookies.
- Added configurable, hourly, bounded refresh-token-family cleanup with a
  default seven-day retention after absolute session expiry. Audit-linked
  `UserSession` rows remain; only expired token lineage is removed.
- Added Flyway `V6__index_session_retention.sql` and applied migration version
  6 to both Auth development and test databases.
- Corrected the ignored frontend local API base URL from Organisation port
  `8082` to Gateway port `8080`.
- Verification passed: Auth 112 tests; full 13-project backend reactor 138
  tests; frontend 4 files/16 tests, typecheck, and production build. The
  packaged Auth application also started successfully against migration
  version 6 on an isolated local port. No test failures, errors, or skips were
  reported.
- Next: model organisations, departments, invitations, memberships,
  organisation roles, and the active-organisation selection contract in
  Organisation Service.

### 2026-07-30 — Local Auth development-account reset

- Removed all three local development accounts from `sahha_auth` in one
  PostgreSQL transaction after confirming that none had an active
  `PLATFORM_ADMIN` assignment.
- Removed four dependent verification tokens; no database sessions, refresh
  tokens, security events, or pending outbox events existed.
- Preserved the seeded `PLATFORM_ADMIN` role definition, the complete Flyway
  schema/migration history, and all application code.
- Confirmed zero remaining `user_account`, `verification_token`,
  `user_session`, and `refresh_token` rows and zero
  `sahha:auth:session:v1:*` Memurai keys.
- Next: model organisations, departments, invitations, memberships,
  organisation roles, and the active-organisation selection contract in
  Organisation Service.

### 2026-07-29 — Auth Service completion before Organisation

- Completed IP-aware throttling for login, registration, email
  verification/reset requests and confirmations, and refresh. Redis keys
  contain only a SHA-256 client-address hash; an in-process fallback remains
  available during Redis outages, and excessive requests receive safe
  `429` Problem Details with `Retry-After`.
- Added a trusted `X-Sahha-Client-IP` hop from Gateway after stripping any
  client-supplied value, so Auth limits the real edge client rather than the
  Gateway instance.
- Added authenticated active-session listing with safe device metadata,
  owned-session revocation, current-password-protected password change, and
  immediate all-device revocation after a credential change.
- Added `PLATFORM_ADMIN`-protected suspension, reactivation, and disablement
  hooks. Auth rechecks the persisted role, denies self-targeting, advances
  credential state, and revokes target sessions for suspension/disablement.
- Added Flyway `V5__create_security_events_and_auth_outbox.sql`, append-only
  `SecurityEvent`, same-transaction `AuthOutboxEvent`, secret-free mapping,
  and a conditional Kafka publisher that marks delivery only after
  acknowledgement and schedules bounded retries on failure.
- Expanded Swagger from 10 to 14 operations and added integration coverage for
  ownership denial, password/session invalidation, persisted platform-role
  enforcement, append-only database protection, secret-free outbox payloads,
  Kafka acknowledgement/retry behavior, and hashed rate-limit keys.
- Applied migration version 5 to `sahha_auth` and `sahha_auth_test`; a temporary
  local-profile startup reached Auth health `UP` and was then stopped.
- Verification passed: Auth 110 tests, Gateway 16 tests, and the complete
  13-project reactor 136 tests, with no failures, errors, or skips.
- Auth-owned internship work is complete. Active-organisation selection
  remains intentionally deferred until Organisation Service can authoritatively
  validate memberships.
- Next: model organisations, departments, invitations, memberships,
  organisation roles, and the active-organisation selection contract in
  Organisation Service.

### 2026-07-29 — React registration and Gateway authentication

- Added a hybrid frontend mode: Auth uses real Gateway APIs at
  `http://localhost:8080/api/v1` while unfinished patient/organisation/
  clinical data services continue using their mock implementations.
- Replaced the production login role selector with server-derived routing.
  Signed `PLATFORM_ADMIN` metadata opens the platform workspace; other current
  accounts open the patient workspace until Organisation Service supplies
  validated organisation memberships and roles.
- Added React Hook Form and Zod login/registration validation, a real patient
  registration page, accepted-registration guidance, and the `/verify-email`
  route used by Auth's Brevo email link. The single-use token is removed from
  the browser address bar before confirmation.
- Added automatic Gateway CSRF bootstrap/header attachment, credentialed
  requests, stale-CSRF retry, HttpOnly-cookie session handling, deduplicated
  startup refresh, access-expiry renewal, logout cleanup, and safe
  Problem-Details/network errors.
- Added a minimal session-storage, non-authoritative UI identity projection
  for display only
  because Auth's session response currently exposes IDs/expiry/roles but not
  the user's profile. It never stores access or refresh credentials and never
  grants backend authority.
- Added 6 Auth REST-adapter tests and 3 authentication-page tests. The complete
  frontend verification passes 4 files/14 tests, TypeScript typecheck, the
  production build, and 11 responsive browser checks including registration
  at 375 px without horizontal overflow.
- Patched PostCSS through an override and moved React Router to the latest
  stable `7.18.2`. npm's remaining advisory chain is specific to React Server
  Components action handling, which this client-only `BrowserRouter` SPA does
  not enable.
- Added `docs/FRONTEND_AUTH_GUIDE.md` and a reusable
  `npm run smoke:auth` browser check. The ignored `frontend/.env.local`
  enables real Auth locally without disabling domain mocks.
- Next: model the Organisation Service domain and active-organisation
  selection contract.

### 2026-07-29 — Gateway Auth routing and RS256 edge validation

- Added explicit Eureka load-balanced routes for `/api/v1/auth/**` and Auth's
  public `/.well-known/jwks.json`; all other unknown routes remain denied.
- Added cookie-only edge authentication using Auth's RS256 JWKS, issuer,
  audience, access-token type, UUID subject/session, credential version, and
  global-role validation. Public Auth operations ignore stale access cookies
  so login, refresh, and recovery remain reachable.
- Added canonical request IDs, removal of untrusted identity and forwarding
  headers, credentialed frontend CORS, safe Problem Details for `401`/`403`,
  and baseline browser security headers.
- Replaced the Gateway downstream client with a no-cookie-store JDK client
  after live verification exposed cross-request cookie retention. Independent
  browser sessions now keep separate Auth CSRF and session cookies.
- Added 16 Gateway tests covering the JWT decoder with real RSA keys and a
  local JWKS server, claim and role rules, routing through service discovery,
  CORS, safe failures, header sanitisation, cookie forwarding, and cookie
  isolation.
- Added `docs/GATEWAY_AUTH_GUIDE.md` and linked it from the repository README
  and Auth Swagger guide so the local start order, browser cookie/CSRF flow,
  configuration, boundaries, and verification commands stay reproducible.
- Full verification passed all 125 tests across the 13 Maven projects with no
  failures, errors, or skips. Memurai returned `PONG`, zero Auth session keys
  remained, and the source credential-pattern scan was clean.
- A real Eureka/Auth/Gateway smoke test proved health, discovery routing,
  public-key exposure without a private component, independent CSRF cookies,
  Auth login reachability, protected-route rejection, and a single canonical
  response request ID. All temporary smoke-test processes were stopped.
- Next: model the Organisation Service domain and active-organisation
  selection contract.

### 2026-07-29 — CSRF response/header contract correction

- Reproduced Swagger's `403` against the running Auth service and proved that
  Spring's 96-character masked request attribute differed from the raw
  36-character `XSRF-TOKEN` cookie value expected in the header flow.
- Changed `GET /api/v1/auth/csrf` to expose the raw token from Spring's
  request-bound `DeferredCsrfToken`, avoiding a second token generation and
  duplicate `Set-Cookie` headers.
- Strengthened the browser-session integration test so it asserts the JSON
  token equals the single cookie value and then uses the JSON token in the
  following protected POST.
- Focused browser/OpenAPI verification passed 8 tests; the complete Auth suite
  passed 99 tests with no failures, errors, or skips.
- Full reactor verification passed all 110 tests across the 13 Maven projects
  with no failures, errors, or skips.
- A corrected local-profile instance on port `18081` issued exactly one cookie,
  returned a matching JSON token, and accepted that response token through the
  CSRF layer; the synthetic unknown login then reached its expected `401`.
- Next remains: route Auth through API Gateway and validate its access cookie
  using Auth's public JWKS.

### 2026-07-28 — Auth secure browser-session HTTP

- Added RS256 access-token signing, public-only JWKS publication, issuer,
  audience, expiry, token-type, session ID, credential-version, and
  database-backed global-role claims.
- Added Redis/PostgreSQL-bound JWT validation so logout, replay compromise,
  credential changes, and session expiry invalidate access decisions.
- Added scoped HttpOnly access, refresh, and device cookies with production
  `Secure` defaults and an explicit local HTTP override.
- Added SPA CSRF issuance and rotation plus header enforcement on every
  state-changing account/session operation.
- Added login, refresh, current logout, and global logout HTTP contracts; token
  values never appear in response bodies or Problem Details.
- Extended OpenAPI to all ten account/session operations and documented both
  cookie authentication and CSRF-header requirements; JWKS remains hidden from
  Swagger but publicly reachable for validators.
- Replaced Docker-dependent Redis integration tests with native Memurai
  verification and an unused-port outage test that does not stop the service.
- Verified Memurai `PONG`, 256 MB `maxmemory`, `allkeys-lru`, and empty Sahha
  session-key cleanup after testing.
- Full verification: 99 Auth tests and 110 tests across all 13 Maven reactor
  projects passed with no failures, errors, or skips.
- Live local smoke test: Auth health was `UP`, JWKS exposed one RSA public key
  with no private component, and CSRF issuance returned HTTP `200` with the
  `XSRF-TOKEN` cookie.
- Next: route Auth through API Gateway and validate its access cookie using the
  Auth JWKS.

### 2026-07-27 — Auth Redis session cache

- Added Spring Data Redis with environment-backed local settings and disabled
  Redis health coupling because PostgreSQL remains the session authority.
- Added a minimal versioned JSON session projection containing no refresh
  token, email, phone, IP address, device name, or user-agent data.
- Added cache-aside loading, after-commit writes, at-most-30-second active
  entries, and revocation tombstones retained until absolute session expiry.
- Added an atomic Lua write guard so an older active cache write cannot
  overwrite a newer revocation decision.
- Integrated cache synchronisation with login, refresh rotation, replay
  compromise, expiry, current/global logout, and password-reset revocation.
- Proved that malformed, missing, cleared, and unavailable Redis state falls
  back to PostgreSQL without losing authoritative session or token state.
- Added Docker Desktop and WSL2 local Redis instructions in
  `docs/LOCAL_REDIS.md`; no persistent Sahha Redis container was created
  automatically.
- Complete Auth verification: 86 tests passed with no failures, errors, or
  skips.
- Clean full backend reactor: all 13 projects succeeded; 97 tests passed with
  no failures, errors, or skips.
- Live fallback smoke test: Auth health returned HTTP `200` while local Redis
  port `6379` had no listener.
- Next: implement the Auth login, refresh, and logout HTTP contracts with
  short-lived JWT access tokens, secure HttpOnly cookies, and CSRF protection.

### 2026-07-27 — Auth OpenAPI and Swagger UI

- Added Springdoc OpenAPI `3.0.3`, the Spring Boot 4 compatible line, to Auth.
- Added Auth API title/version metadata, synthetic request examples, endpoint
  summaries, operation IDs, success responses, and safe Problem Details
  contracts.
- Exposed `/v3/api-docs`, `/swagger-ui.html`, and Swagger UI assets through the
  Auth security filter without changing protection for other routes.
- Added `AUTH_OPENAPI_ENABLED` so both documentation surfaces can be disabled
  together outside the internship development environment.
- Added integration tests proving the OpenAPI JSON documents exactly the five
  implemented HTTP operations and the unauthenticated Swagger page is
  reachable.
- Added `docs/AUTH_SWAGGER_GUIDE.md` with startup, happy-path, denial-path,
  email-token, and automated-test instructions.
- Live local verification: health, OpenAPI JSON, and Swagger UI each returned
  HTTP `200`; the document contained exactly five paths.
- Complete Auth verification: 70 tests passed with no failures, errors, or
  skips.
- Clean full backend reactor: all 13 projects succeeded; 81 tests passed with
  no failures, errors, or skips.
- No login, refresh, logout, or session-management HTTP contract is claimed;
  those remain later milestones.
- Next: implement the minimal Redis session projection with bounded TTL,
  version-aware writes, revocation tombstones, and PostgreSQL fallback.

### 2026-07-27 — Auth session and refresh-rotation core

- Added configurable session idle and absolute lifetimes, defaulting to seven
  and 30 days while preventing idle lifetime from exceeding absolute lifetime.
- Added `usersessionservice` for credential-backed device-session creation,
  current-device logout, global logout, and security-change revocation.
- Added `refreshtokenservice` for 256-bit refresh issuance, SHA-256 hash-only
  persistence, atomic parent/replacement rotation, family revocation, and
  generic presented-token lookup.
- Kept raw refresh values only in `@JsonIgnore`, restricted-`toString`
  in-memory issuance results; hashes, device identifiers, and network metadata
  remain excluded from API serialization and string output.
- Added version-4-compatible pessimistic family queries without changing the
  existing Flyway schema.
- Added replay handling that commits `COMPROMISED` session state and revokes
  the replacement token before returning a generic invalid-token failure.
- Connected password reset to immediate revocation of all active session
  families after the credential version advances.
- Added nine PostgreSQL integration tests covering initial issuance,
  unknown/unverified denial, lineage, replay, two-thread concurrent refresh,
  device isolation, global logout, password-reset revocation, and idle expiry.
- Focused session integration: nine tests passed.
- Complete Auth verification: 68 tests passed with no failures, errors, or
  skips.
- Clean full backend reactor: all 13 projects succeeded; 79 tests passed with
  no failures, errors, or skips.
- No login, refresh, or logout HTTP endpoint, JWT, cookie, CSRF, gateway, or
  Redis behavior was claimed in this milestone; those remain later layers.
- Next: implement the minimal Redis session projection with bounded TTL,
  version-aware writes, revocation tombstones, and PostgreSQL fallback.

### 2026-07-26 — Brevo SMTP local configuration and live submission

- Enabled Auth mail in the gitignored `.env.mail.local` with the supplied Brevo
  SMTP server, port, login, SMTP key, sender name, and verified sender address.
- Confirmed `.env.mail.local` remains excluded by `.gitignore`; no SMTP secret
  was added to source-controlled application configuration or documentation.
- Rebuilt the current Auth executable JAR successfully and started it with its
  real `local` profile against the owned PostgreSQL database.
- Confirmed `GET /actuator/health` returned `200 OK`. Eureka was not running,
  so Auth logged non-blocking discovery-registration warnings during this
  isolated test.
- Submitted one synthetic registration for the configured recipient through
  `POST /api/v1/auth/registrations`; it returned `202 Accepted` with request ID
  `brevo-smoke-20260726`.
- Observed the asynchronous delivery window through the configured SMTP
  timeouts and found no authentication, preparation, send, or dispatch failure;
  the user then confirmed that the verification email reached the intended
  inbox.
- Re-ran `.\mvnw.cmd -pl auth-service test`: all 59 Auth tests passed with no
  failures, errors, or skips.
- The supplied SMTP key appeared in conversation history and should be revoked
  after this smoke test; its replacement must be written directly to the
  ignored local file rather than sent through chat.
- Next: implement transactional login/session issuance and refresh-token
  rotation/reuse detection.

### 2026-07-26 — Auth public account HTTP and Brevo SMTP milestone

- Reorganised Auth services into `useraccountservice`,
  `verificationtokenservice`, and `emailservice`; tests now mirror those
  responsibility packages.
- Added validated endpoints for registration, email verification, verification
  resend, password-reset request, and password-reset confirmation under
  `/api/v1/auth`.
- Added request IDs and safe `application/problem+json` responses without
  echoing passwords, email addresses, or presented tokens.
- Added generic `202 Accepted` responses for enumeration-sensitive email
  operations and two-minute configurable verification/reset request cooldowns.
- Added Spring Mail, provider-independent email delivery, asynchronous
  dispatch, escaped Sahha HTML and plain-text templates, and Brevo SMTP
  configuration.
- Added fail-fast credential validation when mail is enabled, a
  source-controlled `.env.mail.example`, and an ignored `.env.mail.local`
  configured with the user's sender address but no SMTP secret.
- Verified 59 Auth tests and 70 complete-reactor tests with no failures,
  errors, or skips.
- Started Auth with its real local profile and verified that an unknown-email
  password-reset request returns generic `202 Accepted`, preserves its request
  ID, and creates no development data.
- Confirmed both local environment files are ignored, the administrator
  password is absent from repository files, and port `8081` is released.
- Live Brevo inbox delivery is pending the user's SMTP login/key and sender
  verification.
- Next: complete the real Brevo inbox smoke test, then implement login/session
  issuance and refresh-token rotation/reuse detection.

### 2026-07-26 — Auth verification-token and credential-security foundation

- Added `V4__create_verification_tokens.sql` with purpose, expiry, single-use,
  replacement/revocation, lifecycle checks, indexes, and one-active-token per
  user and purpose.
- Added `VerificationToken`, its purpose model and locking repository, secure
  256-bit token generation, SHA-256 hashing, configurable BCrypt, and a
  bounded password policy.
- Added transactional registration, email-verification, resend,
  password-reset issuance/consumption, and credential-authentication services.
- Added controlled `UserAccount` methods for verification, password changes,
  successful/failed logins, timed lock release, suspension, and disablement.
- Ensured raw verification/reset tokens are neither persisted nor included in
  JSON or string output, and malformed/unknown tokens return one generic
  service error.
- Applied Flyway version 4 incrementally to `sahha_auth`; confirmed all six
  Auth domain tables are owned by `sahha_auth_app`, with no development users,
  assignments, sessions, refresh tokens, or verification tokens.
- Verified 44 Auth tests and 55 complete-reactor tests with no failures,
  errors, or skips.
- Verified the PostgreSQL administrator password remains absent from repository
  files, `.env.database.local` remains ignored, and the temporary Auth process
  released port `8081`.
- Next: add the validated, enumeration-safe public HTTP contracts for
  registration, email verification, and password reset.

### 2026-07-26 — Auth session and refresh-token persistence foundation

- Added `V3__create_user_sessions_and_refresh_tokens.sql`.
- Added `user_session` with per-device/token-family identity, activity and
  idle/absolute expiry, active-organisation snapshot, credential-version
  snapshot, revocation/compromise state, audit metadata, indexes, and
  optimistic locking.
- Added `refresh_token` with lowercase SHA-256 hash-only persistence,
  same-user/same-session composite foreign keys, parent/replacement lineage,
  one-child/one-parent constraints, global hash uniqueness, one active token
  per session, expiry/revocation checks, and optimistic locking.
- Added `SessionStatus`, `UserSession`, `RefreshToken`,
  `UserSessionRepository`, and `RefreshTokenRepository` using the established
  Lombok no-setter/protected-constructor/safe-string convention.
- Added explicit session activity, revocation, compromise, expiration, token
  issuance, rotation consumption, replacement linking, revocation, and
  active-state behavior.
- Added pessimistic-lock session/token repository queries for the later
  transactional rotation service.
- Added migration, multiple-device, lifecycle, expiry, revocation, unique
  hash, single-active-token, rotation-lineage, cross-user, cross-family,
  JSON-exclusion, safe-string, and hash-format tests.
- Applied Flyway version 3 incrementally to `sahha_auth`; confirmed all five
  Auth domain tables are owned by `sahha_auth_app`, with zero development
  users, assignments, sessions, and tokens.
- Verified 27 Auth tests and 38 complete-reactor tests with no failures,
  errors, or skips.
- Verified the PostgreSQL administrator password remains absent from repository
  files and `.env.database.local` remains ignored.
- Next: add verification-token persistence and credential/account security
  with `V4__create_verification_tokens.sql`.

### 2026-07-26 — Platform-role entity Lombok refactor

- Replaced manual getters and protected constructors in `PlatformRole` and
  `UserPlatformRole` with Lombok `@Getter` and
  `@NoArgsConstructor(access = PROTECTED)`.
- Replaced the manual assignment string output with explicitly included
  Lombok `@ToString` fields.
- Limited `PlatformRole` string output to ID and role code.
- Limited `UserPlatformRole` string output to ID and active state so logging
  does not traverse lazy user/role relationships or expose user information.
- Preserved `@JsonIgnore` on all three Lombok-generated relationship getters.
- Kept setters absent and retained explicit assignment/deactivation behavior.
- Added coverage for the safe string boundaries and relationship getter
  annotations; all 13 Auth tests pass.
- Next remains: add `UserSession` and refresh-token persistence in
  `V3__create_user_sessions_and_refresh_tokens.sql`.

### 2026-07-26 — UserAccount Lombok boilerplate refactor

- Replaced manual `UserAccount` getters, the protected no-argument constructor,
  and `toString()` with Lombok `@Getter`,
  `@NoArgsConstructor(access = PROTECTED)`, and an explicitly included
  `@ToString`.
- Kept setters absent so future credential, lock, verification, and status
  changes remain controlled by domain methods.
- Preserved `@JsonIgnore` on the Lombok-generated password-hash getter.
- Limited string output to account ID and status; email and password hash are
  excluded and covered by a focused security test.
- Verified all 12 Auth tests and the additional focused security-test rerun.
- Next remains: add `UserSession` and refresh-token persistence in
  `V3__create_user_sessions_and_refresh_tokens.sql`.

### 2026-07-26 — Auth platform-role persistence foundation

- Added `V2__create_platform_roles.sql` with global role and user-role
  assignment tables, foreign keys, lifecycle checks, uniqueness, indexes, and
  optimistic-lock versions.
- Seeded the deterministic immutable `PLATFORM_ADMIN` reference role; no
  organisation-scoped role is present in Auth.
- Added `PlatformRole`, `PlatformRoleCode`, `UserPlatformRole`, and their
  Spring Data repositories.
- Added integration coverage for clean migration, the seed boundary,
  assignment/deactivation, duplicate assignment rejection, and lifecycle
  consistency.
- Applied Flyway version 2 to `sahha_auth`, confirmed all Auth tables are owned
  by `sahha_auth_app`, and confirmed the development database has no users or
  assignments.
- Verified 12 Auth tests and 23 complete-reactor tests with no failures,
  errors, or skips.
- Verified the PostgreSQL administrator password is absent from repository
  files and `.env.database.local` remains ignored.
- Next: add `UserSession` and refresh-token persistence in
  `V3__create_user_sessions_and_refresh_tokens.sql`.

### 2026-07-25 — Auth user-account persistence foundation

- Created restricted local `sahha_auth_test` database credentials after
  confirming Docker/Testcontainers were unavailable.
- Connected Auth local and test profiles to their owned databases through the
  gitignored environment file.
- Enabled Flyway validation, Hibernate schema validation, UTC JDBC timestamps,
  and disabled Open EntityManager in View.
- Added `V1__create_user_accounts.sql` with UUID identity, normalized-email
  uniqueness, account status, verification, lock, login, credential-version,
  timestamp, optimistic-lock, check-constraint, and index support.
- Added `UserAccount`, `AccountStatus`, `UserAccountRepository`, and
  `EmailNormalizer`.
- Added a database guard that refuses to clean anything except
  `sahha_auth_test`.
- Added migration, repository, database-constraint, email-normalization, and
  password-hash exposure tests.
- Applied migration version 1 successfully to empty development and test
  schemas and confirmed both remain free of account data.
- Verified eight Auth tests and 19 complete-reactor tests with no failures or
  errors.
- Smoke-started Auth successfully using the real local PostgreSQL profile.
- Next: add platform-role persistence, seed `PLATFORM_ADMIN`, and verify global
  role assignment constraints.

### 2026-07-25 — Auth session and Redis implementation plan

- Defined the final Auth/Organisation/Patient ownership boundary.
- Defined `UserSession` as the persistent refresh-token family aggregate.
- Defined account, platform-role, refresh-token, verification-token,
  security-event, and outbox responsibilities.
- Defined five ordered Auth Flyway migrations.
- Defined a minimal Redis session projection, bounded TTL, cache-aside loading,
  version checks, revocation tombstones, and PostgreSQL fallback.
- Defined registration, login, rotation, reuse compromise, per-device logout,
  global logout, password-reset, and account-suspension workflows.
- Defined the API order and unit, PostgreSQL, Redis, and security test gates.
- Added `docs/AUTH_IMPLEMENTATION_PLAN.md`.
- Next: connect Auth Service to `sahha_auth` and add the first Flyway migration
  and PostgreSQL integration test.

### 2026-07-25 — Local PostgreSQL database foundation

- Detected PostgreSQL `18.1` running on `localhost:5432`.
- Created nine service-owned databases and nine independently credentialed
  restricted login roles.
- Revoked public access to every service database.
- Verified every service role can connect to its own database.
- Verified every service role is denied when connecting to another service's
  database.
- Verified all service roles lack superuser, database creation, role creation,
  and replication privileges.
- Stored generated service connection settings in the gitignored
  `.env.database.local`; no administrator credential was persisted.
- Next: wire Auth Service to `sahha_auth` with Flyway and a PostgreSQL
  integration test.

### 2026-07-25 — Runnable microservice foundation and IntelliJ integration

- Added Config Server plus Organisation, Scheduling, Clinical, Communication,
  Notification, File, and Audit as real Spring Boot Maven modules.
- Expanded the root reactor from four to 12 executable applications.
- Added the agreed layered production, migration, and test package structure
  to every new domain service.
- Assigned non-conflicting local ports, Eureka client configuration, and
  Actuator health/info exposure.
- Added temporary database-free `local` startup profiles for the empty Auth
  and Patient scaffolds.
- Corrected IntelliJ to import the root Maven reactor and removed the stale
  generated Auth run entry that duplicated the canonical shared entry.
- Added 12 individual shared Spring Boot run configurations plus
  `Sahha - Infrastructure` and `Sahha - All Services`.
- Verified 12 context tests, 12 executable JAR packages, and successful startup
  of all 12 applications.
- Next: rebrand the migrated frontend and enforce a clear V1 route/feature
  boundary.

### 2026-07-25 — Current microservice package scaffolds

- Documented the standard domain-service, gateway, discovery, resource, and
  test package structures.
- Added 55 tracked `.gitkeep` placeholders across the four current services.
- Added request/response DTO separation and explicit security, client, event,
  and outbox boundaries to Auth and Patient.
- Added edge-specific config, filters, routing, security, and exception
  boundaries to Gateway.
- Kept Discovery infrastructure-only.
- Removed the empty misspelled Auth `sevice` directory after creating the
  correct tracked `service` directory.
- Verified the Maven reactor: four suites and four tests passed with no
  failures or errors.
- Next: rebrand the migrated frontend and enforce a clear V1 route/feature
  boundary.

### 2026-07-25 — Phase 1 repository baseline and frontend migration

- Initialised the Sahha Git repository on `main`.
- Added root ignore, attributes, editor, README, Maven parent/aggregator, and
  Maven Wrapper files.
- Flattened Discovery, Gateway, Auth, and Patient module paths.
- Migrated 49 approved frontend files into `frontend` and excluded generated
  and repository artifacts.
- Enabled and configured the Eureka discovery server.
- Added temporary external-service-free context-test configuration for the
  empty Auth and Patient scaffolds.
- Verified the backend reactor, frontend types, component tests, production
  build, and prepared browser checks.
- Next: rebrand the migrated frontend and enforce a clear V1 route/feature
  boundary.

### 2026-07-25 — Initial planning baseline

- Added durable Sahha project context.
- Added the phased internship implementation plan.
- Added repository guidance requiring plan maintenance.
- Recorded the current backend and frontend baselines.
- Confirmed that no application code was generated or modified.
- Next: begin Phase 1 with repository normalisation and controlled frontend
  migration when implementation is authorised.
