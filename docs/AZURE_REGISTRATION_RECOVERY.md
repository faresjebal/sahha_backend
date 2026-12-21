# Public registration and verification-email recovery

The user-run VM installer has now succeeded. The private local receipt
`infrastructure/.state/cloud-mail/mail-2026-11-05T01-26-25-110Z.json` records
`MAIL_INSTALLED_AUTH_READY`, verified SMTP TLS/login, previously absent cloud
mail configuration, and an Auth-only restart with readiness passing. The normal
verification-resend request was accepted. An independent public CSRF probe
returned HTTP 200 at 2026-11-05T01:27:33.012Z. Actual inbox delivery is not proven
by that receipt, which was written before the interactive resend.

The subsequent patient account-link error is a separate onboarding issue. A
new verified identity can have no clinic record. The frontend fix is published
on `feature/organisation-service` as commit
`7c37fc92044a214820f09cda0807caaed51dcd50`; manual Azure activation remains
pending. See `PATIENT_ACCOUNT_ONBOARDING.md` for the precise response handling
and the clinic-issued details required for explicit linking.

2026-11-05: the public frontend renders and the deployed Auth service accepts a
synthetic registration (HTTP 202). An invalid empty registration returns the
expected HTTP 400; repeated CSRF requests return HTTP 200. The user's earlier
503 has not been reproduced and its cause is not yet established. Acceptance
does not prove delivery of an email or a usable verified account.

The prior cloud setup did not provision SMTP. The existing local
`.env.mail.local` contains populated Brevo SMTP settings. Their values were not
printed. SSH from the agent session is denied before authentication, so the
following operator must run in the user's normal Windows PowerShell.

```powershell
node "C:\Users\LENOVO\Desktop\sahha\scripts\sahha-cloud-mail.mjs" install
```

The operator reads local mail settings without evaluating shell code. It sends
them through encrypted SSH stdin to the fixed VM, with strict existing host-key
verification. No secrets enter command arguments, source repositories, captures
or output. Before changing files it validates the VM, private runtime ownership,
existing service credentials, known operator source hashes, SMTP TLS and SMTP
authentication. SMTP preflight itself sends no email.

Install preserves Auth's database, Redis, Kafka and RSA signing values. It adds
only twelve reviewed mail properties to Auth's root-owned mode-600 runtime,
uses the public HTTPS verification origin, and updates the three matching
operator companions. Unit files, release-helper pins, other services' runtime
credentials and existing accounts remain unchanged. Auth alone restarts. Failed
writes or readiness checks trigger restoration of prior files and an Auth
readiness check; failed recovery explicitly forbids a blind retry.

Later runtime `check`, `init` and `verify` retain and validate the same canonical
mail properties only for Auth. Extra mail fields, partial settings, duplicate
keys, insecure transport, placeholder values and Spring-expression injection
are refused. This keeps the existing release boundary and provisioning checks
usable after enabling SMTP.

After `MAIL_INSTALLED_AUTH_READY`, the interactive operator asks for the email
used for the pending account. It obtains fresh CSRF state and makes one normal
public verification-resend request. Enter the address locally; do not put SMTP
keys, passwords or verification tokens in chat. An already-created account
should use resend: repeating registration with the same address does not
necessarily produce another email. To resend separately:

```powershell
node "C:\Users\LENOVO\Desktop\sahha\scripts\sahha-cloud-mail.mjs" resend
```

The last checks are actual inbox/spam receipt, opening the verification link,
and signing in with the original password. SMTP login and HTTP 202 alone are
not delivery proof. If delivery fails after installation, inspect the safe
Auth email failure category and the provider's sender/delivery status before
repeating requests. Do not disable verification or mark user accounts verified
in the database.

Keep the VM running while sharing the application with recruiters and check
whether Azure auto-shutdown is enabled. Backend health, restart behavior and
the reported earlier 503 still need the user-run VM state report; no uptime
guarantee follows from the current probes.

Local validation: 96 Python checks completed with no failures/errors; one
Linux-root file-descriptor probe is skipped on Windows. Five Node checks pass,
including fresh-CSRF resend and no retry after failure. The actual local mail
file parses into the reviewed twelve properties without displaying values.
The VM installer and live SMTP check are confirmed by the user's successful
run and its receipt. The earlier HTTP 503 remains unexplained; no uptime
guarantee or verified inbox delivery is inferred from these checks.
