# Azure student demonstration: native VM deployment

Last updated: 2026-11-03

This is the user-approved, on-demand, synthetic-only demo on the existing Ubuntu
24.04 VM sahha-demo-vm in Spain Central. No Docker or additional Azure database
service is needed. This does not complete the outstanding application acceptance
gates or approve a production release.

Delivery order confirmed by the user: finish the native VM prerequisites first,
then build the full Azure DevOps Pipelines CI/CD workflow using the existing
GitHub source repositories. The initial database-helper upload is one-time host
preparation, not the regular application release process. The hosted pipeline
test/build has now passed and published one artifact; application activation is
pending. Completed one-time steps below are retained as records, not rerun tasks.

Current guided workflow (user instruction, 2026-10-17): provide batches of three
commands, describing what each command does, why it is needed and expected
output. This replaces the earlier one-command-at-a-time, flag-by-flag format.
Review batch results before proceeding with dependent configuration changes.

2026-10-18 delivery override for Kafka: the user explicitly requested the full
script in chat to paste directly into Ubuntu and finish Kafka before any further
SeaweedFS setup. Use the complete pasteable helper block for that handoff; the
three-command format remains the default for later guided batches.

## November 3: release boundary verified; first deployment handoff

Latest checkpoint: the user confirms the public HTTPS Sahha frontend opens
correctly. This verifies browser-visible UI publication; the earlier passing
retry is user-reported, and the actual final activation PASS/skipped task name
was not supplied. Initial login-page screenshots can be taken now. Authenticated
use cases, SMTP and final media are still pending.

Next three read-only commands verify real public API routing/session requirements
and the cloud account state before preparing demo login identities:

1. Local Windows PowerShell outside SSH, Auth CSRF route (expected HTTP 200):

~~~powershell
curl.exe --noproxy "*" --connect-timeout 5 --max-time 15 --fail --silent --show-error -H "Accept: application/json" -o NUL -w "Auth API: HTTP %{http_code}\n" "https://sahha-demo-fares.spaincentral.cloudapp.azure.com/api/v1/auth/csrf"
~~~

2. Local Windows PowerShell, protected route without cookies (expected HTTP 401):

~~~powershell
curl.exe --noproxy "*" --connect-timeout 5 --max-time 15 --silent --show-error -H "Accept: application/json" -o NUL -w "Protected API: HTTP %{http_code}\n" "https://sahha-demo-fares.spaincentral.cloudapp.azure.com/api/v1/organisations/memberships"
~~~

3. Ubuntu SSH, read only counts from Auth's own database (values not yet known):

~~~bash
sudo -H -u postgres env --chdir=/var/lib/postgresql psql -X -h /var/run/postgresql -p 5432 -d sahha_auth -v ON_ERROR_STOP=1 -P pager=off -c "SELECT (SELECT count(*) FROM public.user_account) AS accounts, (SELECT count(*) FROM public.user_platform_role ur JOIN public.platform_role r ON r.id=ur.role_id JOIN public.user_account u ON u.id=ur.user_id WHERE ur.active AND r.code='PLATFORM_ADMIN' AND u.status='ACTIVE') AS active_platform_admins;"
~~~

Return only the status/count outputs. These commands discard API bodies/cookies
and expose no passwords, token values or account identities. The explicit working
directory avoids the known sudo-to-service-user inherited-home permission issue.
Migrations create the role definition only; no default production login exists.
Existing local synthetic seed tools are tied to the isolated Windows cluster and
cookie namespace. Do not run them unchanged against cloud databases. A dedicated
cloud bootstrap must preserve existing accounts and keep source credentials
unchanged. Auth SMTP is still absent; registration/email delivery must not yet
be presented as verified cloud functionality.

Latest user report after the fix handoff: it passed, but an unnamed step says
Condition was not met / succeeded() / Skipping step due to condition evaluation.
Do not infer full activation from that text alone. The deployment YAML explicitly
has checkout: none (normal skipped Checkout) and download: none, then downloads
the current sahha-release artifact explicitly. Verify the real activation task
is green and its log says PASS: release active and twelve applications enabled.
Then open the public HTTPS homepage in the user's browser. A web-tool fetch was
inaccessible via that tool; public unavailability is not established.

Latest actual screenshot (21:53): buildId 2 / sahha-20261103.2 ran the VM job
(59s) and activation task (38s). Download passed. The helper verified root-owned
snapshot b2-2455b5189399, previous release none, then reported first-activation
recovery (services stopped and current pointer removed) and Managed application
failure reset failed (exit 1). The Azure pool permission gate is resolved.
No application readiness is established, and the snapshot is retained for retry.

The old helper reset all twelve units after stopping them, before any service
start. Systemd v255's ResetFailedUnit deliberately does not load units and can
reject an unloaded stopped/never-started unit. This is a supported explanation
for the observed phase/exit; raw native stderr was suppressed. Corrected the
helper to list loaded failed services, select only exact Sahha unit names and
skip reset when none match. It never resets global/unrelated state or ignores
real inventory/reset errors.

Apply the prepared correction in three actions:

1. Local Windows PowerShell outside SSH:

~~~powershell
scp.exe -i "C:\Users\LENOVO\Downloads\sahha-demo-vm_key.pem" "C:\Users\LENOVO\Desktop\sahha\scripts\azure_release.py" "azureuser@158.158.50.10:/home/azureuser/"
~~~

2. Ubuntu SSH:

~~~bash
sudo python3 -I /home/azureuser/azure_release.py install
~~~

Expect the native file-probe PASS and the new prior-helper-upgraded PASS followed
by the helper/policy/loaded-definitions PASS output. Upgrade accepts only the
exact earlier helper digest
476d87ac31e3e8989ee4d9b6753e2da20ed458dd5859ef55d87640c74891b4af,
or already-current bytes; unknown files remain preserved. Sudo policy/units and
private credentials are unchanged. An atomic readback failure restores old bytes.

3. After successful installation, return to
[the same run](https://dev.azure.com/sahha-demo-fares/sahha/_build/results?buildId=2&view=results)
and rerun only Activate tested release on Sahha demo (Rerun stage or Rerun failed
jobs on that failed stage). Preserve the successful hosted Build stage. This uses
the current run's existing artifact and retained verified snapshot. Send the next
activation output/first error; no manual service startup or full rebuild is needed.

Local validation: 39 release checks passed, one Linux-root probe skipped locally
and exercised by native installation. Regressions include empty/unrelated failure
inventory, unloaded first-start case, true host failures, known-version upgrade,
unknown-version preservation and upgrade readback recovery. Native upgrade and
the retried application startup are pending. Source reference:
[systemd v255 ResetFailedUnit behavior](https://github.com/systemd/systemd/blob/v255/src/core/dbus-manager.c#L803-L806).

Earlier actual screenshot (2026-11-03 21:47): sahha-20261103.2, buildId 2, pipeline
faresjebal.sahha_backend. Hosted test/build is green (Native Java 21/React job
9m 26s); activation/deployment is waiting. The open Permit access confirmation
targets agent pool environment-1-02573ce2-07b6-490e-abd3-c2b25927168b and explicitly
permits its use for waiting/future runs of this pipeline. This is the Environment
agent pool's Azure resource authorization gate; it does not establish a Linux
filesystem or sudo problem. Click Permit in this confirmation and let the same
run continue. No new build, broad permission change or agent restart is needed.
Actual authorization completion and VM activation are still unverified; send
the resulting activation status/log or the first actual task error.

Actual latest user output verifies azure_systemd.py install: all twelve
definitions passed native systemd-analyze verify and installed/retained.
azure_release.py install then passed the native directory-FD copy/checksum and
symlink/hard-link probes, isolated root helper/exact-argument sudo policy, and
loaded unit/settings/shared origin/HTTPS policy checks. Installation completed
without enabling/starting applications or copying/promoting a release. Keep it;
do not repeat these installers or add another inspection gate for unchanged files.

Earlier browser setup/run handoff (run is now queued as recorded above):

1. Open [Environments](https://dev.azure.com/sahha-demo-fares/sahha/_environments)
   > sahha-demo > Resources: sahha-demo-vm must show Online. If Offline, report
   that before queueing a deployment. For the same Environment, More actions
   (...) > Security > Pipeline permissions: restrict access and add only the
   existing Sahha frontend/backend pipeline (already used for the green build).
   Keep other resources/identities unchanged.

2. Environment > Approvals and checks > + > Branch control. Allowed branches:

~~~text
refs/heads/feature/organisation-service,refs/heads/main
~~~

   Leave Require branch protection unchecked for this explicitly selected demo
   branch, then Create/Save. This restricts permitted refs without asserting a
   GitHub branch policy exists. Retain any unrelated existing checks. Branch
   control is outside YAML, so changing a PR's YAML cannot remove this allowlist.

3. Open [Pipelines](https://dev.azure.com/sahha-demo-fares/sahha/_build), select
   the existing Sahha pipeline, then Run pipeline from its runs page. Select
   feature/organisation-service. Check Activate this tested release on the
   prepared demo VM (deployToDemo=true), then Run. Do not change the YAML default;
   future ordinary CI/PR runs retain false. This manual run includes hosted
   frontend/backend tests/build and the subsequent VM activation stage. If Azure
   requests Environment authorization, authorize only this existing pipeline.

Expect Test and build frontend and backend followed by Activate tested release
on Sahha demo. The first actual activation will create service-owned schemas
through migrations, enable/start managed applications and publish React through
the existing HTTPS site only if the helper's gates pass. Its code recovery does
not undo database migrations. Send run/stage results or the first failing step's
error; no manual JAR copying or systemctl application startup is needed.

The portal's current resource/permissions/checks and run are not yet observed.
The earlier green build alone is not application deployment success. SMTP and
live synthetic workflows remain separate acceptance work after activation.
References: [Environment pipeline permissions](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/environments?view=azure-devops#pipeline-permissions),
[Branch control](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/approvals?view=azure-devops#branch-control),
[Runtime parameters](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/runtime-parameters?view=azure-devops).

## Earlier November 3 HTTPS and release installation handoff (completed)

Actual user outputs verify the two HTTPS installer PASS lines: Nginx configuration
and certificate/key validated/reloaded, targeted root-owned renewal hook retained,
certbot.timer enabled/started. The public Windows HTTPS curl probe returned literal
sahha-acme-ready with standard hostname/CA verification. HTTPS publication is
complete. This is a connectivity probe; the application release is not active.

Next batch; stop and report any STOP/error before the next command:

1. Local Windows PowerShell outside SSH: upload all three reviewed helpers:

~~~powershell
scp.exe -i "C:\Users\LENOVO\Downloads\sahha-demo-vm_key.pem" "C:\Users\LENOVO\Desktop\sahha\scripts\azure_release.py" "C:\Users\LENOVO\Desktop\sahha\scripts\azure_systemd.py" "C:\Users\LENOVO\Desktop\sahha\scripts\azure_runtime_secrets.py" "azureuser@158.158.50.10:/home/azureuser/"
~~~

2. Ubuntu SSH: install the one recognised Gateway proxy-settings upgrade:

~~~bash
sudo python3 -I /home/azureuser/azure_systemd.py install
~~~

All twelve definitions must pass systemd-analyze verify and be installed/retained.
Only the exact legacy Gateway properties can be upgraded to
server.forward-headers-strategy=native; unknown settings stop before persistent
changes. This uses Nginx's overwritten forwarding headers for the client IP.
It does not enable/start application services or change private runtime settings.

3. Ubuntu SSH: install the root helper and narrow agent sudo rule:

~~~bash
sudo python3 -I /home/azureuser/azure_release.py install
~~~

Expect PASS for native Linux directory-FD copy/checksum/link rejection probes,
helper/sudo policy installed/retained and exact loaded application/HTTPS policy.
Installation does not activate a release. Send outputs of commands 2 and 3.
The helper refuses conflicting existing files, tests the anchored-argument sudo
policy with visudo (sudo >=1.9.10), validates the complete sudo configuration,
and removes only newly-created helper/policy files if installation fails.

The installed standalone /usr/bin/python3 -I script imports only standard-library
code. Its fixed parser accepts install/check or activate b<build-id>-<12 lowercase
commit digits>; the deployment account's sudo rule permits only the latter exact
argument expression. It has no arbitrary path, service, shell, dependency-install
or deletion option. Source helpers are not imported from the agent/home directory.

Activation locks the operation, verifies the sahha-release-v1 manifest, exact
twelve JARs plus nonempty production frontend, safe paths, permitted types,
SHA-256 and bounded file/count/total sizes. Held directory FDs and O_NOFOLLOW
protect the agent/root copy boundary; symlinks, hard-links, special files, foreign
ownership and unexpected tree entries are refused. Streams are hashed while
copying; final root-owned releases are independently reverified. Existing IDs
cannot be replaced by a different staged manifest. No source credentials or
staging contents are deleted by this boundary.

Only the pinned managed application units can stop/start/enable. Promotion switches
the relative current link, then waits for Discovery, Config, nine domains and
Gateway. Further checks require native-v1 configuration, eleven loopback Eureka
registrations, public-only RSA JWKS, the exact frontend index bytes via locally
connected HTTPS with normal hostname/SNI/CA verification, and API 401 without a
session. All services are enabled only after these checks. On failure it attempts
previous-code/pointer/boot-policy restoration; first activation instead removes
the pointer and stops the applications. Database migrations/data are not undone;
future upgrades need backward-compatible migrations or a separately reviewed
database recovery plan. This single-VM flow includes application downtime.

The proxy test uses actual existing packaged Gateway/Spring/Netty classes, Java
21 and a loopback HTTP server. It reproduces the framework strategy's unresolved
address (Gateway maps it to unavailable), then proves native Netty preserves a
numeric external IP while the filter removes forged client and forwarding headers.
The selected native setting needs no application-code change or artifact rebuild.
See [Spring Boot proxy strategies](https://docs.spring.io/spring-boot/how-to/webserver.html#howto.webserver.use-behind-a-proxy-server).

Local checks: python -W error scripts/test_azure_systemd.py (22 passed),
scripts/test_azure_release.py (33 passed, one Linux-root FD probe skipped locally),
scripts/test_gateway_forwarding.py (one actual JVM/Netty check passed).
Windows sandbox WSL enumeration was access-denied; no escalation or remote SSH
was attempted. Latest VM outputs above now verify native installation and the
previously skipped FD probes; application activation is still unverified.

After these results, check the Environment resource/pipeline access restrictions
and run the trusted branch manually with deployToDemo=true. Keep untrusted PR
jobs off the VM. SMTP and live role/use-case/restart/rollback verification remain
required before claiming the complete deployment or recording final media.
Definition filenames are pinned as absolute POSIX paths even when prepared on
Windows; a dedicated cross-platform check enforces that boundary.
References: [sudoers regular-expression policy](https://www.sudo.ws/docs/man/1.9.14/sudoers.man.pdf),
[Python directory-FD APIs](https://docs.python.org/3/library/os.html#files-and-directories),
[systemctl enable/start behavior](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html).

## November 2 resume after presentation work

Latest Windows result: Test-NetConnection to 158.158.50.10:37663 returned
TcpTestSucceeded=False and PingSucceeded=False, from Wi-Fi 2 with private source
192.168.1.5. The TCP connection failed from this source/path at the test time;
this does not prove restrictions from every network or identify the connector.
The subsequent local probe returned RMI response 4e on 127.0.0.1:37663. This
identifies Java RMI transport only; authenticated management access and network
policy from other sources are not established. Retain both results without
repeating the completed transport/reachability checks as a separate checkpoint.

Earlier metadata inventory supplied: /etc/sahha/services was an empty directory;
/opt/sahha/releases is an empty directory. Agent .agent, .credentials and .service
markers are all absent under /var/lib/sahha-deploy/agent. This establishes no
runtime/release files in those inspected directories and no registration markers
at that agent location. It does not establish that no DevOps project/environment
exists remotely. Retain this earlier inventory and the completed Windows TCP/
local RMI results. The later signing-key creation below changes the services
directory inventory; it is no longer empty. Do not repeat the earlier checks.

### Persistent Auth signing keys: VM creation and retention verified

The user supplied successful init and repeat-init outputs: created then retained,
RSA 3072 bits and ephemeral generation disabled. Both public-key SHA-256 values
are 348589624926358a5ed9df213e1f736fb79b137ff79789b5076ff0867bc61f93.
Independent stat confirms root:root 600 regular file
/etc/sahha/services/auth-signing.env. Retain this checkpoint; do not regenerate
keys or repeat the upload. Auth has not been started or wired to this file yet,
and application JWT/session behavior and reboot recovery remain unverified.

The supplied remote SHA-256 of /home/azureuser/azure_auth_keys.py matches the
local 8748-byte source:
51270f2166355f76b707ee3488c1776c50558125e65ffb610e28e3344615a75d.
The subsequent sudo python3 -I check returned PASS: named VM, root-only config
directories, existing OpenSSL, signing-key file absent. Retain this evidence;
do not repeat the upload or hash. This resolves the earlier missing-helper
obstruction, whose cause is not established. Earlier check/init attempts had
failed before running the helper and did not create keys.

The existing Auth configuration consumes a base64 unencrypted PKCS#8 RSA private
key and X.509 SubjectPublicKeyInfo public key. Use scripts/azure_auth_keys.py to
create those settings once in /etc/sahha/services/auth-signing.env, root:root
0600, with ephemeral generation explicitly disabled. Both parent directories
must already be root:root 0700. The helper checks the named VM and existing
OpenSSL, generates RSA-3072 keys and validates their consistency. It neither
installs packages nor starts services. This remains the protected signing-key
source. Future Auth setup receives derived private properties through systemd
LoadCredential, as described below; no other application receives the private key.

Existing valid keys are verified and retained. Existing invalid files cause a
stop, without replacement or rotation. Atomic creation cannot overwrite an
existing target, including a symlink. Private key bytes go to OpenSSL through
stdin and to the protected file, not command arguments or console output. The
displayed SHA-256 fingerprint covers only the public key.

Completed signing-key batch (record only, not a task to repeat): all commands
ran in Ubuntu SSH. Successful outputs are recorded above.

1. Create and read back the private settings. Existing valid keys are retained.

~~~bash
sudo python3 -I /home/azureuser/azure_auth_keys.py init
~~~

Expect PASS, created, 3072 bits, ephemeral keys disabled, root:root 600 metadata
and a public-key fingerprint. If the file was already valid, expect retained.

2. Repeat init once to verify preservation across separate helper processes.

~~~bash
sudo python3 -I /home/azureuser/azure_auth_keys.py init
~~~

Expect retained and exactly the same public-key fingerprint, with no rotation.

3. Independently inspect only the resulting file metadata.

~~~bash
sudo stat -c '%U:%G %a %F %n' /etc/sahha/services/auth-signing.env
~~~

The supplied output confirms root:root 600 and a regular file. Do not print the
private file. No application service was started or wired by these commands.

Local validation: python -B -m unittest discover -s scripts -p
test_azure_auth_keys.py -v passed 11 tests on November 2. They exercise key
containers/matching, malformed settings, preserved existing keys, atomic
no-overwrite behavior, path metadata guards, suppressed raw errors, and Java 21
key loading plus RSA signing/verification. Windows fixture metadata is mocked;
actual Linux ownership/modes remain subject to VM preflight/readback. Running
the CLI on Windows correctly stops before accessing VM paths. These tests do
not establish Auth startup, JWT session integration or a full backend build.

### Private runtime integration: metadata and identity preflight received

Existing source configuration supports the Auth Redis password, standard Spring
Redis overrides for Communication, and File S3 credentials. Existing DB settings,
eight application Kafka credentials and S3 bucket scope must be retained. Do not
copy Kafka admin credentials into application settings. The public Kafka CA is
currently under a root:kafka restricted path; runtime setup must provide public
trust material without granting access to broker secrets or disabling hostname
checks. Proposed separate Unix identities are sahha-{auth,organisation,patient,
scheduling,clinical,communication,notification,file,audit,gateway,discovery,config}.
Inventory them before creation or reuse; presence alone does not prove a safe
identity or correct group memberships.

The supplied output confirms root:redis 0640 /etc/redis/redis.conf;
root:seaweedfs 0750 /etc/seaweedfs, 0640 its s3.json; root:kafka 0750
/etc/kafka/tls, 0640 its public ca.crt. Preserve these daemon-specific settings.
All twelve proposed application accounts are MISSING. The loopback RMI probe
returned 4e on 37663. These checks are complete; the earlier failed Windows TCP
connection remains scoped to that tested source/path/time. No live secret values,
new account creation or application integration were established by this batch.
Public hostname and Azure DevOps organization/project inputs remain pending.

### Separate application system accounts: creation and readbacks verified

The user supplied all twelve Created lines and PASS. Every account has only its
matching primary group, home /nonexistent and shell /usr/sbin/nologin. All twelve
passwd --status results are L. Recorded UID:GID pairs:

| Service | UID:GID |
| --- | --- |
| auth | 994:985 |
| organisation | 993:984 |
| patient | 992:983 |
| scheduling | 988:982 |
| clinical | 987:981 |
| communication | 986:980 |
| notification | 985:979 |
| file | 984:978 |
| audit | 983:977 |
| gateway | 982:976 |
| discovery | 981:975 |
| config | 980:974 |

Retain this completed identity checkpoint. The creation script refuses existing
names and must not be rerun as a setup step. These are application identities,
separate from sahha-deploy and native daemon identities.

Use scripts/azure_service_users.sh for the named Ubuntu VM only. Its platform,
root and hostname guard runs before account operations; all user/group names
are checked before any creation. An existing name causes a stop for inspection.
No home directory, sudo rights, supplemental groups, daemon-group membership,
service unit or credential access is added. The /nonexistent home field avoids
creating the deferred /var/lib/sahha tree. This is one-time host preparation,
separate from the existing sahha-deploy pipeline identity.

Completed account batch (historical record, not a task to repeat):

1. Create the twelve accounts. This pasteable block is the checked-in script's
body; expect twelve Created lines and PASS.

~~~bash
sudo bash -eu <<'SH'
if [[ $(uname -s) != Linux || $(id -u) != 0 || $(hostname -s) != sahha-demo-vm ]]; then
    echo 'STOP: run with sudo on sahha-demo-vm only.' >&2
    exit 1
fi
services=(auth organisation patient scheduling clinical communication notification file audit gateway discovery config)
for service in "${services[@]}"; do
    account="sahha-$service"
    if getent passwd "$account" >/dev/null || getent group "$account" >/dev/null; then
        echo "STOP: account or group $account already exists; inspect before continuing." >&2
        exit 1
    fi
done
for service in "${services[@]}"; do
    account="sahha-$service"
    useradd --system --user-group --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin "$account"
    printf 'Created %s\n' "$account"
done
echo 'PASS: twelve service accounts created; review identities and password-lock status next.'
SH
~~~

2. Read back public account records and group memberships. Expect a distinct
non-root UID, a matching private primary group only, home /nonexistent and
shell /usr/sbin/nologin for every account. Numeric IDs are not predetermined.

~~~bash
for service in auth organisation patient scheduling clinical communication notification file audit gateway discovery config; do
    getent passwd "sahha-$service"
    id "sahha-$service"
done
~~~

3. Read password-lock status, not password hashes. Expect L for each account.

~~~bash
sudo bash -eu <<'SH'
for service in auth organisation patient scheduling clinical communication notification file audit gateway discovery config; do
    passwd --status "sahha-$service"
done
SH
~~~

Local Git Bash -n passed for the source script; its non-Linux execution guard
refused before account operations. Actual Linux creation, identity/group and
password-lock output was subsequently supplied and is recorded above.
If creation partly fails, inspect the resulting accounts before a recovery step;
do not remove identities or grant extra permissions automatically.

References: [Ubuntu useradd options](https://manpages.ubuntu.com/manpages/noble/man8/useradd.8.html)
and [Ubuntu passwd status](https://manpages.ubuntu.com/manpages/noble/man1/passwd.1.html).

### Private application dependency properties: VM creation/readback verified

The user supplied successful check/init outputs for all nine services. check
reported every target absent; init reported every target created. Every created
file passed the helper's root:root 0600 regular-file guard and exact readback.
Scopes were validated as described below and source credentials were unchanged.
No service was started; this does not establish new backing-service logins or
systemd delivery/application health. Retain this completed provisioning step.

scripts/azure_runtime_secrets.py reads existing protected sources and generates
only /etc/sahha/services/SERVICE-dependencies.properties for the nine domain
services, root:root 0600. No daemon settings, source passwords, signing keys,
groups, services, public URL or pipeline state are changed. check and verify
write nothing; init creates missing files atomically and retains matching files.
All pre-existing targets are compared before writing anything; an unexpected
target stops the operation without replacement. A partial init can resume after
its valid existing files pass the same checks.

Each file includes only its service-owned database settings. Eight receive their
own Kafka SCRAM identity, SASL_SSL and public CA directly in the PEM truststore
property; HTTPS hostname verification stays enabled. This avoids daemon-group
membership or a new publicly readable trust path. Only Auth/Communication receive
Redis credentials; only File receives the bucket-scoped S3 keys; only Auth gets
the unchanged existing RSA key pair with ephemeral generation disabled. Audit
receives its database settings only. Source formatting/identity/scope validation
does not establish a new authenticated connection to any backing service.

Auth database and persistence properties exist only in its local source profile.
The generated properties supply explicit datasource settings, schema validation,
Flyway migrations and UTC without enabling local. Pool limits are five maximum,
one minimum per domain service. No database operation is performed by the helper.

Future root-managed units will use the service's own source file, for example:

~~~ini
User=sahha-auth
Group=sahha-auth
LoadCredential=runtime.properties:/etc/sahha/services/auth-dependencies.properties
Environment=SPRING_CONFIG_ADDITIONAL_LOCATION=file:%d/runtime.properties
~~~

This describes the intended consumption; no unit has been installed or started
by this handoff. Original DB/signing env files remain protected sources; no
secret-bearing unit Environment assignments are needed for those values.
Systemd's per-unit credential directory provides read access to the service
identity without opening the root-only /etc/sahha tree.

Completed private-settings batch (record only, not a task to repeat):

1. Local Windows PowerShell outside SSH: upload only the non-secret helper.

~~~powershell
scp.exe -i "C:\Users\LENOVO\Downloads\sahha-demo-vm_key.pem" "C:\Users\LENOVO\Desktop\sahha\scripts\azure_runtime_secrets.py" "azureuser@158.158.50.10:/home/azureuser/azure_runtime_secrets.py"
~~~

2. Ubuntu SSH: validate sources and any existing targets without writing.

~~~bash
sudo python3 -I /home/azureuser/azure_runtime_secrets.py check
~~~

Expect nine PASS lines, absent (check only) on new targets, then scope summaries.
If it reports STOP or an error, review the output before init.

3. Same Ubuntu terminal, after PASS: create/read back missing private files.

~~~bash
sudo python3 -I /home/azureuser/azure_runtime_secrets.py init
~~~

Expect nine created or retained PASS lines plus summaries. Share only that
operator output, not the source or generated private files. Successful VM
execution and readbacks were subsequently supplied and are recorded above.

Local validation on November 2: 19 tests passed via python -B -m unittest
discover -s scripts -p test_azure_runtime_secrets.py -v. Synthetic fixtures verify
isolation, source preservation, repeat init, partial-init completion, all-target
conflict preflight, atomic no-overwrite, metadata predicates and safe diagnostics.
Actual cached Spring Boot 4.1.0 properties loading/map binding, Java 21 key loading/
signing and Kafka client 4.2.1 JAAS/TLS truststore parsing passed with no broker
connection. Windows metadata fixtures are mocked; Linux ownership/modes and VM
state remain subject to real preflight/readback. This is not a full application
build, startup, systemd-credential delivery or release acceptance pass.

References: [systemd 255 credentials](https://www.freedesktop.org/software/systemd/man/255/systemd.exec.html#Credentials),
[Spring additional configuration locations](https://docs.spring.io/spring-boot/reference/features/external-config.html),
and [Kafka PEM trust configuration](https://kafka.apache.org/43/security/encryption-and-authentication-using-ssl/).

### Application unit definitions: native syntax and installation verified

The user supplied actual check/install success: twelve definitions passed
systemd-analyze verify; all twelve services were installed/retained with protected
readbacks and daemon-reload. No application was enabled/started and no release
promoted. Retain this checkpoint; do not rerun installation. Release artifacts,
public-origin configuration, CI/CD registration/runs and application health remain
open. Earlier failed-attempt and handoff text below is historical, not current work.

### Locate existing Azure DevOps project and public hostname

The user has now supplied the actual project URL:
https://dev.azure.com/sahha-demo-fares/sahha. Organisation base is
https://dev.azure.com/sahha-demo-fares; project name is sahha. Retain this value
and the verified public hostname rather than repeating discovery. Privacy and
permissions were not independently inspected through an authenticated API.

Earlier environment-creation guidance (completed far enough to start the agent):
in this project choose
Pipelines > Environments > New environment, name sahha-demo, Resource Virtual
machines, Next, Linux, then Close. Microsoft's flow creates the environment when
the registration panel is closed. The generated registration script contains a
short-lived PAT; do not paste that script/token into chat or run its download/
installation block. We will configure the already extracted agent in
/var/lib/sahha-deploy/agent as sahha-deploy, then supervise it as a service.
The user obtained the script and has now supplied agent service startup below.
The expected portal Environment VM connection remains to be verified.

Current verified file modes: the corrected pwd returned the intended agent
directory, chmod completed without output, and metadata readback confirms
sahha-deploy:sahha-deploy 600 for .agent, .credentials and .credentials_rsaparams.
The cwd problem is resolved. Keep this checkpoint; no further chmod/location
search is needed. The earlier BOM-aware registration PASS was not supplied.

Latest agent startup: svc.sh start returned an installed/enabled unit that is
active (running), since 2026-11-03 01:01:53 UTC, MainPID 7530 (runsvc.sh) with a
Node child. The status was captured 8 ms after startup, so it does not establish
sustained listener health or successful Azure connection. Preserve this service
checkpoint and the verified credential modes. The BOM-aware metadata result was
not provided; do not assume it passed or repeat it as a separate checkpoint now.

The non-absolute-path warning comes from Microsoft's svc.sh using
systemd-escape --path on its service name. Hyphens appear as literal \x2d in the
loaded unit name. Startup succeeded in the supplied result; do not rename,
reinstall or edit the vendor unit just to silence this warning.

Hosted capacity verified by screenshot: Private projects > Microsoft-hosted
shows Free tier, one parallel job up to 1800 minutes/month, currently 0/1800
minutes consumed. Self-hosted shows one parallel job, one free, zero monthly
purchases. The capacity checkpoint is complete. Do not request a grant, purchase
capacity or repeat this settings inspection. A real hosted run is still pending.

### Prepared first pipeline: frontend and backend build before VM activation

Latest successful CI screenshot: Test and build stage green, one completed job,
10m44s, 99.9% tests passed and one artifact. Native Java 21 and React job is green.
Hosted CI/publication is verified; exact test counts/skips and artifact contents
were not displayed. Keep this checkpoint; do not rerun a green stage without a
change. VM activation remains disabled and no live application is established.

Latest Ubuntu results: azure_origin.py install returned PASS: created, root:root
600 and validated the fixed public-origin aliases, without application startup.
nginx and certbot are MISSING; /etc/nginx/sites-enabled is absent. The repeated
agent status is the earlier 01:01:53 UTC/8 ms snapshot, not a fresh Online check.
Origin/CI setup need not be repeated.

### HTTP-01 bootstrap after the package handoff

The user replied correct next after the updated helper/local probe handoff.
Treat the expected local HTTP checkpoint as user-confirmed; exact retry/hash
output was not supplied. Do not repeat the local site installation/probe now.

### Hostname certificate issuance after public HTTP confirmation

Certificate checkpoint is now verified by actual output. Certbot registered the
account and issued the exact hostname certificate. Public OpenSSL output shows
CN/SAN sahha-demo-fares.spaincentral.cloudapp.azure.com, issuer Let's Encrypt YE2,
valid 2026-11-03 02:11:19 GMT through 2027-02-01 02:11:18 GMT. Targeted --dry-run
reports all simulated renewals succeeded. Do not reissue or repeat this dry run
as an unchanged prerequisite. The private key remains in Certbot's managed tree.

Current three-command HTTPS edge handoff:

1. Local Windows PowerShell outside SSH: upload the HTTPS helper and its exact
   reviewed HTTP companion (both non-secret).

~~~powershell
scp.exe -i "C:\Users\LENOVO\Downloads\sahha-demo-vm_key.pem" "C:\Users\LENOVO\Desktop\sahha\scripts\azure_https.py" "C:\Users\LENOVO\Desktop\sahha\scripts\azure_http.py" "azureuser@158.158.50.10:/home/azureuser/"
~~~

2. Ubuntu SSH: validate certificate paths/ownership, hostname/expiry and managed
   config, install TLS/renewal hook, run nginx -t and reload through that hook.

~~~bash
sudo python3 -I /home/azureuser/azure_https.py
~~~

Expect two PASS lines for HTTPS configuration/reload and the targeted hook/timer.
The source HTTP companion pin is
ffe0b465e084c85c8b84a84427eb78436d5429fcfa4862ea6dd37a1c6dd1dbe1.
The installer accepts only known managed HTTP/TLS text and preserves the earlier
hash-size setting. Certbot symlinks must resolve inside its root-owned hostname
archive, private key mode is 600, and certificate must match/not expire within
one day. Native nginx -t validates the certificate/key match before reload.

The HTTPS site serves the future /opt/sahha/current/frontend release and proxies
/api/ plus WebSocket upgrades to loopback Gateway 8079. HTTP challenge files stay
reachable; other HTTP traffic redirects to the fixed HTTPS hostname. Forwarded
headers are sanitised at Nginx, internal diagnostics are blocked, responses are
no-store and access logs off. An absent frontend returns 503 until deployment;
the public ACME path below remains the connectivity check.

A root-owned 755 renewal hook at
/etc/letsencrypt/renewal-hooks/deploy/50-sahha-nginx-reload acts only on this
lineage, checks Nginx and reloads it. Initial activation executes that same hook;
certbot.timer is enabled/started. Failure restores previous managed-site bytes
and removes only a hook created by this invocation. Conflicting existing files
are never silently replaced. No application service is started by HTTPS setup.

3. Local Windows PowerShell outside SSH: check actual public trusted TLS:

~~~powershell
curl.exe --noproxy "*" --connect-timeout 5 --max-time 15 --fail --show-error "https://sahha-demo-fares.spaincentral.cloudapp.azure.com/.well-known/acme-challenge/sahha-connectivity-check"
~~~

Expect sahha-acme-ready with standard CA/hostname verification. Do not use -k.
Report setup output and public probe. Twelve fixture checks pass for transitions,
conflicts, certificate boundaries, rollback/timer failures and hooks; native
commands/Unix checks were mocked locally, so actual TLS activation remains open.

Before application activation, Gateway's platform settings must enable handling
of Nginx's sanitised forwarding headers so client-address rate limits do not
collapse to loopback. Release helper/promotion, SMTP and full acceptance remain.
References: [Nginx TLS](https://nginx.org/en/docs/http/ngx_http_ssl_module.html),
[WebSocket proxying](https://nginx.org/en/docs/http/websocket.html),
and [renewal deploy hooks](https://eff-certbot.readthedocs.io/en/stable/using.html#renewing-certificates).

Earlier certificate issuance handoff (completed; do not repeat):

The user replied correct after the NSG rule/curl handoff. Record confirmation of
the expected public sahha-acme-ready response, without inventing the literal
output, final rule row or UFW status. Public HTTP is user-confirmed; no HTTPS
server/certificate exists in supplied evidence yet.

Current three commands, all in Ubuntu SSH; stop on a command failure:

1. Issue or retain the exact hostname certificate with the prepared webroot:

~~~bash
sudo certbot certonly --webroot -w /var/www/sahha-acme -d sahha-demo-fares.spaincentral.cloudapp.azure.com --cert-name sahha-demo-fares.spaincentral.cloudapp.azure.com --email mohamedfares.jebali@esprit.tn --agree-tos --no-eff-email --non-interactive --keep-until-expiring
~~~

Expect Successfully received certificate (or retention of an existing valid
matching certificate). The account email was explicitly supplied for this
purpose. Keep-until-expiring avoids forced production replacement. Never print
or upload the resulting privkey.pem or account key material.

2. Inspect public certificate metadata only:

~~~bash
sudo openssl x509 -in /etc/letsencrypt/live/sahha-demo-fares.spaincentral.cloudapp.azure.com/fullchain.pem -noout -subject -issuer -dates -ext subjectAltName
~~~

Expect the exact DNS hostname in SAN, issuer and validity dates. This reads the
public certificate, not the private key; it does not prove HTTPS serving.

3. Test the selected renewal through the staging service:

~~~bash
sudo certbot renew --dry-run --cert-name sahha-demo-fares.spaincentral.cloudapp.azure.com --no-random-sleep-on-renew
~~~

Expect the simulated renewal to succeed. If any command fails, capture the
specific error before another production request. Do not force renewal or
disable CA verification. No certificate/renewal result is yet supplied.

The next configuration will add HTTPS serving/proxying and a fixed root-owned
renewal deploy hook to validate/reload Nginx after successful renewals; certonly
does not install that web-server configuration. Artifact activation remains
disabled until its reviewed helper and readiness prerequisites exist.
Reference: [Certbot webroot, certificate inspection and renewal](https://eff-certbot.readthedocs.io/en/stable/using.html).

Earlier public-network handoff (expected response now user-confirmed):

Actual portal screenshot now confirms sahha-demo-vm-nsg attached to NIC
sahha-demo-vm514, affecting 0 subnets/1 NIC. Its five inbound rows are TCP 22
allow from the specified IP at priority 300, TCP 22 allow from Any at 1000 and
the standard VNet/load-balancer/default-deny entries. No public 80/443 allow is
shown and 310 is unused. Use the visible Create port rule button on this existing
NSG; no replacement NSG is needed. The web rule has not yet been created in the
supplied evidence and external HTTP remains unverified.

Observed later hardening item: default-allow-ssh from Any is broader than
Allow-SSH-MyIP, so the latter alone does not restrict SSH. Verify the current
SSH source matches the specific-IP rule before later removing the broad rule.
Do not modify SSH as part of the independent web-rule handoff.

1. Azure portal > Virtual machines > sahha-demo-vm > Networking > Network
   settings. Inspect existing inbound rules. If equivalent public TCP 80/443
   access is not allowed, Create port rule > Inbound port rule with:

   | Field | Value |
   | --- | --- |
   | Source | Any |
   | Source port ranges | * |
   | Destination | Any |
   | Service | Custom |
   | Destination port ranges | 80,443 |
   | Protocol | TCP |
   | Action | Allow |
   | Priority | 310 if unused; otherwise an appropriate unused priority |
   | Name | Allow-Sahha-Web |

   Review higher-priority conflicting denies/equivalent existing rules; do not
   duplicate a suitable rule. This opens only the public web ports and does not
   change SSH or internal listener bindings. The agent has changed no Azure rule.

2. Ubuntu SSH: inspect host firewall status only:

~~~bash
sudo ufw status
~~~

   Report active/inactive and existing web rules. Do not enable/reset the firewall
   or flush rules. If web access is blocked by an active UFW, add only the needed
   web allow rules after reviewing this output, keeping the working SSH access.

3. Local Windows PowerShell outside SSH: request the actual public HTTP URL:

~~~powershell
curl.exe --noproxy "*" --connect-timeout 5 --max-time 15 --fail --show-error "http://sahha-demo-fares.spaincentral.cloudapp.azure.com/.well-known/acme-challenge/sahha-connectivity-check"
~~~

Expect sahha-acme-ready. Review that public result before certificate issuance.
The web tool could not fetch this HTTP endpoint (it rewrote to HTTPS); a curl
attempt from this sandbox failed at connect in roughly 62 ms. Neither establishes
the user's network path or the effective NSG policy. Do not repeat agent-side
probes until a network/configuration change gives a reason. No public Windows
response, actual Azure rule update or UFW status has yet been supplied.

References: [Azure inbound-rule UI](https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/troubleshoot-rdp-nsg-problem),
[Ubuntu UFW](https://documentation.ubuntu.com/server/how-to/security/firewalls/),
and [HTTP-01 port requirement](https://letsencrypt.org/docs/challenge-types/).

Historical failed attempt and local retry details:

Latest actual attempt stopped at Staged Nginx configuration test failed; raw
diagnostics suppressed. It passed the earlier package/active-service/baseline
configuration checks but did not reach reload. The old generic error cannot
identify the native cause. Do not repeat package installation, shared-origin
creation or CI. Reuse the three upload/setup/probe commands below with the updated
helper and stop before curl if setup still reports STOP.

The helper now reports fixed error categories, exit code and an optional line
number in our managed file. Only on Nginx's explicit hostname hash bucket-size
failure does it retry the recognised managed site with
server_names_hash_bucket_size 128 at HTTP context. A long hostname/hash limit is
plausible for this 48-character name, but no VM cause is claimed yet. Other
native errors are classified without raw configuration output. Retry failure
removes only a newly created site or restores a pre-existing recognised site.
All 13 local fixture checks pass; no native retry success has yet been supplied.
Reference: [Nginx hash sizing](https://nginx.org/en/docs/hash.html).

The user said okey next after the package commands. Actual package/status output
was not supplied, so scripts/azure_http.py checks the native binaries, active
Nginx and standard root-owned Ubuntu conf.d structure before any writes.
It installs only the fixed HTTP-01 site/probe, tests the full configuration,
rejects conflicting hostnames and reloads Nginx only after success. Existing
different managed files stop setup; failed test/reload removes only its own
newly created site. No existing site, certificate or app release is replaced.

Current three commands:

1. Local Windows PowerShell outside SSH: upload the fixed HTTP bootstrap helper.

~~~powershell
scp.exe -i "C:\Users\LENOVO\Downloads\sahha-demo-vm_key.pem" "C:\Users\LENOVO\Desktop\sahha\scripts\azure_http.py" "azureuser@158.158.50.10:/home/azureuser/azure_http.py"
~~~

2. Ubuntu SSH: apply the guarded site and run native Nginx validation/reload.

~~~bash
sudo python3 -I /home/azureuser/azure_http.py
~~~

Expect PASS for nginx -t/reload and the ACME connectivity probe. Paths are
/etc/nginx/conf.d/sahha-demo.conf and
/var/www/sahha-acme/.well-known/acme-challenge/sahha-connectivity-check.
Directories/files are root-owned 755/644, with no web-user write access.
Non-challenge HTTP application paths return 503 until HTTPS publication.

3. Ubuntu SSH: request the probe locally with the exact public Host header.

~~~bash
curl --noproxy '*' --connect-timeout 3 --max-time 10 -fsS --resolve sahha-demo-fares.spaincentral.cloudapp.azure.com:80:127.0.0.1 http://sahha-demo-fares.spaincentral.cloudapp.azure.com/.well-known/acme-challenge/sahha-connectivity-check
~~~

Expect sahha-acme-ready. This proves only the local Nginx/Host/path route;
external Azure 80/443 and any host firewall still require actual reachability.
No certificate is requested before that check. Do not reopen internal service
ports while enabling public web traffic in the later network step.

The user explicitly supplied mohamedfares.jebali@esprit.tn for the HTTPS
certificate account after choosing to provide an email. Retain it for issuance;
no certificate account or certificate has yet been created by this handoff.

Eight local fixture checks pass; metadata/native commands were mocked on
Windows, so native nginx -t/reload and the probe are still required VM evidence.
References: [Nginx location/root/try_files](https://nginx.org/en/docs/http/ngx_http_core_module.html)
and [HTTP-01 validation on port 80](https://letsencrypt.org/docs/challenge-types/).

Earlier three-command package handoff, all in Ubuntu SSH:

1. Refresh package indexes:

~~~bash
sudo apt-get update
~~~

Expect successful package-index refresh; stop on repository errors.

2. Install the native web server and certificate tooling:

~~~bash
sudo env DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends nginx certbot python3-certbot-nginx
~~~

Use Ubuntu's package manager for this host; no Snap/pip second Certbot install
or extra PPA is introduced. The package can start Nginx's default site. Certificate
issuance, hostname configuration, frontend publication and network-rule changes
are separate pending steps.

3. Read service/timer metadata, without logs or private configuration:

~~~bash
sudo systemctl show nginx.service certbot.timer -p Id -p ActiveState -p SubState -p UnitFileState
~~~

Expect Nginx active/running and the renewal timer active/waiting, typically both
enabled. Review actual results; neither package/service/timer success nor HTTPS
has yet been observed. Send this output and any installation error. Specific
HTTP/ACME configuration, 80/443 reachability and certificate issuance follow.

References: [Ubuntu Nginx installation](https://documentation.ubuntu.com/server/how-to/web-services/install-nginx/),
[Ubuntu Certbot package](https://packages.ubuntu.com/noble/certbot),
and [Ubuntu Nginx plugin package](https://packages.ubuntu.com/noble/python3-certbot-nginx).

Historical queued-run screenshot before completion:

Actual first run screenshot now supplied: sahha-20261103.1, Set up CI with Azure
Pipelines, Individual CI by faresjebal, repository faresjebal/sahha_backend,
branch feature/organisation-service, commit 2455b518. At approximately 2 seconds
it shows the Build/native Java 21 and React job Not started with a blue queue
icon, zero published artifacts and no tests yet. The run graph is accepted;
checkout, hosted allocation and all build/test/artifact outcomes remain pending.
Click Native Java 21 and React build to view job progress. Do not cancel/recreate
the run merely for its initial queued state. The older creation handoff below
is now historical; do not repeat Save and run as a new prerequisite.

While CI runs, install the existing non-secret shared-origin input with the new
scripts/azure_origin.py. It requires Linux/root/sahha-demo-vm, source/companion
pins, root-only parents and atomic no-overwrite root:root 600 protected readback.
Matching existing settings are retained; conflicts/mode/source mismatch stop.
No service is started, no credentials rotated or broader group access granted.
The unchanged azure_runtime_secrets.py must remain beside it on the VM.

Current three-command origin/proxy-prerequisite handoff:

1. In local Windows PowerShell outside SSH, upload both non-secret inputs:

~~~powershell
scp.exe -i "C:\Users\LENOVO\Downloads\sahha-demo-vm_key.pem" "C:\Users\LENOVO\Desktop\sahha\scripts\azure_origin.py" "C:\Users\LENOVO\Desktop\sahha\infrastructure\azure\public-origin.properties" "azureuser@158.158.50.10:/home/azureuser/"
~~~

Expect both files 100%. The public-origin source pin is
33d9732c9081af27c4c42cdea12ff93bd10646e753b5294bc9095d5ce385355b;
runtime companion pin is unchanged at
5e665b4f74d13b777a1a1b35ce8bae1bb83d17162fc62ef50f08454acc548e35.

2. In Ubuntu SSH, install/retain and read back the fixed reviewed shared origin:

~~~bash
sudo python3 -I /home/azureuser/azure_origin.py install
~~~

Expect PASS, created/retained, root:root 600 and no application restart/start.
The seven aliases are the previously verified public HTTPS origin, issuer,
audience, private loopback JWKS and Secure/SameSite cookie settings.

3. In Ubuntu SSH, inspect proxy prerequisites without private configuration:

~~~bash
sudo python3 - <<'PY'
from pathlib import Path
import shutil

for name in ('nginx', 'certbot'):
    print(name + ': ' + (shutil.which(name) or 'MISSING'))
sites = Path('/etc/nginx/sites-enabled')
print('Enabled Nginx sites: ' + (', '.join(sorted(path.name for path in sites.iterdir())) if sites.is_dir() else '(directory absent)'))
PY
~~~

Report outputs 2/3 and any first pipeline failure. Local installer checks passed
pin matching/Windows refusal and simulated check/create/retain/conflict behavior;
Unix metadata checks were mocked in the confined removed fixture. Actual VM
origin installation/readback and package/site inventory remain unverified.
Release helper, proxy/TLS/network publication and application acceptance follow.
Auth SMTP/email is also not yet provisioned in the VM's private runtime settings;
deployed email/registration/invitation journeys must not be claimed yet.

The user reached the GitHub pipeline starter editor. Its selected trigger branch
is feature/organisation-service, matching the local branch. Root
azure-pipelines.yml now contains the actual self-contained CI and optional VM
activation stage. The first run does not depend on any new helper script being
pushed separately; database setup, packaging, cleanup and staging code are inline.

The agent copied the full YAML with Set-Clipboard and verified matching text
readback successfully. The user can paste it directly into the browser now.
If the clipboard changes, use this handoff (PowerShell runs outside Ubuntu SSH):

1. Copy the entire prepared YAML into the clipboard:

~~~powershell
Get-Content -Raw -LiteralPath 'C:\Users\LENOVO\Desktop\sahha\azure-pipelines.yml' | Set-Clipboard
~~~

2. Click inside the Azure YAML editor, Ctrl+A, Ctrl+V. Replace the complete starter
   content, retaining the feature/organisation-service and main trigger branches.
3. Save and run, committing azure-pipelines.yml to the currently selected
   feature/organisation-service branch. Keep deployToDemo=false. Review the first
   hosted job result and named sahha-release artifact rather than assuming success.

The first run uses hosted Ubuntu 24.04, Java 21 and Node 24 LTS. PostgreSQL 16 and
Redis are installed natively on that disposable runner, not on the deployment VM.
It creates a private fresh cluster on 15432, separate non-superuser database
owners, Auth's dedicated sahha_auth_test and the existing test schemas, plus
Redis on 16379. A fresh ignored .env.database.local contains only disposable CI
passwords. Both infrastructure setup and cleanup refuse the named demo VM.
It runs native tooling tests, full Maven clean verify, frontend tests/JUnit and
production build; publishing requires success. An always cleanup removes the
generated connection file and stops its private test services. No real VM keys,
passwords or DB settings are loaded into CI or copied into the artifact.

The artifact contract is sahha-release-v1: twelve backend/<module>.jar entries,
frontend production assets and manifest.json recording every payload path, size
and SHA-256 plus source commit/branch/build/release identity. Build ID syntax is
b<Azure-build-id>-<first-12-commit-hex>. React explicitly builds with mocks false
and API base /api/v1 for the same HTTPS origin. Only these release files are
published; the repository, .env files and tooling state are excluded. PR jobs
stay hosted and cannot publish a deployable release via this pipeline definition.

deployToDemo defaults false, so the Environment VM stage does not exist in the
first compiled run. Later manual activation is restricted to the named branches
and exact sahha-demo environment/resource. It checks run provenance, all file
hashes/sizes, complete known backend contents, frontend index and path/symlink/
hidden-file constraints before copying into deployment-owned staging. It then
calls only /usr/local/sbin/sahha-release activate <release-id> through sudo -n.
The root-owned release helper and its narrow sudo rule are not yet installed;
neither are shared origin/proxy/HTTPS/publication gates complete. Keep activation
disabled until they are reviewed. Restrict Environment VM pipeline/branch access
before enabling the stage; do not grant all pipelines access to the VM.

Local validation: YAML loads/four embedded Python scripts parse. New
scripts/test_azure_pipeline.py ran 12 checks (11 pass, one Windows symlink skip),
including tampering/traversal/completeness/provenance and private-file exclusion.
The tooling test command passed (one optional infrastructure skip); the exact
frontend JUnit invocation passed 364 tests/54 files and production build passed.
Running the real inline packer and validator against the twelve existing Boot
JARs and newly built frontend produced a verified 26-file/1095.0 MiB payload in
a confined temporary fixture, which was removed. A synthetic build identity was
used for that local packaging check; it is not a deployable Azure release. Those
JARs came from the earlier skip-tests build. Hosted native PostgreSQL/Redis setup,
full backend test run and Azure YAML validation remain to be proven in Azure.

git ls-remote could not connect to GitHub from this sandbox; no remote freshness,
commit, pipeline run or artifact upload is claimed. The user's Save and run
provides the authenticated commit/run path. Current VM startup/file-mode and
parallel-capacity evidence remains retained; portal Online is still unsupplied.

References: [Environment VM jobs](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/environments-virtual-machines?view=azure-devops),
[pipeline artifacts](https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/publish-pipeline-artifact-v1?view=azure-pipelines),
[Java setup](https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/java-tool-installer-v0?view=azure-pipelines),
[Node setup](https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/use-node-v1?view=azure-pipelines),
and [JUnit publication](https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/publish-test-results-v2?view=azure-pipelines).

Earlier browser handoff (starter editor is now reached):

1. In the existing project, open Pipelines > Environments > sahha-demo > Resources.
   Refresh and confirm sahha-demo-vm shows Online. An active systemd process alone
   does not establish that state; report Offline or any error if shown.
2. The Organization settings > Pipelines > Parallel jobs capacity check is now
   complete with the values above. Return to the sahha project to connect source.
3. Return to project sahha > Pipelines > Pipelines > New pipeline (Create pipeline
   if none exists), select GitHub, and sign in/authorise the Azure Pipelines app
   for only faresjebal/sahha_backend if repository selection is requested. Select
   that repository and stop at Configure before Save and run. No placeholder
   pipeline should be created while the full YAML/artifact/deployment gates are
   being prepared.

Local HEAD includes frontend, and its package.json/package-lock.json are tracked;
the in-repository frontend remains source of truth. origin points to
faresjebal/sahha_backend and frontend-origin is retained as sahha_frontend.
No remote source freshness, GitHub app connection, pipeline creation or run has
yet been confirmed. Hosted capacity is now verified above. Keep hosted CI and
deployment-only VM separate as previously agreed.

References: [GitHub app connection](https://learn.microsoft.com/en-us/azure/devops/pipelines/repos/github?view=azure-devops)
and [parallel-job limits](https://learn.microsoft.com/en-us/azure/devops/pipelines/licensing/concurrent-jobs?view=azure-devops).

Completed service-start handoff (record; do not repeat install/start):

1. Run the complete BOM-aware selected-field validator below. Continue only on
   PASS: expected Environment VM registration is saved. If STOP occurs, send
   that result and stop before either service command. Do not edit registration.

~~~bash
sudo python3 - <<'PY'
import json
from pathlib import Path

try:
    raw = Path('/var/lib/sahha-deploy/agent/.agent').read_bytes()
    print('UTF-8 BOM:', 'yes' if raw.startswith(b'\xef\xbb\xbf') else 'no')
    data = json.loads(raw.decode('utf-8-sig'))
except (OSError, ValueError, UnicodeError):
    raise SystemExit('STOP: registration file unreadable or invalid; contents suppressed.')
if not isinstance(data, dict):
    raise SystemExit('STOP: unexpected registration structure.')
data = {key.lower(): value for key, value in data.items()}
for key in ('agentname', 'environmentname', 'serverurl', 'projectid',
            'environmentid', 'environmentvmresourceid', 'workfolder'):
    print(f'{key}: {json.dumps(data.get(key, "(absent)"), ensure_ascii=True)}')
for key, value in {'agentname': 'sahha-demo-vm', 'environmentname': 'sahha-demo'}.items():
    if data.get(key) != value:
        raise SystemExit(f'STOP: unexpected {key}.')
if data.get('serverurl', '').rstrip('/') != 'https://dev.azure.com/sahha-demo-fares':
    raise SystemExit('STOP: unexpected organisation.')
for key in ('environmentid', 'environmentvmresourceid'):
    if type(data.get(key)) is not int or data[key] <= 0:
        raise SystemExit(f'STOP: missing valid {key}.')
print('PASS: expected Environment VM registration is saved.')
PY
~~~

2. After PASS, install the agent service with the explicit restricted user:

~~~bash
sudo env --chdir=/var/lib/sahha-deploy/agent ./svc.sh install sahha-deploy
~~~

Expect Creating launch agent, Run as user: sahha-deploy, UID/GID and a created
enablement symlink. Upstream install enables the unit but does not start it.
If a unit already exists or another error occurs, stop and inspect; do not
uninstall/overwrite it. No sudoers privileges are granted to the deployment user.

3. Only after a successful install, start the agent and display its status:

~~~bash
sudo env --chdir=/var/lib/sahha-deploy/agent ./svc.sh start
~~~

Expect active (running); initial listener connection can follow process startup.
Refresh project Pipelines > Environments > sahha-demo > Resources and verify
sahha-demo-vm is Online. Report status/connection result only; do not paste PAT,
credential files or diagnostic logs. Application/pipeline/release checks follow
the agent connection; none is marked complete by service activation alone.

Service startup is now verified by the systemd result above; its selected-field
registration check and portal Online result remain unsupplied. Existing agent
5.279.0 and Environment VM deployment-only design are retained. No hosted-build
capacity or GitHub service connection is assumed.

References: [Linux service commands](https://learn.microsoft.com/en-us/azure/devops/pipelines/agents/linux-agent?view=azure-devops)
and [Microsoft svc.sh template](https://github.com/microsoft/azure-pipelines-agent/blob/master/src/Misc/layoutbin/systemd.svc.sh.template).

Historical results before private file modes: the intended directory is sahha-deploy:sahha-deploy 700;
.agent and .credentials exist as that owner at mode 664; svc.sh exists at 755.
The bounded search found only /var/lib/sahha-deploy/agent/.agent. The original
JSON reader rejected the file. Microsoft saves objects with .NET Encoding.UTF8,
which has a UTF-8 BOM; the Python reader did not handle it. Local synthetic
reproduction confirmed this failure and verified utf-8-sig accepts BOM/plain
JSON while still rejecting invalid JSON. A BOM on the actual VM file remains
unverified until the next command. Do not repeat registration or location search.

Historical failed permission attempt: find failed to change/restore its initial directory
/home/azureuser after switching to sahha-deploy. sudo -H changes HOME, not the
working directory. The inherited home is intentionally inaccessible to that
account. Do not loosen home permissions. It is unknown whether chmod changed any
files before failure; a corrected idempotent retry and readback are needed.

Completed recovery batch in Ubuntu SSH (record only):

1. Confirm an accessible working directory under the deployment account:

~~~bash
sudo -H -u sahha-deploy env --chdir=/var/lib/sahha-deploy/agent pwd
~~~

Expect /var/lib/sahha-deploy/agent.

2. Apply private modes from that directory:

~~~bash
sudo -H -u sahha-deploy env --chdir=/var/lib/sahha-deploy/agent find . -maxdepth 1 -type f \( -name .agent -o -name '.credentials*' \) -exec chmod 600 {} +
~~~

Expect no output. This is the same bounded regular-file selection as before.

3. Read back metadata from the accessible directory:

~~~bash
sudo -H -u sahha-deploy env --chdir=/var/lib/sahha-deploy/agent find . -maxdepth 1 -type f \( -name .agent -o -name '.credentials*' \) -printf '%u:%g %m %f\n'
~~~

The supplied result matches every listed file sahha-deploy:sahha-deploy 600.
This recovery is complete. Only the BOM-aware registration result is outstanding
before the current service-install/start handoff above.

Earlier Ubuntu SSH batch with corrected cwd below (registration result pending):

1. Validate registration with a BOM-aware reader and report encoding presence:

~~~bash
sudo python3 - <<'PY'
import json
from pathlib import Path

try:
    raw = Path('/var/lib/sahha-deploy/agent/.agent').read_bytes()
    print('UTF-8 BOM:', 'yes' if raw.startswith(b'\xef\xbb\xbf') else 'no')
    data = json.loads(raw.decode('utf-8-sig'))
except (OSError, ValueError, UnicodeError):
    raise SystemExit('STOP: registration file unreadable or invalid; contents suppressed.')
if not isinstance(data, dict):
    raise SystemExit('STOP: unexpected registration structure.')
data = {key.lower(): value for key, value in data.items()}
for key in ('agentname', 'environmentname', 'serverurl', 'projectid',
            'environmentid', 'environmentvmresourceid', 'workfolder'):
    print(f'{key}: {json.dumps(data.get(key, "(absent)"), ensure_ascii=True)}')
for key, value in {'agentname': 'sahha-demo-vm', 'environmentname': 'sahha-demo'}.items():
    if data.get(key) != value:
        raise SystemExit(f'STOP: unexpected {key}.')
if data.get('serverurl', '').rstrip('/') != 'https://dev.azure.com/sahha-demo-fares':
    raise SystemExit('STOP: unexpected organisation.')
for key in ('environmentid', 'environmentvmresourceid'):
    if type(data.get(key)) is not int or data[key] <= 0:
        raise SystemExit(f'STOP: missing valid {key}.')
print('PASS: expected Environment VM registration is saved.')
PY
~~~

Expect the BOM indicator, selected non-secret settings and PASS. Only after
PASS, continue with the two mode commands below. This fixes the reader without
rewriting .agent. Saved registration is not online connectivity or a pipeline.

2. Restrict regular registration/credential files to their owner, depth one only:

~~~bash
sudo -H -u sahha-deploy env --chdir=/var/lib/sahha-deploy/agent find . -maxdepth 1 -type f \( -name .agent -o -name '.credentials*' \) -exec chmod 600 {} +
~~~

Expect no output. This changes file modes only; directory, executable scripts,
credential values and registration remain intact. The existing directory mode
700 already restricts traversal; the earlier mode alone does not prove exposure.

3. Read back metadata for exactly the same file selection:

~~~bash
sudo -H -u sahha-deploy env --chdir=/var/lib/sahha-deploy/agent find . -maxdepth 1 -type f \( -name .agent -o -name '.credentials*' \) -printf '%u:%g %m %f\n'
~~~

Expect all listed files sahha-deploy:sahha-deploy 600. Review this batch before
service installation/start. No new VM output has yet been received.

Reference: [Microsoft agent object writer](https://github.com/microsoft/azure-pipelines-agent/blob/master/src/Agent.Sdk/Util/IOUtil.cs).

Historical diagnostic handoff: the selected-field check below returned STOP: registration
metadata missing or unexpected; raw contents suppressed. The preceding config.sh
result was not supplied. The generic message cannot distinguish absence, parsing
or target mismatch and is not proof of a token failure. Use this read-only
diagnostic batch in Ubuntu SSH before changing registration or starting a service:

1. Inspect directory/file metadata only (missing-file messages are useful):

~~~bash
sudo stat -c '%U:%G %a %F %n' /var/lib/sahha-deploy/agent /var/lib/sahha-deploy/agent/.agent /var/lib/sahha-deploy/agent/.credentials /var/lib/sahha-deploy/agent/svc.sh
~~~

2. Distinguish file absence/read/JSON errors; show only known registration fields:

~~~bash
sudo python3 - <<'PY'
import json
from pathlib import Path

path = Path('/var/lib/sahha-deploy/agent/.agent')
try:
    data = json.loads(path.read_text(encoding='utf-8-sig'))
except FileNotFoundError:
    raise SystemExit('RESULT: .agent is absent at the intended installation.')
except (ValueError, UnicodeError):
    raise SystemExit('RESULT: .agent is not valid JSON text; contents suppressed.')
except OSError:
    raise SystemExit('RESULT: .agent could not be read; details suppressed.')
if not isinstance(data, dict):
    raise SystemExit('RESULT: .agent has an unexpected JSON structure.')
data = {key.lower(): value for key, value in data.items()}
for key in ('agentname', 'environmentname', 'serverurl', 'projectname',
            'projectid', 'environmentid', 'environmentvmresourceid', 'workfolder'):
    print(f'{key}: {json.dumps(data.get(key, "(absent)"), ensure_ascii=True)}')
PY
~~~

3. Locate any registration saved in a second installation, without reading it:

~~~bash
sudo find /var/lib/sahha-deploy /home/azureuser -maxdepth 6 -type f -name .agent -print
~~~

Review these outputs together. No diagnostic command reads .credentials or logs,
changes registration, downloads an agent or starts a process. No result of this
replacement diagnostic batch has yet been provided.

Earlier registration handoff (record; do not rerun before diagnosis):

1. Configure the existing files as sahha-deploy. In the generated browser script,
   privately copy only the value following --token (without surrounding quotes).
   Enter it only when the agent asks Enter personal access token; input is hidden.
   Accept the displayed license if prompted and leave VM resource tags at N.
   Stop for any error or unexpected replacement prompt; do not replace an agent.

~~~bash
sudo -H -u sahha-deploy env --chdir=/var/lib/sahha-deploy/agent ./config.sh --environment --environmentname sahha-demo --projectname sahha --url https://dev.azure.com/sahha-demo-fares --agent sahha-demo-vm --auth PAT --work _work
~~~

Expect successful agent addition, connection test and settings save. Omitting
--token enables the hidden prompt; do not add the token to this command.

2. Check selected saved fields, without reading credential contents:

~~~bash
sudo python3 - <<'PY'
import json
from pathlib import Path

try:
    data = json.loads(Path('/var/lib/sahha-deploy/agent/.agent').read_text(encoding='utf-8-sig'))
    data = {key.lower(): value for key, value in data.items()}
    expected = {'agentname': 'sahha-demo-vm', 'environmentname': 'sahha-demo'}
    if any(data.get(key) != value for key, value in expected.items()):
        raise ValueError('Unexpected registration target')
    if not isinstance(data.get('environmentvmresourceid'), int) or data['environmentvmresourceid'] <= 0:
        raise ValueError('No Environment VM resource ID')
    if data.get('serverurl', '').rstrip('/') != 'https://dev.azure.com/sahha-demo-fares':
        raise ValueError('Unexpected organisation')
except (OSError, ValueError, AttributeError, TypeError):
    raise SystemExit('STOP: registration metadata missing or unexpected; raw contents suppressed.')
print('PASS: sahha-demo-vm registered as an Environment VM in sahha-demo.')
for key in ('serverurl', 'projectid', 'environmentvmresourceid', 'workfolder'):
    print(f'{key}: {data.get(key, "(absent)")}')
PY
~~~

Expect PASS and non-secret registration identifiers. This validates local saved
settings, not service connectivity or a completed pipeline run.

3. Inspect file ownership/modes only:

~~~bash
sudo stat -c '%U:%G %a %F %n' /var/lib/sahha-deploy/agent /var/lib/sahha-deploy/agent/.agent /var/lib/sahha-deploy/agent/.credentials /var/lib/sahha-deploy/agent/svc.sh
~~~

Expect the directory and agent files owned by sahha-deploy:sahha-deploy, with
the existing directory mode 700; review actual file modes before service setup.
Do not display .credentials or diagnostic logs. Review this batch before service
installation/start. An Offline resource is expected until the listener starts.
No VM batch result has yet been supplied.

References: [Linux registration/service](https://learn.microsoft.com/en-us/azure/devops/pipelines/agents/linux-agent?view=azure-devops),
[secret prompt](https://github.com/microsoft/azure-pipelines-agent/blob/master/src/Agent.Listener/CommandSettings.cs),
and [Linux service script generation](https://github.com/microsoft/azure-pipelines-agent/blob/master/src/Agent.Listener/Configuration/ConfigurationManager.cs).

Keep the agreed hosted CI build/test plus deployment-only Environment VM design.
An ordinary shared build pool is not substituted here. Verify hosted parallel
capacity during pipeline setup; current docs describe free private-project grants
after subscription linking, but actual entitlement remains uninspected. No paid
capacity purchase is requested. Original project/DNS discovery text below is
historical. Full CI/CD, release promotion and HTTPS/acceptance remain open.

References: [Environment VM resources](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/environments-virtual-machines?view=azure-devops)
and [parallel-job configuration](https://learn.microsoft.com/en-us/azure/devops/pipelines/licensing/concurrent-jobs?view=azure-devops).

The latest DevOps profile screenshot at aex.dev.azure.com/me shows Get started
with Azure DevOps and Create new organization for the signed-in work/school
account, with no organisation list displayed. Proceed with the intended demo
organisation creation in the browser: sahha-demo-fares, or sahha-demo-fares-2026
if unavailable; Europe/West Europe hosting if offered; the existing Azure for
Students subscription if the form requests it. Current Microsoft docs require
manual organisation creation and an active Azure subscription for new orgs.
No new subscription or paid capacity purchase is requested by this handoff.

Then create a project named Sahha with Private visibility and Git/default
remaining options. Copy the actual project URL from the browser after creation;
availability, subscription acceptance and successful org/project creation have
not yet been established. The screenshot describes this account's visible state
only, not the absence of organisations under every identity. Existing GitHub
source remains in place; no repository migration is requested.

References: [create an organisation](https://learn.microsoft.com/en-us/azure/devops/organizations/accounts/create-organization?view=azure-devops)
and [create a private project](https://learn.microsoft.com/en-us/azure/devops/organizations/projects/create-project?view=azure-devops).

The latest public-IP Overview screenshot now shows the complete DNS name
sahha-demo-fares.spaincentral.cloudapp.azure.com, Standard/Regional IPv4
158.158.50.10 and the existing association to sahha-demo-vm. A Windows A-record
lookup from this workspace returned that hostname mapped to 158.158.50.10.
The Azure-label and tested resolver checkpoints are verified. No HTTPS endpoint,
certificate or application availability is established by DNS alone.

Prepared local infrastructure/azure/public-origin.properties for the existing
unit definitions. Its seven non-secret aliases set the HTTPS issuer/frontend/
allowed origin, audience, private HTTP loopback JWKS and Secure/SameSite cookies.
Actual Spring Boot 4.1 loading plus all ten client application.properties files
resolved the expected issuer/audience, JWKS, cookie and HTTP/WebSocket origins.
This was a configuration-loader check only, without application contexts or
servers. The shared origin file has not yet been installed/read back on the VM;
the corresponding activation condition remains pending. Next locate the DevOps
organisation/project using the browser. The earlier Not configured screenshot
and DNS-label handoff below are historical, not steps to repeat.

The subsequent screenshot confirms DNS name Not configured in sahha-demo-vm
Overview. It also shows Running, Ubuntu 24.04, Spain Central, Standard D4s v4
(4 vCPUs, 16 GiB memory) and the existing 158.158.50.10 public IP. This is the
Azure DNS-label state only; an external custom domain or remote DevOps project
cannot be ruled out from that screenshot.

Next portal action: click the existing public IP, then Configuration, enter
sahha-demo-fares in DNS name label (optional), and Save after Azure validates
availability. If that label is unavailable, try sahha-demo-fares-2026. Return to
Overview and copy the full DNS name generated by Azure, including any inserted
identifier. No DNS save, availability check or resolution result has yet been
supplied. The proposed label is not the final hostname. Keep the existing IP
resource/association intact; no new IP, allocation change or network opening is
part of this step. DevOps project lookup follows the hostname handoff.

The user asked how to check whether these exist. Use the browser for read-only
discovery before creating anything. In Azure DevOps, sign in with the intended
Microsoft account, choose an existing organisation, then open its Sahha project
and copy the URL: https://dev.azure.com/ORGANISATION/PROJECT. A create/sign-up
screen or an empty project list is information to review, not proof that no
organisation/project exists under a different account or organisation.

In the Azure portal, open Virtual machines > sahha-demo-vm > Overview and inspect
DNS name. If necessary follow the Public IP address link, then its configuration
for DNS name label. Copy the displayed complete DNS name rather than guessing
the regional suffix. A blank Azure label does not rule out a custom domain at an
external DNS provider; use any known Sahha custom domain if configured. These
checks do not modify DNS, expose ports or publish the application.

References: [connect to an Azure DevOps project](https://learn.microsoft.com/en-us/azure/devops/organizations/projects/connect-to-projects?view=azure-devops)
and [locate/configure a VM DNS name](https://learn.microsoft.com/en-us/azure/virtual-machines/create-fqdn).

### Historical service-definition verification attempts and installation handoff

Latest diagnostic result: systemd-analyze is 255 (255.4-1ubuntu8.17), with unified
cgroups. The updated helper identified systemctl unit inventory failed (exit 1),
before staged syntax verification and any persistent writes. Upstream systemd
v255 returns -ENOENT when a list-unit-files pattern matches zero units; this
matches the expected first-install state here. The helper now queries the full
populated system service inventory and filters expected Sahha names in Python.
Genuine command failures, vendor-unit collisions and drop-ins still stop setup.
No definitions, credentials or validation requirements were relaxed. Nineteen
local tests passed, including first-install empty matches and real-error refusal.

Current next batch: upload the fixed installer from Windows PowerShell, run
check in Ubuntu, then install definitions only after check returns PASS. Exact
commands are in the upload/check/install handoff below. Do not repeat the
completed native-version query or earlier host/credential provisioning. No
successful VM retry or installation result for this fix has yet been supplied.

Reference: [systemd v255 empty inventory handling](https://github.com/systemd/systemd/blob/v255/src/systemctl/systemctl-list-unit-files.c#L240).

Latest supplied attempt: check stopped with the old generic Host command failed
message. This does not identify whether version/inventory/syntax verification
failed. No persistent definition install, reload, enable or start occurred.
Retain previous account/private-file results. The updated helper reports the
command category and numeric exit code, plus whitelisted error labels and known
generated unit line/directive names where available. It never relays raw service
messages, values or arbitrary paths. Generated units and validation are unchanged.

Recovery batch, replacing the initial install handoff until this check succeeds:

1. Local Windows PowerShell outside SSH: upload the updated non-secret installer.

~~~powershell
scp.exe -i "C:\Users\LENOVO\Downloads\sahha-demo-vm_key.pem" "C:\Users\LENOVO\Desktop\sahha\scripts\azure_systemd.py" "azureuser@158.158.50.10:/home/azureuser/azure_systemd.py"
~~~

2. Ubuntu SSH: show the actual native verifier version and build features only.

~~~bash
systemd-analyze --version
~~~

3. Same Ubuntu terminal: rerun the check without installing definitions.

~~~bash
sudo python3 -I /home/azureuser/azure_systemd.py check
~~~

Share outputs 2 and 3. Expect a syntax PASS, or a named failing step/exit code
and permitted unit-setting hints. No new VM output for this diagnostic update
has been supplied. Do not run install while the check fails. Fifteen focused
local tests passed after this update, including non-disclosure checks.

scripts/azure_systemd.py imports only the SHA-256-pinned reviewed
azure_runtime_secrets.py beside it. Keep that previously uploaded helper in
/home/azureuser; no second secret transfer is involved. check verifies the named
VM, twelve accounts, nine private dependency files, Java 21 and systemd >=250.
It refuses mismatching existing targets, vendor/runtime unit collisions and
service-specific drop-ins. It stages twelve non-secret unit texts temporarily
under /run, invokes systemd-analyze verify --man=no --recursive-errors=no, then
removes the review directory. No persistent settings are written by check.

install writes twelve root:root 0600 SERVICE-platform.properties files and
twelve root:root 0644 /etc/systemd/system/sahha-SERVICE.service definitions,
with no-overwrite atomic creation/readback and existing-file comparisons before
any creation. It invokes daemon-reload only. It does not enable/start units,
copy artifacts, create a release pointer, change source secrets or publish HTTP.
verify requires all definitions present and writes no persistent files.

Units run as their already verified distinct identities with no supplemental
daemon groups. LoadCredential supplies only each unit's own platform properties,
its own dependency file where applicable, and shared non-secret origin settings
for Gateway/domain services. No passwords or signing keys appear in unit
environment/command arguments. JVM option injection variables are unset.
HTTP listeners and advertised Eureka addresses are explicitly loopback; classpath
health/API policies remain imported alongside mandatory Config Server settings.
Audit imports only its real health policy. Config Server uses native classpath
public configuration. No local application profile is enabled.

Seven outbox producers, Scheduling's Clinical consumer and Notification's three
consumers are enabled in the settings for future startup, matching existing
Kafka provisioning. Config/Discovery ordering is declared, but After/Wants are
not readiness gates; the later pipeline must await discovery/configuration health
before starting dependent applications. Graceful shutdown, restart limits,
NoNewPrivileges, private temp/devices, read-only system/home protections and
per-service memory bounds are configured. Domain units have 384 MiB heap/768 MiB
cgroup maximum; other units 256 MiB heap/640 MiB cgroup maximum. Total configured
cgroup maxima are 8832 MiB on the recorded 15 GiB host; actual startup/usage still
requires VM observation. Java JIT is not blocked by a write/execute restriction.

Every unit requires a nonempty /opt/sahha/current/backend/MODULE.jar. The intended
pipeline release contract is /opt/sahha/releases/RELEASE_ID/backend/MODULE.jar,
with a root-managed current pointer. Module names are the twelve actual Maven
application names; config/discovery/gateway use config-server/discovery-server/
api-gateway. Gateway and domain units additionally require the nonempty
/etc/sahha/services/public-origin.properties file. No placeholder origin or
release is created here; hostname and DevOps organization/project remain pending.

Next three commands, in order:

1. Local Windows PowerShell outside SSH: upload the non-secret installer only.

~~~powershell
scp.exe -i "C:\Users\LENOVO\Downloads\sahha-demo-vm_key.pem" "C:\Users\LENOVO\Desktop\sahha\scripts\azure_systemd.py" "azureuser@158.158.50.10:/home/azureuser/azure_systemd.py"
~~~

2. Ubuntu SSH: validate prerequisites, existing targets and staged syntax.

~~~bash
sudo python3 -I /home/azureuser/azure_systemd.py check
~~~

Expect systemd syntax PASS, twelve reviewed unit lines and no-start summaries.
Stop on an error before proceeding to install.

3. Same Ubuntu terminal, after PASS: install/reload definitions only.

~~~bash
sudo python3 -I /home/azureuser/azure_systemd.py install
~~~

Expect syntax PASS and twelve installed/retained results. No successful VM
execution result for this helper has been supplied yet.

Local validation: twelve tests passed for credential/identity scope, actual
resource imports, profiles/flags, bounded aggregate memory, companion hash,
all-target conflict preflight, syntax-failure prevention, no-overwrite, repeat
install and daemon-reload-only command scope. Windows fixtures mock POSIX and
the native parser; actual systemd syntax and Linux readbacks are the VM gate.
Local CLI correctly refused before host queries.

The local backend packaging check now passes with Java 21 and an explicit
-Dmaven.repo.local=C:\Users\LENOVO\.m2\repository in offline mode. The default
cache lookup still failed; no global Maven settings were changed. All 14 reactor
modules packaged successfully, yielding twelve executable Spring Boot JARs with
the expected policy/profile resources and no credential-like application resource
filenames. Tests were skipped for that run. CI tests, promotion and real startup
remain open; local packaging does not substitute for the agreed full pipeline.

References: [systemd unit conditions](https://www.freedesktop.org/software/systemd/man/255/systemd.unit.html),
[credential delivery](https://www.freedesktop.org/software/systemd/man/255/systemd.exec.html#Credentials),
and [systemd syntax verification](https://www.freedesktop.org/software/systemd/man/255/systemd-analyze.html).

Current VM outputs supplied: SeaweedFS PID 952 owns all eight loopback TCP
listeners (9333, 18333, 18080, 8333, 28080, 18888, 19333, 28888); PostgreSQL PID
992 listens on 127.0.0.1:5432; Redis PID 718 listens on 127.0.0.1/[::1]:6379.
Kafka PID 710 owns IPv4-mapped loopback 9092/9093 and wildcard *:37663. SSH
listens on IPv4/IPv6 wildcard 22. The observed bind addresses do not establish
Azure NSG/source-specific reachability. Port 37663 replaces the obsolete 45313
diagnostic target. Current memory is 15 GiB total, 1.1 GiB used, 14 GiB available,
with no swap. Use bounded per-service JVM limits rather than host-sized defaults.

Next guided batch: a bounded seven-byte loopback JRMI transport probe against
37663; metadata-only inventory of /etc/sahha/services and /opt/sahha/releases
plus deployment-agent registration-file presence; and a Windows TCP test of the
same port on 158.158.50.10. Protocol acknowledgment 4e identifies an RMI transport
only; it does not prove a local-only connector or successful JMX authentication.
An external False result applies to that source/path/time only. No port rule,
Kafka option, secret, service or package change is requested for these checks.

Latest unit-file inventory supplied by the user: only redis-server.service,
enabled/enabled, matched the requested Sahha/application/server/gateway/agent/
Nginx patterns. No matching application, deployment-agent or Nginx service unit
was returned. This does not establish that no files or unmanaged processes exist,
or that Redis is currently running. Current ss and free outputs remain pending;
do not ask to repeat the completed unit-file listing.

The user reconfirmed continuing with native deployment after asking whether
Docker/Kubernetes were required. Keep the existing native scope. The next guided
batch collects current listeners, available RAM/swap and installed application/
agent/proxy unit files. This completes the missing socket evidence while also
preparing application resource limits and avoiding duplicate unit creation.
No new JVM-property dump is needed: the selected runtime inspection already
succeeded. Review the actual three outputs before applying runtime changes.

~~~bash
sudo ss -ltnp
~~~

~~~bash
free -h
~~~

~~~bash
systemctl list-unit-files --type=service --no-pager '*sahha*' '*auth-service*' '*api-gateway*' '*discovery-server*' '*config-server*' '*organisation-service*' '*patient-service*' '*scheduling-service*' '*clinical-service*' '*communication-service*' '*notification-service*' '*file-service*' '*audit-service*' '*vsts.agent*' '*nginx*'
~~~

The first command identifies current listening addresses, ports and owning PIDs;
use the actual socket owned by the current Kafka process rather than old port
45313. The second informs JVM memory budgeting. The third reports installed unit
names and enablement; it does not itself prove application health, absence of
unmanaged processes, agent registration or configuration-file completeness.
These commands display no runtime-secret files and make no deployment changes.

Latest supplied runtime inspection: Kafka PID 710, executable
/usr/lib/jvm/java-21-openjdk-amd64/bin/java, Ubuntu OpenJDK 21.0.12.1.
Management startup flags show jmxremote=true, authenticate=false and ssl=false;
remote port, RMI port, host, local.only and RMI hostname are unset on the command
line. Alternate management-config request and extra Java-options environment
indicators are False. The inspection succeeded; the pasted raise SystemExit
source line is not a printed failure. No new current socket output was supplied.
Do not assume the old PID 714/port 45313 pair still describes the running JVM.

These are JMX management flags, not evidence of Kafka broker TLS/SCRAM settings.
They are consistent with OpenJDK's default local management connector, whose
socket can bind wildcard while accepting local clients only. This is an
interpretation of startup evidence, not proof of effective live properties or
external exposure. Obtain current sockets and finish transport/reachability
checks against the actual current port without reinstalling or restarting Kafka.

The user resumed deployment and explicitly asked to continue from the last
checkpoint. The last live deployment output was the October 25 SeaweedFS
post-restart success followed by `STOP: Matching JDK diagnostic tool is
unavailable.` Kafka's extra Java listener, last observed as PID 714 on wildcard
port 45313, remains the immediate unfinished diagnostic. Do not repeat database,
Redis, Kafka or SeaweedFS provisioning, storage probe preparation or cleanup.

Because the evidence is older, obtain the current Kafka unit PID and listeners
before assuming port 45313 is unchanged. Use the existing Python/runtime tools
to inspect only whitelisted management startup properties and override-presence
booleans. This does not require installing a JDK or restarting Kafka. Follow
with a bounded local transport check and source-specific external reachability
check using the actual current port. Startup arguments alone do not prove the
effective live management properties or external exposure.

Direct agent SSH to the recorded VM IP was denied at connection time in this
execution session; no remote command ran. Continue live actions through the
user's working SSH terminal. Azure DevOps plugin discovery returned no suitable
connected deployment capability. Domain/DNS and DevOps organization/project
inputs have been requested asynchronously and do not block this read-only batch.
Application runtime, HTTPS, CI/CD and final acceptance remain the following work.

## Remaining delivery steps explained

Previously verified native prerequisites: PostgreSQL databases/roles, Redis,
Kafka authentication/topics/ACLs and SeaweedFS signing/privacy/persistence. Their
installation should not be repeated. Current listener review is the final open
infrastructure diagnostic; the rest of the work is application delivery.

1. Close the current listener/network check. Identify the extra Java socket and
   verify intended access before publication. Current PID is 710; port is unknown
   until the new socket output arrives.
2. Prepare VM application configuration: per-service database access, Kafka TLS/
   SCRAM, Redis and S3 settings, durable JWT signing keys, public origin/cookies,
   private service identities and root-managed secret files. Existing dependency
   credentials are wired into runtime settings rather than recreated.
3. Finish registration of the already extracted Azure Pipelines deployment agent
   in the intended organization/project/environment, install its supervised
   service and bound deployment permissions. Do not give it unrestricted sudo.
4. Implement CI/CD from the GitHub source: Java/frontend builds and relevant tests,
   versioned artifacts, validated promotion, service restart/readiness and code
   rollback. Runtime secrets stay outside Git and release archives. No completed
   pipeline YAML/run is established in the saved inventory.
5. Deploy and supervise the application services with systemd. Start discovery/
   configuration and domain services with their intended dependencies, apply
   service-owned Flyway migrations, verify health and boot/restart behavior.
6. Publish the React frontend and Gateway via HTTPS on the selected hostname.
   Configure reverse-proxy API/WebSocket routing, browser cookie/CORS settings
   and network boundaries; private dependencies remain private.
7. Complete final acceptance: synthetic role journeys, documents, messaging,
   scoped sharing/revocation/denials, patient flow, restart/reboot recovery and
   rollback. Resolve the recorded booking-retry-after-reschedule issue before
   declaring full cloud readiness. A successful page load alone is insufficient.
8. Capture the verified release's screenshots/video and update both presentations.

Steps 2–7 remain unverified as completed in the saved records; inspect live state
before applying anything that may already exist. Source access, public hostname
and Azure DevOps organization/project inputs are still needed to finalise the
delivery configuration. This is the remaining full scope, not a completion claim.

## November 2 deployment deadline and active critical path

The user wants deployment finished tonight. The exact deadline, domain/DNS and
Azure DevOps organization/project/access are not yet supplied. Keep the agreed
native VM plus full CI/CD scope; a working demo is a conditional target, not a
promise or authorization to omit CI/CD, HTTPS or acceptance checks.

The native infrastructure evidence above is retained from earlier sessions.
Application profiles/signing keys, per-service runtime isolation, agent/project
registration, pipeline YAML, restricted release promotion, HTTPS/reverse-proxy
routing and end-to-end/reboot/rollback acceptance remain open in saved records.
November 2 local deployment-file inventory and remote default-branch root checks
do not establish these as implemented. They do not inventory every remote branch
or the Azure DevOps UI. Recheck live host state before dependent changes.

Fresh validation: npm.cmd run build in frontend passed TypeScript/Vite bundling.
Java 21 Maven packaging with tests skipped failed before compilation because
the required parent could not be resolved offline and normal Maven Central
access returned Permission denied: getsockopt. No backend test or code-failure
claim follows. Connection-level SSH Permission denied also prevented fresh VM
inspection. Evidence: infrastructure/.state/deployment-20261102/.

Work in this order: access/source/DNS preflight; reviewed runtime settings and
secret/identity preparation; Azure DevOps build/test/artifact/promotion pipeline;
HTTPS/frontend/Gateway/WebSocket routing; live synthetic workflow/denial checks
and restart/reboot/rollback acceptance. Preserve the earlier Java wildcard-port
question as part of network/publication review; do independent runtime preparation
without repeatedly rerunning already-passed infrastructure provisioning.

Use tested bulk helpers and grouped commands to reduce handoff overhead. Do not
upload the whole worktree or copy local-development secrets/profiles onto the VM.
No new resource, live application release or phase completion is claimed.

## CI/CD-compatible host preparation (active, user-directed October 12)

Prepare this VM to receive reviewed Java 21 service JARs and built React assets
from Azure DevOps Pipelines using the existing GitHub source. Builds/tests belong
on hosted CI workers; the VM runs application services and deployment jobs.
After the host prerequisites are ready, register a dedicated Linux agent as an
Azure Pipelines Environment VM resource. Agent 5.279.0 files are extracted and
basic startup is user-confirmed under sahha-deploy. Organization/project
registration, systemd agent-service installation and pipeline YAML are not
configured yet. Restrict environment use to the authorized deployment pipeline;
do not execute untrusted PR jobs here.

Planned host layout and ownership boundaries:

- /var/lib/sahha-deploy: dedicated agent home/workspace, owned by sahha-deploy.
- /var/lib/sahha-deploy/agent: private agent installation/registration files.
- /var/lib/sahha-deploy/staging: incoming reviewed artifacts; not runtime secrets.
- /opt/sahha/releases/RELEASE_ID: promoted, versioned JARs and frontend assets.
- /opt/sahha/current: release pointer managed by the controlled promotion process.
- /etc/sahha/services: root-managed per-service runtime settings; existing
  /etc/sahha/database credentials remain private and service-specific.
- Dedicated non-login OS users: application execution is separate from the
  deployment agent and other service identities. Create writable local-state
  directories only for a verified service requirement.

The deployment account will not receive unrestricted sudo or every service's
credentials. A root-managed, validated release helper must limit promotion and
restarts to Sahha; its implementation and negative tests are still pending.
Deployment must verify artifacts, keep secrets outside release archives, run
database migrations through service startup, check readiness and support code
rollback. Code rollback does not automatically reverse database migrations.

The repaired Kafka helper now has a supplied live final PASS: zero missing
topics/identities/ACL entries, all eight service logins/cluster-admin denials,
eight foreign-topic write denials, service publish/consume and foreign-group
denial passed. All 19 local helper tests also passed in the repair task. Application Kafka
credential handoff and domain event integration remain open. Remaining host gates include
Redis application settings, private S3-compatible storage (the current
file-service contract), stable signing keys, reviewed non-local profiles,
systemd isolation and bounded JVM memory, HTTPS/frontend-to-gateway routing,
health checks, restart/reboot verification and live synthetic acceptance.
Previously verified Kafka bootstrap checks and database setup are retained;
do not reformat Kafka or rerun database init. The Kafka before-auth backup now
has a user-confirmed byte-for-byte match; ownership/mode are separate checks.

## Deployment-account lookup (user-confirmed absent)

The user requested continuation without confirming the earlier useradd command.
First establish the account's current state from the Ubuntu SSH terminal:

~~~bash
getent passwd sahha-deploy
~~~

getent queries the configured account databases; passwd selects public account
records and sahha-deploy selects the planned deployment identity. It displays
the username, UID/GID, home and login shell, not the password. No sudo is needed
and nothing is changed. If present, expect /var/lib/sahha-deploy as the home and
/usr/sbin/nologin as the shell; numeric UID/GID values may vary. No output means
the lookup found no matching account. Review the result before creating the
account or preparing directories. The user confirmed no output: the lookup
returned no matching account. Proceed with account creation below.

## Dedicated deployment account (identity verified from supplied output)

~~~bash
sudo useradd -rUm -d /var/lib/sahha-deploy -s /usr/sbin/nologin sahha-deploy
~~~

The earlier multiline invocation failed with usage output because backslashes
were pasted before spaces rather than newlines. Copy the above as one complete
line, with no continuation characters. sudo permits account creation. useradd
creates sahha-deploy; -r uses the system-account range, -U creates its matching
primary group and -m creates the specified home directory. -rUm combines those
three flags. -d places the home under /var/lib; -s /usr/sbin/nologin disables normal interactive
shell login. Services can later run processes under this identity through
systemd. No password, SSH key, sudo grant or pipeline registration is added.
Expect no output and return to the prompt. If the account already exists, inspect
it instead of recreating/removing it. The user supplied id output: UID 997,
primary GID 987, sole membership in sahha-deploy. Account existence and group
membership are verified. The later getent readback was user-confirmed with the
intended home and non-login shell. The later directory metadata check is also
user-confirmed within the expected values documented below.

## Deployment staging directory (mode user-confirmed)

~~~bash
sudo -u sahha-deploy mkdir -m 750 /var/lib/sahha-deploy/staging
~~~

sudo -u selects the deployment identity; mkdir creates the named directory and
-m 750 gives its owner full access, its group read/traverse access and other
users no access. New ownership follows the deployment identity and primary group.
This directory will receive reviewed build artifacts before controlled release
promotion. It is not a runtime-secret directory. No existing file is replaced;
if the directory already exists or access is denied, inspect that result before
changing permissions. Expect no output and return to the prompt. Creation and
ownership/mode inspection follow creation; no agent or sudo grant is installed.
The user advanced after mkdir, then confirmed mode 750 after the requested stat
check. Owner/group values were not separately pasted. Retain that evidence limit.

## Installed-release directories (metadata user-confirmed)

~~~bash
sudo install -d -o root -g root -m 755 /opt/sahha/releases
~~~

sudo grants permission to write under /opt. install -d creates the directory
and any missing parents; -o root and -g root assign final-directory ownership,
and -m 755 grants root full access and other users read/traverse access without
write permission. Existing file contents are not replaced. This directory will
hold promoted, versioned JARs and built frontend assets, not runtime secrets.
The agent writes to staging; a future restricted promotion helper installs
releases here. Expect no output and return to the prompt. Creation and metadata
verification follow creation; no application release or helper is installed.
The user confirmed the expected stat output: root:root 755 for both /opt/sahha
and /opt/sahha/releases. Directory metadata checks pass from that confirmation.

## Protected service-configuration directories (metadata user-confirmed)

~~~bash
sudo install -d -o root -g root -m 700 /etc/sahha/services
~~~

sudo grants permission to manage /etc. install -d creates the directory and
missing parents; -o root and -g root set its owner/group, and -m 700 allows only
root to list, modify or traverse it. It will hold per-service runtime settings
outside artifact releases. Existing database credentials remain under the
separate /etc/sahha/database path. Root-managed systemd units will read only the
settings assigned to their own service; the deployment account receives no
access to this directory. This creates no credentials or service units.
Expect no output and return to the prompt. Creation and metadata verification
follow creation. The user confirmed the expected stat output: root:root 700 on
both /etc/sahha and /etc/sahha/services. Directory metadata checks pass; no
configuration files or credentials were created in this step.

## Service-local state directories (deferred by user)

The user chose to skip /var/lib/sahha. No persistent local-state requirement has
been established for the Java services. Business data belongs in each service's
PostgreSQL database, with existing Redis/Kafka storage and private object storage
managed separately. Introduce a restricted service-owned directory only when a
specific runtime needs local files. Dedicated service identities and protected
runtime settings remain required independently. The earlier directory-creation
instruction is superseded; no creation or deletion is claimed.

## Deployment account home and shell (user-confirmed)

~~~bash
getent passwd sahha-deploy
~~~

getent reads the configured account databases; passwd selects public user-account
records and sahha-deploy selects the existing deployment identity. This read-only
lookup needs no sudo and prints no password hashes. Expect the known UID 997 and
GID 987, with /var/lib/sahha-deploy as home and /usr/sbin/nologin as login shell.
The final two colon-separated fields hold the home and shell. A non-login shell
blocks normal interactive shell login while systemd can still run the deployment
agent under this account. The user confirmed the expected output, including the
home and shell. Directory metadata was subsequently user-confirmed; agent
installation and registration remain pending.

## Deployment directory ownership and permissions (user-confirmed)

~~~bash
sudo stat -c '%U:%G %a %n' /var/lib/sahha-deploy{,/staging}
~~~

sudo permits inspecting directories even if the SSH user cannot traverse the
deployment home. stat reads filesystem metadata; -c selects the output format.
%U and %G print owner/group names, %a prints the numeric permission mode and %n
prints the path. Bash expands {,/staging} to two paths: /var/lib/sahha-deploy and
/var/lib/sahha-deploy/staging. This is one read-only command and changes nothing.
Expect two lines, both owned by sahha-deploy:sahha-deploy; staging should be 750.
The home mode depends on the creation defaults and has not been verified. A mode
of 700 or 750 restricts other-user access; inspect the actual result before any
permission adjustment. The user confirmed matching expected results: both paths
owned by sahha-deploy:sahha-deploy, staging 750 and home within the stated 700/750
expectation. The exact home mode was not pasted; retain that evidence limit.
Agent installation and registration remain pending.

## Download, archive and Git tools (availability user-confirmed)

~~~bash
command -v curl tar gzip git
~~~

command is a Bash built-in; -v reports how each named command is resolved without
executing it. curl will download the official agent archive, tar extracts the
archive and gzip handles its compression. Git is a documented Linux-agent
prerequisite. Expect four executable paths, commonly /usr/bin/curl, /usr/bin/tar,
/usr/bin/gzip and /usr/bin/git. Missing entries mean the corresponding tools are
not available through the current shell's command search path. No sudo is needed
and nothing is installed or changed. The user confirmed the expected four paths;
availability in the SSH shell is verified from that confirmation. Versions,
certificate trust and native runtime dependencies remain unverified. Agent
registration remains deferred until host prerequisites are ready.

## Installed Git version (verified from supplied VM output)

~~~bash
git --version
~~~

git invokes the installed Git executable; --version prints its version and exits.
This read-only check needs no sudo, does not access a repository and installs
nothing. Expect one line beginning with git version followed by the installed
version number. Microsoft's Linux-agent prerequisites require Git 2.9.0 or newer.
The user supplied git version 2.43.0, which satisfies this minimum. This specific
prerequisite passes; native runtime dependencies and registration remain pending.

## Private agent-directory creation (metadata subsequently user-confirmed)

~~~bash
sudo -u sahha-deploy mkdir -m 700 /var/lib/sahha-deploy/agent
~~~

sudo -u sahha-deploy runs mkdir under the existing deployment identity so the new
directory belongs to that user and its primary group. mkdir creates the directory;
-m 700 grants its owner read/write/traverse access and no group/other access.
The path separates agent software and future registration files from incoming
artifacts in staging. Agent-controlled files can include credentials after
registration, so keep this directory private before unpacking/configuring it.
Expect no output and return to the prompt. If the directory already exists,
inspect its metadata before changing it. This step only creates a directory;
package download, dependencies, agent installation/registration and deployment
privileges are not added. The user requested continuation after these
instructions; no creation output or metadata readback was supplied yet.

## Private agent-directory metadata (user-confirmed)

~~~bash
sudo stat -c '%U:%G %a %n' /var/lib/sahha-deploy/agent
~~~

sudo allows inspecting the directory beneath the restricted deployment home.
stat reads filesystem metadata; -c selects the format. %U:%G prints owner/group,
%a the numeric permissions and %n the path. This command changes nothing. Expect:

~~~text
sahha-deploy:sahha-deploy 700 /var/lib/sahha-deploy/agent
~~~

The owner needs to write agent files; mode 700 excludes group/other access to the
directory before registration credentials are introduced. Root retains its usual
administrative access. The user confirmed this exact expected metadata result.
Agent download, extraction, runtime validation and registration remain pending.

## Pinned deployment agent download (completion user-reported)

Microsoft's current [version-5 guidance](https://learn.microsoft.com/en-us/azure/devops/pipelines/agents/v5-agent?view=azure-devops)
recommends agent 5.x and supports Ubuntu 24.04 x64. Its .NET 10 runtime is bundled;
native library dependencies still need verification after extraction. The official
[5.279.0 release](https://github.com/microsoft/azure-pipelines-agent/releases/tag/v5.279.0)
is not a prerelease and publishes the package URL and SHA-256. Use the
pipelines-agent variant because the planned tasks do not require legacy Node
6/10 runners. The VM's previously supplied architecture is x86_64.

Copy this as one command line in the Ubuntu SSH terminal:

~~~bash
sudo -u sahha-deploy curl -fL -o /var/lib/sahha-deploy/agent/agent.tgz https://download.agent.dev.azure.com/agent/5.279.0/pipelines-agent-linux-x64-5.279.0.tar.gz
~~~

sudo -u sahha-deploy runs the downloader under the deployment identity so the
archive belongs to that account. curl downloads the URL; -f fails on HTTP error
responses instead of accepting their bodies as a successful archive, -L follows
redirects and -o saves the response at the exact specified path. HTTPS certificate
verification remains enabled. Expect transfer progress, 100 percent and return
to the prompt; report any error before continuing. This only downloads an archive
and does not execute or register the agent. A partial/failed transfer is not a pass.

The user reported this step done; transfer output and exit status were not
supplied. Verify the actual archive before extraction.

## Agent archive SHA-256 (matching digest user-confirmed)

~~~bash
sudo -u sahha-deploy sha256sum /var/lib/sahha-deploy/agent/agent.tgz
~~~

sudo -u sahha-deploy reads the archive under the deployment identity. sha256sum
computes a SHA-256 digest of every byte and prints it followed by the file path.
The absolute path selects only the downloaded agent archive. This is read-only
and does not extract or execute anything. Expect the following exact result,
using the digest published in Microsoft's pinned release:

~~~text
7b57dcfb9aa3da9e5f45cef8072c918f4eeeccfa217fc48eeaa84faf53b3a4c5  /var/lib/sahha-deploy/agent/agent.tgz
~~~

The user confirmed the same digest; the checksum match passes from that
confirmation. A missing file, read error or mismatch would not permit extraction.
Extraction and native dependency/runtime validation remain pending. Azure DevOps
organization/project registration and deployment privileges are still unconfigured.

## Verified agent archive extraction (awaiting file/runtime verification)

~~~bash
sudo -u sahha-deploy tar -xzf /var/lib/sahha-deploy/agent/agent.tgz -C /var/lib/sahha-deploy/agent --no-overwrite-dir
~~~

sudo -u sahha-deploy runs extraction as the intended agent identity. tar unpacks
the archive: -x extracts, -z decompresses gzip, and -f selects the archive path
that follows. -C selects the destination directory. --no-overwrite-dir preserves
existing directory metadata, including the private agent root's ownership and
700 permissions, instead of applying any archived directory metadata there.
See the [GNU tar manual](https://www.gnu.org/software/tar/manual/html_node/Dealing-with-Old-Files.html).
New files are created under the deployment identity. This writes agent software
inside its directory; it does not execute it, create a systemd unit or register
the VM with Azure DevOps. Expect no output and return to the prompt after a short
wait. The user requested continuation without supplying output or an exit status.
File presence, directory-mode readback, native runtime validation and registration
remain pending user evidence.

## Extracted agent-file metadata (user-confirmed)

~~~bash
sudo stat -c '%U:%G %a %n' /var/lib/sahha-deploy/agent{,/config.sh,/bin/Agent.Listener}
~~~

sudo permits inspection inside the private agent directory; stat reads metadata
without executing the files. -c selects the output format: %U:%G is owner/group,
%a is numeric permissions and %n is the path. Bash expands the brace list to
the agent directory, its config.sh setup script and bin/Agent.Listener executable.
The directory should remain 700; all three should belong to sahha-deploy's user
and group. The two files must be executable by the owner; typical output is:

~~~text
sahha-deploy:sahha-deploy 700 /var/lib/sahha-deploy/agent
sahha-deploy:sahha-deploy 755 /var/lib/sahha-deploy/agent/config.sh
sahha-deploy:sahha-deploy 755 /var/lib/sahha-deploy/agent/bin/Agent.Listener
~~~

The user confirmed these expected values. File presence, ownership and the
preserved directory mode pass from that confirmation. Runtime startup and
registration remain pending.

## Agent executable startup/version (user-confirmed)

~~~bash
sudo -u sahha-deploy env --chdir=/var/lib/sahha-deploy/agent ./bin/Agent.Listener --version
~~~

sudo -u sahha-deploy runs the executable under its intended identity. env launches
the command; --chdir selects the private agent directory as the working directory,
avoiding the SSH user's home. ./bin/Agent.Listener is the extracted executable
relative to that directory. --version prints its package version and exits,
as verified in the [pinned agent source](https://github.com/microsoft/azure-pipelines-agent/blob/v5.279.0/src/Agent.Listener/Agent.cs#L71).
Expect 5.279.0 followed by the normal prompt. This briefly starts the bundled
runtime and can write agent diagnostic logs; it does not configure/register the
agent or begin job polling. Review any library/startup errors before continuing.
The user confirmed the expected 5.279.0 output. Basic startup passes from that
confirmation; every native dependency, worker task and network connection is not
yet verified. Registration and systemd agent-service installation remain pending
until the remaining host prerequisites are ready.

## Kafka configuration backup (content match subsequently user-confirmed)

Agent preparation has reached a passing basic-startup check. Resume the pending
Kafka security prerequisite before connecting the VM to deployment jobs.

~~~bash
sudo cp -a --update=none /etc/kafka/server.properties /etc/kafka/server.properties.before-auth
~~~

sudo permits reading/writing the protected configuration directory. cp copies
the current broker configuration; -a preserves its ownership, permissions and
timestamps. --update=none creates the backup when absent and leaves an existing
backup untouched. The first path is the active configuration and the second is
its backup. This saves a recovery copy before authentication/ACL edits and neither
changes the active file nor restarts Kafka. Expect no output and return to the
prompt, including when an existing backup is retained. The user acknowledged the
instructions without supplying copy output or an exit status. Verify the backup
before security changes; content verification and authentication/ACL work remain
pending.
Reference: [Apache Kafka SASL/SCRAM authentication](https://kafka.apache.org/43/security/authentication-using-sasl/#authentication-using-saslscram).

## Kafka backup-content comparison (user-confirmed)

~~~bash
sudo cmp /etc/kafka/server.properties /etc/kafka/server.properties.before-auth
~~~

sudo permits reading both protected files; cmp compares them byte for byte.
The first path is the active broker configuration and the second is the retained
backup. This changes nothing and does not print file contents. Expect no output
and return to the prompt for an identical pair. A difference reports a location;
a missing/inaccessible file reports an error. Review any such message before
continuing. This matters because the previous command keeps an existing backup
without refreshing it. The user confirmed the expected no-difference result:
backup existence and content match pass from that confirmation. Ownership/mode
are separate from content comparison; all security edits remain pending.

## OpenSSL certificate tooling (verified from supplied output)

Kafka's [SASL/SCRAM guidance](https://kafka.apache.org/43/security/authentication-using-sasl/#authentication-using-saslscram)
requires TLS encryption for SCRAM exchanges. Prepare TLS certificates and trust
before enabling service-specific authentication and ACLs. The current broker
remains on the previously verified loopback bootstrap configuration until the
complete security configuration is ready; do not add SCRAM to cleartext transport.

~~~bash
openssl version
~~~

openssl invokes the installed cryptographic/certificate utility; version asks
it to print its version and exit. No sudo is needed, and this generates no key,
certificate or password and changes no configuration. Expect an OpenSSL version
line (Ubuntu 24.04 normally supplies OpenSSL 3.x). The user supplied OpenSSL 3.0.13
30 Jan 2024, with the same linked library version. Tool availability/version are
verified; key generation, trust, broker settings and authentication tests remain
pending.

## Private Kafka certificate-authority directory creation handoff

~~~bash
sudo install -d -o root -g root -m 700 /etc/sahha/kafka-pki
~~~

sudo permits creating a protected configuration directory. install -d creates
the directory, -o root and -g root set its owner/group, and -m 700 allows only
root to list, modify or enter it. The already protected /etc/sahha parent remains
in place. This directory will hold the CA private key used to sign Kafka's TLS
certificates and its associated public certificate. Only public CA material will
later be copied to client-readable locations; the signing key stays root-only.
Directory creation does not generate keys, change system trust or reconfigure
Kafka. Expect no output and return to the prompt. Existing directory contents
are retained if the path already exists. Creation/metadata and all certificate/
Kafka security work remain pending user evidence.

The user continued after these instructions without supplying command output or
directory metadata. Inspect the directory and existing contents before generating
any key material.

## Private Kafka PKI directory verified

~~~bash
sudo ls -la /etc/sahha/kafka-pki
~~~

sudo permits reading this protected directory. ls lists its entries; -l shows
permissions, owner, group and other metadata, and -a includes hidden entries,
including . (the directory itself) and .. (its parent). The expected new directory
contains only . and .., with . owned by root:root and permissions drwx------
(700). Sizes, timestamps and the total line can vary. This command changes
nothing and does not print file contents. Inspect supplied output before key
generation, particularly if certificate or key files already exist.

User-supplied output on 2026-10-12 showed only . and .., both drwx------ and
root:root. The PKI directory is empty and its ownership/mode pass. Key generation
and all Kafka TLS/authentication changes remain pending.

## Kafka CA private-key generation handoff

~~~bash
sudo openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:4096 -out /etc/sahha/kafka-pki/ca.key
~~~

sudo runs OpenSSL as root so it can write in the protected directory. openssl
genpkey generates a private key; -algorithm RSA selects RSA, -pkeyopt supplies
an algorithm option, and rsa_keygen_bits:4096 sets the key size. -out writes the
key to ca.key in default PEM format instead of terminal output. No encryption
cipher/passphrase is specified; access is restricted by the root-only directory,
and key-file metadata must be verified next without printing its contents.

This key will sign certificates for the private Kafka TLS setup. It is distinct
from the future public CA certificate distributed to trusted clients. Expect
progress characters such as dots and plus signs during generation, then return
to the shell prompt; key generation can take a little time. Do not share the key
contents. No key generation result, certificate or broker change is verified yet.

Reference: [OpenSSL 3.0 genpkey options](https://docs.openssl.org/3.0/man1/openssl-genpkey/).

The user continued after these instructions without supplying generation output
or exit status. Inspect the resulting file without printing or regenerating it.

## Kafka CA-key metadata check: file missing

~~~bash
sudo stat -c '%U:%G %a %s %n' /etc/sahha/kafka-pki/ca.key
~~~

sudo allows stat to access the protected directory. stat reads file metadata;
-c selects a custom output format. %U and %G show the owner/group names, %a
shows permissions in numeric form, %s shows the byte size, and %n shows the
file name. Quotes keep the format string together as one argument. Expect
root:root 600, a nonzero byte count, and the requested path; the precise size
is not fixed. Mode 600 allows only root to read or write the key. This check
changes nothing and prints no key contents. Metadata output and subsequent
cryptographic validation remain pending; do not infer key validity from size.

The user supplied stat's No such file or directory error for the requested
ca.key path. The key is absent and successful generation has not been verified;
the cause is unknown. Return to key generation before any certificate steps.

## Missing Kafka CA private key: generation confirmed

~~~bash
sudo openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:4096 -out /etc/sahha/kafka-pki/ca.key
~~~

sudo grants access to the root-only PKI directory. openssl genpkey generates
a private key; -algorithm RSA selects RSA and -pkeyopt rsa_keygen_bits:4096
sets its size to 4096 bits. -out writes it in default PEM format to ca.key
instead of printing it. The target was absent in the supplied stat result.
Expect progress characters and return to the normal shell prompt. Report any
error or confirm that the prompt returned; keep key contents private. Then
verify file ownership/mode/size and key validity. This command alone creates no
certificate and changes no broker settings. The user confirmed expected command
completion; file metadata and cryptographic validity remain pending.

## Generated Kafka CA-key metadata verified

~~~bash
sudo stat -c '%U:%G %a %s %n' /etc/sahha/kafka-pki/ca.key
~~~

sudo accesses the protected directory; stat reads metadata. -c selects the
quoted output format: %U:%G is owner:group, %a is numeric permissions, %s is
byte size and %n is the file name. Expect root:root 600, a nonzero size and the
specified key path. Mode 600 restricts read/write access to root. No file
contents are displayed and nothing is modified. Inspect supplied output before
the subsequent cryptographic validity check; do not generate a replacement key.

The user confirmed the expected root:root 600 and nonzero-size result. File
existence, ownership and permissions pass; the precise byte count was not
supplied. Cryptographic key validity remains pending.

## Kafka CA-key consistency verified

~~~bash
sudo openssl pkey -in /etc/sahha/kafka-pki/ca.key -check -noout
~~~

sudo permits reading the protected key. openssl pkey processes public/private
keys; -in selects the existing file. -check checks the consistency of the public
and private components, and -noout suppresses encoded key output. No -text option
is used. The command reads the key without modifying it or creating a replacement.
Expect Key is valid, followed by return to the prompt. Inspect supplied output
before creating the CA certificate; consistency and subsequent certificate/Kafka
security work remain pending.

Reference: [OpenSSL 3.0 pkey options](https://docs.openssl.org/3.0/man1/openssl-pkey/).

The user confirmed Key is valid. The existing key's consistency check passes;
certificate creation, explicit client trust and broker security remain pending.

## Public Kafka CA-certificate generation handoff

~~~bash
sudo openssl req -new -x509 -key /etc/sahha/kafka-pki/ca.key -sha256 -days 3650 -subj '/CN=Sahha Kafka Demo CA' -addext 'basicConstraints=critical,CA:TRUE,pathlen:0' -addext 'keyUsage=critical,keyCertSign,cRLSign' -out /etc/sahha/kafka-pki/ca.crt
~~~

sudo permits reading/writing the protected PKI directory. openssl req -new
-x509 creates a new self-signed certificate; -key selects the validated existing
signing key. -sha256 selects SHA-256 for the signature and -days 3650 sets the
certificate's validity to approximately ten years. -subj supplies the subject
without interactive questions; CN is the CA's descriptive common name.

Each -addext adds an X.509 extension. basicConstraints marks it as a CA, with
pathlen:0 limiting its chain to directly issued endpoint certificates. keyUsage
permits certificate and certificate-revocation-list signing. critical requires
validators to understand and enforce those extensions. This does not implement
revocation checking. -out writes the public certificate to ca.crt; ca.key stays
private and is not replaced. Quotes keep names/extension values together.

Expect no output and return to the prompt. The public CA certificate will later
be distributed explicitly to Kafka clients so they can verify issued certificates.
This step grants no global OS trust and changes no running Kafka configuration.
Creation and certificate inspection remain pending user evidence.

References: [OpenSSL 3.0 req](https://docs.openssl.org/3.0/man1/openssl-req/),
[X.509 extensions](https://docs.openssl.org/3.0/man5/x509v3_config/).

The user supplied the intended command while asking to continue. Its settings
match the plan; certificate output and generation exit status were not supplied.
Inspect the certificate file next without regenerating the CA key.

## Public Kafka CA-certificate settings verified

~~~bash
sudo openssl x509 -in /etc/sahha/kafka-pki/ca.crt -noout -subject -issuer -dates -ext basicConstraints,keyUsage
~~~

sudo permits access to the protected directory. openssl x509 handles
certificates; -in selects ca.crt. -noout suppresses the encoded certificate,
-subject prints its identity and -issuer its issuing CA. -dates prints its
notBefore/notAfter validity dates. -ext basicConstraints,keyUsage displays the
two requested extensions as a comma-separated list.

Expect subject and issuer CN=Sahha Kafka Demo CA, validity dates approximately
ten years apart, critical basic constraints CA:TRUE/pathlen:0, and critical
Certificate Sign/CRL Sign usage. Exact dates depend on generation time. This
read-only command prints public certificate metadata and changes nothing.
Inspect supplied output before checking the self-signature; matching subject
and issuer names alone are not cryptographic verification. Certificate settings
and subsequent Kafka security work remain pending user evidence.

Reference: [OpenSSL 3.0 x509 options](https://docs.openssl.org/3.0/man1/openssl-x509/).

User-supplied output confirms subject/issuer CN = Sahha Kafka Demo CA, validity
from Oct 12 02:08:19 2026 GMT to Oct 9 02:08:19 2036 GMT, critical CA:TRUE,
pathlen:0 and critical Certificate Sign/CRL Sign usage. Creation and these
inspected settings pass; self-signature verification remains pending.

## Kafka CA-certificate self-signature verified

~~~bash
sudo openssl verify -CAfile /etc/sahha/kafka-pki/ca.crt -check_ss_sig /etc/sahha/kafka-pki/ca.crt
~~~

sudo allows reading the protected certificate. openssl verify validates
certificates; -CAfile supplies a trusted CA for this command. -check_ss_sig
also checks the root certificate's self-signature, normally skipped. The final
path selects the certificate being checked; it is the same certificate here
because this is a self-signed CA. Validation also checks the certificate's
validity against the VM's current time. Expect /etc/sahha/kafka-pki/ca.crt: OK.
This reads public material and changes no files or global/client trust settings.
It does not establish independent trust in the CA's origin. Inspect the result
before issuing endpoint certificates. Verification and all remaining Kafka
TLS/authentication work remain pending user evidence.

Reference: [OpenSSL 3.0 verification options](https://docs.openssl.org/3.0/man1/openssl-verification-options/).

The user confirmed the expected ca.crt: OK result. Self-signature/current-time
validation passes with this explicit trust anchor. Endpoint key/certificate
creation and client/broker TLS/authentication remain pending.

## Kafka endpoint private-key generation handoff

~~~bash
sudo openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:4096 -out /etc/sahha/kafka-pki/kafka-node.key
~~~

sudo permits writing to protected staging. openssl genpkey creates a private
key; -algorithm RSA selects RSA, -pkeyopt supplies rsa_keygen_bits:4096 to
set its size, and -out writes the key in default PEM format to kafka-node.key.
This key will belong to Kafka's combined broker/controller certificate and prove
possession of that certificate's private key during TLS. The CA key has a separate
signing role and must remain root-only. Runtime installation of node material
will happen later without granting Kafka access to ca.key.

Expect progress dots/plus signs and return to the prompt. Keep key contents
private. Inspect metadata/key consistency next; generation and all endpoint
certificate/runtime security steps remain pending. No broker restart is required
for this staging step.

The user asked to continue without supplying generation output or exit status.
Verify the resulting file's metadata before its consistency check and CSR.

## Kafka node-key metadata check: filename mismatch

~~~bash
sudo stat -c '%U:%G %a %s %n' /etc/sahha/kafka-pki/kafka-node.key
~~~

sudo permits access to protected staging. stat reads file metadata; -c selects
the quoted output format. %U:%G shows owner:group, %a numeric permissions, %s
the byte count and %n the file name. Expect root:root 600, a nonzero size and
the requested key path. Mode 600 restricts read/write access to root. This
changes nothing and prints no key contents. Inspect supplied output before
checking cryptographic consistency; size alone does not establish key validity.
Node-key metadata and subsequent certificate/security work remain pending.

The user supplied a genpkey command whose output path ended in kafka-node.ke,
generation progress and return to the prompt. Repeated stat checks for
kafka-node.key failed with No such file or directory. Correct the filename
before repeating metadata/key consistency checks; do not regenerate the key.

## Kafka node-key filename correction handoff

~~~bash
sudo mv -n /etc/sahha/kafka-pki/kafka-node.ke /etc/sahha/kafka-pki/kafka-node.key
~~~

sudo permits changing entries in protected staging. mv renames the source file
to the destination path, and -n prevents overwriting an existing destination
file. The first path matches the supplied generation command's .ke suffix; the
second is the intended .key name. Within this directory the operation preserves
the key contents and existing file ownership/permissions. Expect no output and
return to the prompt. Because -n can silently skip an existing destination,
inspect file metadata afterwards before treating the correction as verified.
Rename outcome, source/key metadata and cryptographic validity remain pending.

The user acknowledged the instructions without supplying output. Verify the
intended destination before treating the filename correction as complete.

## Kafka node-key metadata verified at the corrected path

~~~bash
sudo stat -c '%U:%G %a %s %n' /etc/sahha/kafka-pki/kafka-node.key
~~~

sudo permits protected-directory access. stat reads metadata; -c selects the
quoted format. %U:%G is owner:group, %a numeric permissions, %s byte size and
%n the file name. Expect root:root 600, a nonzero size and the intended .key
path. This changes nothing and prints no key contents. Corrected-path existence
and metadata remain pending supplied output; check key consistency afterwards.

The user confirmed root:root 600 and nonzero size for kafka-node.key. Corrected
path existence and expected metadata pass; the exact byte count was not supplied.
Key consistency and certificate issuance remain pending.

## Kafka node-key consistency verified

~~~bash
sudo openssl pkey -in /etc/sahha/kafka-pki/kafka-node.key -check -noout
~~~

sudo permits reading the protected key. openssl pkey processes keys; -in
selects the existing node-key file. -check tests the consistency of its public
and private components, and -noout suppresses encoded key output. No -text
option is used and the file is not modified. Expect Key is valid and return
to the prompt. Inspect the result before creating a certificate request;
consistency and all remaining certificate/runtime security work are pending.

Reference: [OpenSSL 3.0 pkey options](https://docs.openssl.org/3.0/man1/openssl-pkey/).

The user reported valid for this check. Node-key consistency passes alongside
the confirmed corrected-path ownership/mode. CSR and certificate creation remain
pending.

## Kafka certificate signing request creation handoff

~~~bash
sudo openssl req -new -sha256 -key /etc/sahha/kafka-pki/kafka-node.key -subj '/CN=sahha-kafka-node' -addext 'subjectAltName=DNS:localhost,IP:127.0.0.1,IP:::1' -out /etc/sahha/kafka-pki/kafka-node.csr
~~~

sudo permits access to protected staging. openssl req -new creates a CSR;
-sha256 selects its signature digest, and -key selects the existing node key
without replacing it. -subj supplies the descriptive CN without interactive name
questions. -addext requests subject alternative names (SANs): DNS:localhost,
IPv4 loopback 127.0.0.1 and IPv6 loopback ::1. IP:::1 is the IP: type prefix
followed by ::1. -out writes the request to kafka-node.csr in default PEM format.

The request contains the public key, identity and requested SANs, signed with
the node key; it contains no private key. These names cover intended local TLS
connections while keeping hostname verification enabled. Leaf constraints and
signing/TLS key usages will be set explicitly when the CA issues the certificate.
Expect no output and return to the prompt. CSR creation/signature inspection,
CA issuance and all Kafka runtime security work remain pending user evidence.

References: [OpenSSL 3.0 req](https://docs.openssl.org/3.0/man1/openssl-req/),
[Subject alternative names](https://docs.openssl.org/3.0/man5/x509v3_config/#subject-alternative-name).

The user continued without supplying CSR creation output or exit status.
Verify the existing request before issuing a certificate.

## Kafka certificate request verified

~~~bash
sudo openssl req -in /etc/sahha/kafka-pki/kafka-node.csr -noout -verify -subject
~~~

sudo permits protected-directory access. openssl req handles certificate
requests; -in selects the existing CSR. -noout suppresses encoded request
output, -verify checks its self-signature against the included public key,
and -subject displays its common name. Expect a successful request-signature
verification message and subject=CN = sahha-kafka-node, then return to the
prompt. The command changes nothing. This verifies the CSR signature/name;
it does not issue a certificate or validate its SANs. Inspect the result before
CA signing and inspect SANs in the resulting certificate. Request verification,
certificate issuance and broker runtime security remain pending user evidence.

Reference: [OpenSSL 3.0 req options](https://docs.openssl.org/3.0/man1/openssl-req/).

The user confirmed successful request-signature verification and subject
CN=sahha-kafka-node. CSR existence, signature and inspected name pass.

## Kafka endpoint certificate issuance handoff

~~~bash
sudo openssl req -in /etc/sahha/kafka-pki/kafka-node.csr -verify -CA /etc/sahha/kafka-pki/ca.crt -CAkey /etc/sahha/kafka-pki/ca.key -sha256 -days 365 -copy_extensions copy -addext 'basicConstraints=critical,CA:FALSE' -addext 'keyUsage=critical,digitalSignature,keyEncipherment' -addext 'extendedKeyUsage=serverAuth,clientAuth' -addext 'subjectKeyIdentifier=hash' -addext 'authorityKeyIdentifier=keyid,issuer' -out /etc/sahha/kafka-pki/kafka-node.crt
~~~

sudo permits protected PKI access. openssl req processes the existing CSR selected
by -in; -verify checks its signature before output. -CA selects the issuer
certificate and implies X.509 certificate output; -CAkey selects its matching
private signing key. -sha256 selects the certificate signature digest; -days 365
sets its lifetime to one year, requiring renewal before expiry. -copy_extensions
copy retains this controlled CSR's local DNS/IP SANs.

The -addext options explicitly set critical CA:FALSE, critical digitalSignature/
keyEncipherment usage, serverAuth/clientAuth extended usages, a subject-key hash
identifier and the issuing CA's key/issuer identifier. The combined broker/
controller acts as both TLS server and client; the endpoint certificate receives
no CA signing rights. These overrides also replace any inherited v3_ca defaults.
-out writes kafka-node.crt. Existing private keys are read and retained.

Expect Certificate request self-signature verify OK and return to the prompt.
Inspect the resulting public certificate's issuer, dates, SANs and usages, then
verify its chain, server/client purposes and addresses on the VM. No TLS listener
or Kafka authentication changes are made by certificate issuance.

Command validation: reviewed OpenSSL 3.0 docs and 3.0.13 req source. A disposable
local OpenSSL 3.5.4 check with RSA 2048 test keys and a v3_ca-style default
configuration passed issuance, CA:FALSE override, all three SANs, strict TLS
server/client checks and wrong-hostname denial. Temporary files were removed.
This does not establish VM issuance under OpenSSL 3.0.13; VM results and runtime
installation remain pending.

References: [OpenSSL 3.0 req](https://docs.openssl.org/3.0/man1/openssl-req/),
[X.509 extensions](https://docs.openssl.org/3.0/man5/x509v3_config/),
[OpenSSL 3.0.13 req source](https://github.com/openssl/openssl/blob/openssl-3.0.13/apps/req.c).

The user confirmed the expected issuance-command result. Inspect the resulting
certificate on the VM before treating its contents or chain as verified.

## Kafka endpoint certificate inspection checkpoint

~~~bash
sudo openssl x509 -in /etc/sahha/kafka-pki/kafka-node.crt -noout -subject -issuer -dates -ext basicConstraints,keyUsage,extendedKeyUsage,subjectAltName
~~~

sudo permits protected-directory access. openssl x509 handles certificates;
-in selects kafka-node.crt and -noout suppresses encoded certificate output.
-subject prints its identity, -issuer its signing CA and -dates its validity
period. -ext selects CA status, cryptographic usages, TLS roles and DNS/IP SANs.
Expect CN=sahha-kafka-node issued by CN=Sahha Kafka Demo CA, dates 365 days apart,
critical CA:FALSE, critical Digital Signature/Key Encipherment, TLS Web Server
Authentication/TLS Web Client Authentication and SANs localhost, 127.0.0.1 and
IPv6 loopback (often displayed as 0:0:0:0:0:0:0:1). Extension order can vary.

The command changes nothing and displays only public certificate information.
On 2026-10-12 the user supplied matching output: subject CN=sahha-kafka-node,
issuer CN=Sahha Kafka Demo CA, validity 2026-10-12 02:39:13 through
2027-10-12 02:39:13 GMT, SANs localhost/127.0.0.1/::1, critical CA:FALSE and
Digital Signature/Key Encipherment, TLS server/client extended usages. These
certificate contents pass inspection. Cryptographic chain, purpose/address
verification and all runtime TLS/authentication work remain pending.

Reference: [OpenSSL 3.0 x509 options](https://docs.openssl.org/3.0/man1/openssl-x509/).

## Kafka certificate chain and localhost server identity (user-confirmed)

The user resumed deployment on 2026-10-17. Resume with this read-only check;
do not regenerate existing keys/certificates or reformat Kafka storage.

~~~bash
sudo openssl verify -x509_strict -CAfile /etc/sahha/kafka-pki/ca.crt -purpose sslserver -verify_hostname localhost /etc/sahha/kafka-pki/kafka-node.crt
~~~

sudo allows access to the private PKI directory. openssl verify validates the
certificate chain. -x509_strict enables stricter X.509 checks; -CAfile supplies
the public Sahha CA as a trusted issuer for this command. It does not by itself
disable other default trust sources. -purpose sslserver checks
the certificate's suitability for a TLS server, and -verify_hostname localhost
checks the requested DNS identity against its SANs. The final path selects the
issued endpoint certificate. No configuration, key, certificate or trust store
is changed. Expect /etc/sahha/kafka-pki/kafka-node.crt: OK. On 2026-10-17 the user
confirmed the expected correct result; full command output was not pasted.
Strict chain, server-purpose and localhost identity checks pass from that
confirmation. Separate IPv4, IPv6, client-purpose and negative-name checks follow.

Reference: [OpenSSL 3.0 verification options](https://docs.openssl.org/3.0/man1/openssl-verification-options/).

## Kafka certificate IPv4 loopback identity (user-confirmed)

~~~bash
sudo openssl verify -x509_strict -CAfile /etc/sahha/kafka-pki/ca.crt -purpose sslserver -verify_ip 127.0.0.1 /etc/sahha/kafka-pki/kafka-node.crt
~~~

sudo permits access to the protected PKI directory; openssl verify validates
the certificate chain and current validity. -x509_strict enables strict X.509
checks and -CAfile supplies our public CA as a trusted issuer. -purpose sslserver
checks permitted TLS server use. -verify_ip 127.0.0.1 requires this exact IP
address in the certificate's IP SAN entries; the final path selects the Kafka
endpoint certificate. This covers clients configured with a numeric loopback
address rather than localhost. It reads certificate files and makes no runtime
connection or configuration change. Expect
/etc/sahha/kafka-pki/kafka-node.crt: OK. On 2026-10-17 the user confirmed the
expected correct result; full output was not pasted. The IPv4 identity check
passes from that confirmation; runtime TLS remains pending.

Reference: [OpenSSL 3.0 IP identity verification](https://docs.openssl.org/3.0/man1/openssl-verification-options/#verification-options).

## Kafka certificate IPv6 loopback identity (user-confirmed)

~~~bash
sudo openssl verify -x509_strict -CAfile /etc/sahha/kafka-pki/ca.crt -purpose sslserver -verify_ip ::1 /etc/sahha/kafka-pki/kafka-node.crt
~~~

sudo provides protected-directory access. openssl verify checks the chain and
validity; -x509_strict applies strict certificate rules, -CAfile supplies our
trusted CA and -purpose sslserver checks permitted TLS server use. -verify_ip ::1
checks the IPv6 loopback IP SAN. The final path selects the node certificate.
This covers an IPv6 localhost connection and is a read-only certificate-file
check. Expect /etc/sahha/kafka-pki/kafka-node.crt: OK. On 2026-10-17 the user
confirmed the expected correct result; full output was not pasted. The IPv6
identity check passes from that confirmation. Client-purpose and negative-name
checks follow; runtime TLS remains pending.

Reference: [OpenSSL 3.0 IP identity verification](https://docs.openssl.org/3.0/man1/openssl-verification-options/#verification-options).

## Kafka certificate TLS client purpose (user-confirmed)

~~~bash
sudo openssl verify -x509_strict -CAfile /etc/sahha/kafka-pki/ca.crt -purpose sslclient /etc/sahha/kafka-pki/kafka-node.crt
~~~

sudo grants protected-directory access. openssl verify checks the chain and
validity, -x509_strict applies strict certificate rules and -CAfile supplies our
trusted public CA. -purpose sslclient checks that certificate extensions permit
TLS client authentication: its extended usage must allow clientAuth and its key
usage must permit digital signatures and/or key agreement. The final path selects
the existing node certificate. This is a read-only certificate-purpose check;
it is not a live mutual-TLS handshake or application client credential setup.
Expect /etc/sahha/kafka-pki/kafka-node.crt: OK. On 2026-10-17 the user confirmed
the expected correct result; full output was not pasted. The client-purpose
check passes from that confirmation. The negative-name check follows.

Reference: [OpenSSL 3.0 TLS client-purpose checks](https://docs.openssl.org/3.0/man1/openssl-verification-options/#checks-implied-by-specific-predefined-policies).

## Incorrect Kafka hostname rejection (user-confirmed expected error)

~~~bash
sudo openssl verify -x509_strict -CAfile /etc/sahha/kafka-pki/ca.crt -purpose sslserver -verify_hostname wrong-host.invalid /etc/sahha/kafka-pki/kafka-node.crt
~~~

sudo grants protected-directory access; openssl verify checks the chain and
validity. -x509_strict enables strict checks, -CAfile supplies our trusted CA and
-purpose sslserver checks permitted TLS server use. -verify_hostname selects
wrong-host.invalid, which is absent from the inspected certificate SANs and
subject. The final path selects the existing node certificate. This reads files
only and does not resolve or contact that hostname. Expect hostname mismatch,
verification failed and a nonzero exit status; that rejection is the intended
successful outcome of this negative test. Do not treat unrelated access,
missing-file or validity errors as a passing result. On 2026-10-17 the user
confirmed the expected error; the raw error message was not pasted. Record this
as user confirmation without independently asserting the exact diagnostic text.
Runtime TLS/authentication configuration is still not installed by these checks.

Reference: [OpenSSL 3.0 hostname verification](https://docs.openssl.org/3.0/man1/openssl-verification-options/#verification-options).

## PKI ownership and permissions before runtime installation (verified output)

~~~bash
sudo stat -c '%U:%G %a %n' /etc/sahha/kafka-pki /etc/sahha/kafka-pki/{ca.key,kafka-node.key,ca.crt,kafka-node.crt}
~~~

Run this single line in the Ubuntu Bash SSH terminal. sudo permits traversal
of the protected directory; stat reads metadata and -c specifies its display
format. %U:%G prints owner:group, %a numeric mode and %n the path. Bash expands
the braces into the four named file paths. This prints no key or certificate
contents and changes nothing. Expect root:root 700 on the directory and
root:root 600 on ca.key and kafka-node.key. Public certificate files may have
mode 600 or 644 while remaining under the protected directory; inspect the
actual output. Do not recursively grant the Kafka account access to this PKI
directory: its CA signing key stays root-only. Separate runtime node credentials
and public trust files will be prepared after inspection.

The user supplied the following VM output on 2026-10-17:

~~~text
root:root 700 /etc/sahha/kafka-pki
root:root 600 /etc/sahha/kafka-pki/ca.key
root:root 600 /etc/sahha/kafka-pki/kafka-node.key
root:root 644 /etc/sahha/kafka-pki/ca.crt
root:root 644 /etc/sahha/kafka-pki/kafka-node.crt
~~~

Directory access and private-key modes pass. Public certificates are readable
only after traversing the root-only staging directory. Leave these modes intact.

## Kafka runtime TLS directory creation handoff

~~~bash
sudo install -d -o root -g kafka -m 750 /etc/kafka/tls
~~~

sudo permits writing under /etc. install -d creates the directory and any missing
parents; -o root sets the target owner, -g kafka sets its group and -m 750 gives
root read/write/traverse access, the Kafka group read/traverse access and other
users no access. Root manages runtime TLS files while Kafka can read them.
If the target directory exists, install applies the requested metadata without
replacing its contents. This step creates no credentials, copies no CA signing
key and changes no running broker settings. Expect no output and return to the
prompt; creation and metadata verification remain pending user evidence.

The user advanced after this command on 2026-10-17 without supplying output.
Inspect the actual directory metadata next before treating it as verified.

## Kafka runtime TLS directory metadata (user-confirmed)

~~~bash
sudo stat -c '%U:%G %a %n' /etc/kafka/tls
~~~

sudo permits access through the protected Kafka configuration path; stat reads
directory metadata. -c sets the display format, %U:%G prints owner:group, %a
prints numeric permissions and %n prints the path. Expect
root:kafka 750 /etc/kafka/tls: root has full access, the Kafka group can list
and traverse the directory and other users have no access. No file contents
are displayed or changed. On 2026-10-17 the user confirmed the expected
root:kafka 750 result; raw output was not pasted. Directory metadata passes from
that confirmation. Runtime node credentials and public trust material follow.

## Public CA certificate installation handoff for Kafka runtime use

~~~bash
sudo install -o root -g kafka -m 640 /etc/sahha/kafka-pki/ca.crt /etc/kafka/tls/ca.crt
~~~

sudo permits reading the protected source directory and writing to the runtime
directory. install copies the file and sets destination metadata: -o root gives
root ownership, -g kafka sets the group and -m 640 gives root read/write access,
the Kafka group read access and other users no access. The first path is the
existing public CA certificate and the second is its runtime destination.
The source is retained; no CA private key is copied. The runtime public
certificate will be used in Kafka's explicit TLS trust configuration, which is
still pending. This copy alone does not activate TLS or change the broker's
configured trust. Expect no output and return to the prompt. VM copy completion,
destination metadata and readback remain pending user evidence.

Reference: [Apache Kafka 4.3 TLS configuration and CA trust](https://kafka.apache.org/43/security/encryption-and-authentication-using-ssl/).

The user advanced after the installation command on 2026-10-17 without supplying
output. Verify the actual destination metadata next.

## Runtime CA certificate metadata (user-confirmed)

~~~bash
sudo stat -c '%U:%G %a %n' /etc/kafka/tls/ca.crt
~~~

sudo permits access through the protected Kafka directory; stat reads metadata
and -c specifies its display format. %U:%G prints owner:group, %a prints numeric
permissions and %n prints the path. Expect root:kafka 640 /etc/kafka/tls/ca.crt:
root can read/write, the Kafka group can read and other users have no access.
This checks file existence and metadata without displaying its contents or
changing anything. On 2026-10-17 the user confirmed the expected root:kafka 640
result; raw output was not supplied. Runtime metadata passes from that
confirmation. Certificate readback remains pending; no configured Kafka trust
or active TLS listener is claimed.

## Public CA certificate readback as the Kafka account (user-confirmed)

~~~bash
sudo -u kafka openssl x509 -in /etc/kafka/tls/ca.crt -noout -subject -issuer
~~~

sudo -u kafka runs the command as the Kafka OS account rather than root, testing
its effective access through the directory and to the certificate file. openssl
x509 parses the public certificate selected by -in; -noout suppresses the PEM
certificate block, -subject prints its identity and -issuer prints its issuer.
Expect subject=CN = Sahha Kafka Demo CA and issuer=CN = Sahha Kafka Demo CA;
whitespace around equals signs may vary. The command reads only public material
and changes nothing. Matching names do not constitute a new self-signature or
live TLS verification. On 2026-10-17 the user confirmed the expected readback;
raw output was not pasted. Effective Kafka-account read access and parsing pass
from that confirmation. The prior source CA self-signature and certificate-chain
checks remain separate evidence.

Reference: [OpenSSL 3.0 certificate printing options](https://docs.openssl.org/3.0/man1/openssl-x509/#certificate-printing-options).

## Existing node identity packaged into PKCS#12 (user-confirmed export)

~~~bash
sudo openssl pkcs12 -export -inkey /etc/sahha/kafka-pki/kafka-node.key -in /etc/sahha/kafka-pki/kafka-node.crt -certfile /etc/sahha/kafka-pki/ca.crt -name sahha-kafka-node -out /etc/sahha/kafka-pki/kafka-node.p12
~~~

sudo permits access to root-only PKI staging. openssl pkcs12 handles the PKCS#12
container format; -export creates a keystore. -inkey selects the existing node
private key, -in selects its signed certificate and -certfile adds the public CA
certificate to the chain. -name assigns alias sahha-kafka-node; -out writes the
keystore under the existing root-only directory. The source keys/certificates
are retained; the CA private signing key is not an input or part of the output.
Kafka/Java supports PKCS#12 key stores; runtime location/type/password settings
will be configured later. This is staging, not active broker configuration.

Expect Enter Export Password: and Verifying - Enter Export Password: prompts.
Enter the same strong unique password twice; characters are not echoed. Store
the password privately for later protected Kafka configuration and do not send
it in chat or place it in command arguments/history. Successful export normally
returns to the prompt without further output. On 2026-10-17 the user confirmed
the expected export completion; no raw output or password was supplied. Metadata,
cryptographic readback, Java inspection and runtime installation remain pending
VM evidence. Keep a single export password; do not add -twopass or legacy mode.

Validation: reviewed the OpenSSL 3.0 documentation. Disposable synthetic RSA 2048
material with local OpenSSL 3.6.0 and Java 21 passed PKCS#12 export, OpenSSL
integrity read, Java PrivateKeyEntry, alias, chain length two and wrong-password
rejection. Test material was removed; only private validation metadata remains
at infrastructure/.state/kafka-tls-validation/pkcs12-export-validation.json.
A scoped test configuration bypassed a stale Windows OPENSSL_CONF; global
environment and VM state were not changed. These local checks are separate from
the VM export confirmation and do not establish VM inspection or live Kafka TLS.

References: [OpenSSL 3.0 PKCS#12 export options](https://docs.openssl.org/3.0/man1/openssl-pkcs12/#pkcs12-output-export-options),
[Kafka 4.3 TLS keystore formats](https://kafka.apache.org/43/security/encryption-and-authentication-using-ssl/).

## Staged PKCS#12 integrity/structure inspection (user-confirmed)

~~~bash
sudo openssl pkcs12 -in /etc/sahha/kafka-pki/kafka-node.p12 -info -noout
~~~

sudo permits root-only staging access. openssl pkcs12 reads the container selected
by -in. -info prints structure, algorithms and iteration information; -noout
suppresses all certificate/private-key output while retaining input integrity
verification. Enter the same keystore password at Enter Import Password:; do not
send the password in chat or add it as a literal command argument. Expect MAC
and algorithm details, two Certificate bag entries and a Shrouded Keybag entry,
then return to the prompt without verification/decryption errors. Exact algorithm
formatting can vary. Output is a container summary, not key material. The command
does not modify the keystore, export a decrypted key or configure Kafka.
On 2026-10-17 the user confirmed the expected summary and successful completion;
raw output was not pasted. Integrity/structure inspection passes from that
confirmation. Metadata, Java inspection and runtime installation follow. This
check does not replace certificate-chain or live TLS verification.

Reference: [OpenSSL 3.0 PKCS#12 parsing options](https://docs.openssl.org/3.0/man1/openssl-pkcs12/#pkcs12-input-parsing-options).

## Staged keystore Java inspection (user-confirmed)

~~~bash
sudo keytool -list -v -storetype PKCS12 -keystore /etc/sahha/kafka-pki/kafka-node.p12 -alias sahha-kafka-node
~~~

sudo permits root-only staging access. keytool is Java's keystore utility; -list
reads entry information and -v includes public certificate details. -storetype
PKCS12 explicitly selects the format, -keystore selects the staged file and
-alias selects sahha-kafka-node. Enter the existing export password at the hidden
Enter keystore password: prompt; keep it out of command arguments and chat.
Expect Alias name: sahha-kafka-node, Entry type: PrivateKeyEntry and Certificate
chain length: 2. The first certificate should identify CN=sahha-kafka-node issued
by CN=Sahha Kafka Demo CA, and the second should identify the CA. Formatting and
localised labels may vary. The command lists public certificate metadata without
printing private-key contents or changing the keystore. This establishes Java
recognition of the staged identity, not a live TLS handshake. On 2026-10-17 the
user confirmed the expected alias, PrivateKeyEntry and chain length two; raw
listing output was not supplied. Java inspection passes from that confirmation;
runtime installation and ownership/access checks follow.

Reference: [Oracle Java 21 keytool listing options](https://docs.oracle.com/en/java/javase/21/docs/specs/man/keytool.html#commands-for-displaying-data).

## Node keystore installation handoff (runtime destination later found missing)

~~~bash
sudo install -o root -g kafka -m 640 /etc/sahha/kafka-pki/kafka-node.p12 /etc/kafka/tls/kafka-node.p12
~~~

sudo grants protected source/destination access. install copies the encrypted
keystore and sets its destination metadata: -o root assigns ownership, -g kafka
assigns the service group and -m 640 grants root read/write and the Kafka group
read access, with no access for other users. The first path is the verified
staging keystore; the last is the runtime destination. The original is retained;
the file is copied without decrypting its contents or prompting for its password.
Expect no output and return to the prompt. On 2026-10-17 the user confirmed this
installation was done; raw output was not supplied. Runtime metadata/effective
access and broker configuration remain pending; this copy alone does not enable
TLS or grant service credentials/ACLs.

Subsequent supplied stat output reports the runtime keystore path does not exist.
The earlier acknowledgement is not sufficient evidence of successful installation;
diagnose the actual source/destination state below before retrying this copy.

## Runtime node keystore verification batch (first command failed)

The previously prepared verification batch was:

~~~bash
sudo stat -c '%U:%G %a %n' /etc/kafka/tls/kafka-node.p12
sudo cmp /etc/sahha/kafka-pki/kafka-node.p12 /etc/kafka/tls/kafka-node.p12
sudo -u kafka env --chdir=/var/lib/kafka keytool -list -v -storetype PKCS12 -keystore /etc/kafka/tls/kafka-node.p12 -alias sahha-kafka-node
~~~

1. stat checks the installed file's existence, owner/group and permissions.
   Expect root:kafka 640 /etc/kafka/tls/kafka-node.p12, allowing root to manage
   the file and Kafka's group to read it while excluding other users.
2. cmp checks that installation preserved the verified staging keystore byte
   for byte. Expect no output and return to the prompt; differences/errors need
   review before broker configuration.
3. keytool reads the runtime copy as the actual Kafka OS account, using the
   service's working directory. This checks effective access and Java recognition
   of the installed identity. Enter the existing password at the hidden prompt.
   Expect alias sahha-kafka-node, PrivateKeyEntry and certificate chain length 2.

No private-key contents are printed and no files/configuration are changed.
The user supplied this failure from the first command on 2026-10-17:

~~~text
stat: cannot statx '/etc/kafka/tls/kafka-node.p12': No such file or directory
~~~

Stop this verification batch here. No comparison or runtime Java-access result
is verified. The error does not establish why the file is missing or whether
the staged keystore still exists; inspect those states without regenerating keys.

## Missing runtime keystore diagnostics (supplied output identifies .p1 mismatch)

Run all three independent read-only diagnostics in the Ubuntu SSH terminal and
provide their actual outputs, including missing-path errors if any:

~~~bash
sudo stat -c '%U:%G %a %s %n' /etc/sahha/kafka-pki/kafka-node.p12
sudo stat -c '%U:%G %a %n' /etc/kafka/tls
sudo find /etc/sahha/kafka-pki /etc/kafka/tls -maxdepth 1 -type f -printf '%p\n'
~~~

1. The first command checks whether the staging keystore exists and reports its
   owner/group, mode and byte size. A valid existing export should have a nonzero
   size; preserve any error output so the source state can be established.
2. The second command checks the runtime directory. The previously confirmed
   expected metadata is root:kafka 750 /etc/kafka/tls; report any missing-path
   error or changed metadata rather than recreating it blindly.
3. The third command lists regular file paths directly within both directories,
   allowing filename mismatches to be identified. It displays filenames only,
   not key/certificate contents. Missing-directory errors are useful evidence.

No keystore passwords are needed for these diagnostics. On 2026-10-17 the user
supplied staging metadata root:root 600, 5780 bytes, and runtime directory
metadata root:kafka 750. The file listing contains:

~~~text
/etc/sahha/kafka-pki/kafka-node.p12
/etc/kafka/tls/ca.crt
/etc/kafka/tls/kafka-node.p1
~~~

The runtime .p1 name differs from the expected .p12 path. Its contents have not
been inspected. Other existing PKI files, including ca.ke, remain untouched in
the protected source directory. Install the previously verified staging file
at the intended runtime path rather than renaming an unverified file or issuing
new keys/certificates.

## Correctly named runtime keystore installation/access (verified VM output)

~~~bash
sudo install -o root -g kafka -m 640 /etc/sahha/kafka-pki/kafka-node.p12 /etc/kafka/tls/kafka-node.p12
sudo stat -c '%U:%G %a %s %n' /etc/kafka/tls/kafka-node.p12
sudo -u kafka env --chdir=/var/lib/kafka keytool -list -v -storetype PKCS12 -keystore /etc/kafka/tls/kafka-node.p12 -alias sahha-kafka-node
~~~

1. install copies the existing verified staging keystore to the intended .p12
   name with root:kafka ownership and mode 640. Expect no output and return to
   the prompt. Existing staging material and the differently named .p1 remain.
2. stat checks destination permissions and size. Expect
   root:kafka 640 5780 /etc/kafka/tls/kafka-node.p12, matching the source size.
3. keytool checks effective runtime read access and Java recognition as kafka
   from its own working directory. Enter the existing password privately.
   Expect alias sahha-kafka-node, PrivateKeyEntry and certificate chain length 2.

Only the first command installs a file; the other two are read-only. No private
key is printed, no CA signing key is copied and no Kafka configuration/restart
is performed. The user supplied successful results on 2026-10-17:

- Runtime metadata: root:kafka 640, 5780 bytes at the intended .p12 path.
- Java readback as kafka: alias sahha-kafka-node, PrivateKeyEntry, chain length 2.
- Node owner/issuer and CA owner/issuer match the existing Sahha node/CA. Both
  keys are RSA 4096 with SHA256withRSA signatures. Node validity is
  2026-10-12 02:39:13 to 2027-10-12 02:39:13 UTC; CA validity is
  2026-10-12 02:08:19 to 2036-10-09 02:08:19 UTC.
- Node SANs are localhost/127.0.0.1/::1, with CA:false, serverAuth/clientAuth
  and DigitalSignature/Key_Encipherment. CA constraints are CA:true/pathlen:0
  with Key_CertSign/Crl_Sign. Node authority-key identifier matches the CA's.

Public SHA-256 fingerprints from the supplied Java listing:

~~~text
node: 0F:A1:DE:6C:E0:01:A6:9F:E4:0E:7C:5A:FF:EB:3B:43:2E:B9:32:61:B7:AB:64:63:15:C0:70:0C:2F:98:B6:D8
CA:   0B:7C:EF:63:1B:6E:25:D1:4D:E1:00:7D:20:7B:5E:5E:B7:D6:F1:AE:2A:B3:DC:5C:15:4E:EC:4E:21:26:A1:96
~~~

The corrected runtime identity is installed and readable by Kafka's account.
This is not yet evidence of a live TLS listener, SCRAM login or ACL enforcement.

## Broker settings, service state and configuration backup (verified VM output)

~~~bash
sudo grep -E '^[[:space:]]*(process\.roles|node\.id|listeners|advertised\.listeners|listener\.security\.protocol\.map|inter\.broker\.listener\.name|controller\.listener\.names|controller\.quorum\.bootstrap\.servers|log\.dirs)=' /etc/kafka/server.properties
sudo systemctl show kafka -p ActiveState -p SubState -p MainPID -p NRestarts
sudo stat -c '%U:%G %a %n' /etc/kafka/server.properties /etc/kafka/server.properties.before-auth
~~~

1. The allowlisted grep reads process/node, listener/quorum and data-directory
   settings without selecting passwords or JAAS secrets. Expect the existing
   combined node 1 and loopback broker/controller ports 9092/9093. Review actual
   values and duplicate/malformed entries before constructing security settings.
2. systemctl show reports current activity, PID and restart count without printing
   process arguments or logs. Expect active/running and a nonzero MainPID; inspect
   the actual restart count rather than assuming it is zero.
3. stat verifies that active configuration and the retained before-auth backup
   exist with protected metadata. Expect root:kafka 640 for both; review any
   differences or missing-file errors before editing. Earlier backup byte equality
   was user-confirmed separately.

All three commands are read-only. On 2026-10-17 supplied VM output confirms:

- process.roles=broker,controller; node.id=1; log.dirs=/var/lib/kafka/data.
- controller.quorum.bootstrap.servers=127.0.0.1:9093.
- listeners and advertised.listeners currently include PLAINTEXT at
  127.0.0.1:9092 and CONTROLLER at 127.0.0.1:9093; both map to PLAINTEXT.
- inter.broker.listener.name=PLAINTEXT and controller.listener.names=CONTROLLER.
- Kafka active/running with MainPID 709 and NRestarts 0.
- Active server.properties and its before-auth backup are root:kafka 640.

Kafka 4.3 supports PKCS12 keystores and PEM trust files; the already installed CA
certificate can be used as explicit PEM trust material once settings are prepared.
Keep the broker on its current configuration until complete security settings and
credentials are ready; no TLS/SCRAM/ACL activation occurs during this batch.

References: [Kafka 4.3 broker TLS configuration](https://kafka.apache.org/43/configuration/broker-configs/#ssl.truststore.type),
[Kafka 4.3 listener roles](https://kafka.apache.org/43/security/listener-configuration/).

## Protected keystore-password preparation (artifact verified)

Kafka will need the existing keystore password at unattended startup. Prepare a
root-managed file for later DirectoryConfigProvider use; this stores plaintext
secret bytes protected by Linux ownership/permissions. The provider will be
restricted to the selected secrets directory when configuration is prepared.

Run these three commands in order; stop if a creation/password check fails:

~~~bash
sudo install -d -o root -g kafka -m 750 /etc/kafka/secrets
sudo python3 -c 'import getpass, grp, os, subprocess; p=getpass.getpass("Existing keystore password: "); assert p, "Keystore password must not be empty"; subprocess.run(["openssl","pkcs12","-in","/etc/kafka/tls/kafka-node.p12","-noout","-passin","stdin"],input=p+"\n",encoding="utf-8",check=True,stdout=subprocess.DEVNULL); d=p.encode("utf-8"); fd=os.open("/etc/kafka/secrets/keystore.password",os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.fchown(fd,0,grp.getgrnam("kafka").gr_gid); assert os.write(fd,d)==len(d), "Incomplete password write"; os.fchmod(fd,0o640); os.fsync(fd); os.close(fd); print("Keystore password verified and saved.")'
sudo stat -c '%U:%G %a %n' /etc/kafka/secrets /etc/kafka/secrets/keystore.password
~~~

1. Create a root-managed secrets directory readable/traversable by Kafka's group.
   Expect no output. Group/other users cannot modify its contents.
2. Enter the existing keystore password at the hidden prompt. The command checks
   the PKCS#12 with OpenSSL using password input through stdin, then creates a
   new secret file exclusively and saves exact UTF-8 bytes without a newline.
   It assigns root:kafka 640 and syncs the file. Expect only
   Keystore password verified and saved. Wrong/empty passwords abort before file
   creation; an existing file is not overwritten. Do not send the password.
3. Expect root:kafka 750 /etc/kafka/secrets and
   root:kafka 640 /etc/kafka/secrets/keystore.password.

Only filesystem preparation is performed. The running broker configuration,
storage and keystore are unchanged. The original creation output was not supplied;
subsequent Java readback verified the saved password works, and the latest VM stat
on 2026-10-18 verifies root:kafka 750 on the directory and root:kafka 640 on the
password file. The protected artifact is now verified from those actual results.
Local synthetic validation checked correct/wrong/empty inputs, exact byte storage,
no password printing, and existing-file preservation using an actual disposable
PKCS#12. POSIX ownership/mode calls were mocked on Windows; Linux verification
must use the supplied VM stat result. Test material was removed; metadata is at
infrastructure/.state/kafka-tls-validation/password-store-validation.json.

Reference: [Kafka 4.3 configuration providers](https://kafka.apache.org/43/configuration/configuration-providers/).

## Password-file access, backup and SCRAM inventory (verified VM output)

Run these three read-only commands in the Ubuntu SSH terminal:

~~~bash
sudo -u kafka env --chdir=/var/lib/kafka keytool -list -v -storetype PKCS12 -keystore /etc/kafka/tls/kafka-node.p12 -storepass:file /etc/kafka/secrets/keystore.password -alias sahha-kafka-node
sudo cmp /etc/kafka/server.properties /etc/kafka/server.properties.before-auth
sudo -u kafka env --chdir=/var/lib/kafka LOG_DIR=/var/log/kafka /opt/kafka_2.13-4.3.1/bin/kafka-configs.sh --bootstrap-server 127.0.0.1:9092 --describe --entity-type users
~~~

1. Have Java read the saved password as Kafka's OS account, checking file-based
   access needed for unattended startup. Expect alias sahha-kafka-node,
   PrivateKeyEntry, chain length 2 and no keystore-password prompt or integrity
   warning. This does not prove a live TLS listener or private-key use by Kafka.
2. Compare the active configuration with the retained backup before future edits.
   Expect no output and the shell prompt to return if their bytes match. A
   difference or missing file requires review; do not overwrite the backup.
3. Inventory existing SCRAM users so later provisioning preserves current
   identities. Expect no user entries if none exist, otherwise user names with
   credential mechanisms/iterations. Passwords and hashes are not printed.
   The running broker still uses its existing loopback PLAINTEXT configuration.

Supplied VM output on 2026-10-18 confirms all three checks: Java reads the saved
password without prompting and reports the expected node alias/PrivateKeyEntry,
chain length 2, identities, usages and fingerprints; cmp prints no differences;
the user inventory completes with no entries or errors. No SCRAM credentials are
listed. Effective password-file access is verified; exact Linux ownership/modes
were not included and will be checked next. These read-only commands changed no
configuration, credentials, storage or service state.
Do not reformat the initialized Kafka storage to seed credentials.

References: [Java 21 keytool password-file options](https://docs.oracle.com/en/java/javase/21/docs/specs/man/keytool.html#common-command-options),
[Kafka 4.3 SCRAM credential management](https://kafka.apache.org/43/security/authentication-using-sasl/#authentication-using-saslscram),
[Apache Kafka 4.3 ConfigCommand source](https://raw.githubusercontent.com/apache/kafka/4.3/core/src/main/scala/kafka/admin/ConfigCommand.scala).

## Mutual-TLS bootstrap staging (verified VM output; not activated)

Use the existing certificate for an initial mutually authenticated TLS stage on
both loopback listeners. It permits later SCRAM credential provisioning through
an authenticated encrypted connection. StandardAuthorizer denies access without
ACLs; only User:CN=sahha-kafka-node is initially a superuser. Application access
will subsequently use per-service SCRAM over SASL_SSL with scoped ACLs; apps do
not receive the node private key. This sequence is a deployment decision based
on the supported SSL/listener/authorization features, not a Kafka requirement to
use this exact transition sequence.

Run in order and stop on errors or unexpected metadata:

~~~bash
sudo stat -c '%U:%G %a %n' /etc/kafka/secrets /etc/kafka/secrets/keystore.password
sudo python3 -c 'import grp, os; from pathlib import Path; base=Path("/etc/kafka/server.properties").read_text(); assert base==Path("/etc/kafka/server.properties.before-auth").read_text(), "Active config differs from backup; stop"; patch="listeners=BROKER://127.0.0.1:9092,CONTROLLER://127.0.0.1:9093\nadvertised.listeners=BROKER://127.0.0.1:9092\nlistener.security.protocol.map=BROKER:SSL,CONTROLLER:SSL\ninter.broker.listener.name=BROKER\ncontroller.listener.names=CONTROLLER\nconfig.providers=directory\nconfig.providers.directory.class=org.apache.kafka.common.config.provider.DirectoryConfigProvider\nconfig.providers.directory.param.allowed.paths=/etc/kafka/secrets\nssl.keystore.type=PKCS12\nssl.keystore.location=/etc/kafka/tls/kafka-node.p12\nssl.keystore.password=${directory:/etc/kafka/secrets:keystore.password}\nssl.key.password=${directory:/etc/kafka/secrets:keystore.password}\nssl.truststore.type=PEM\nssl.truststore.location=/etc/kafka/tls/ca.crt\nssl.client.auth=required\nssl.endpoint.identification.algorithm=https\nssl.principal.mapping.rules=DEFAULT\nauthorizer.class.name=org.apache.kafka.metadata.authorizer.StandardAuthorizer\nallow.everyone.if.no.acl.found=false\nsuper.users=User:CN=sahha-kafka-node\n"; keys={x.split("=",1)[0] for x in patch.splitlines()}; data=("\n".join(x for x in base.splitlines() if x.split("=",1)[0].strip() not in keys)+"\n\n# Mutual TLS bootstrap\n"+patch).encode(); fd=os.open("/etc/kafka/server.tls-bootstrap.properties",os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.fchown(fd,0,grp.getgrnam("kafka").gr_gid); assert os.write(fd,data)==len(data), "Incomplete config write"; os.fchmod(fd,0o640); os.fsync(fd); os.close(fd); print("TLS bootstrap configuration staged.")'
sudo -u kafka env --chdir=/var/lib/kafka LOG_DIR=/var/log/kafka /opt/kafka_2.13-4.3.1/bin/kafka-storage.sh info --config /etc/kafka/server.tls-bootstrap.properties
~~~

1. Inspect the secret directory and file without reading the password. Expect
   root:kafka 750 on /etc/kafka/secrets and root:kafka 640 on keystore.password.
2. Create /etc/kafka/server.tls-bootstrap.properties exclusively as root:kafka
   640, preserving all non-replaced settings from the current config. The command
   first requires the current config to match the retained backup. Expect
   TLS bootstrap configuration staged. An existing stage is not overwritten.
   Both listeners map to SSL, client certificates are required, hostname checks
   remain enabled, and PKCS12 keys/PEM CA trust use the bounded password provider.
   Only BROKER://127.0.0.1:9092 is advertised to broker clients.
3. Have the installed Kafka parser inspect the staged configuration and existing
   formatted data as kafka. Expect /var/lib/kafka/data and metadata with cluster
   8GgFebaBSvCO9YkQUXSiNg, node 1 and the existing directory ID, with no problems.
   This is storage info, not format or broker startup. It does not validate a
   live TLS handshake, authorizer behavior or complete runtime readiness.

Supplied VM output on 2026-10-18 verifies root:kafka 750 on the secrets directory
and root:kafka 640 on keystore.password, successful staged-file creation, and
Kafka 4.3.1 parser/storage recognition as kafka. Storage info reports the existing
/var/lib/kafka/data with cluster.id=8GgFebaBSvCO9YkQUXSiNg,
directory.id=VlrLTBNKQYaDtb3NUabsWQ, node.id=1 and version=1, with no problems.
The staged file's actual metadata still requires stat output. Parsing does not
establish live TLS, client authentication or ACL enforcement. The active
server.properties, original backup, keystore and data are unchanged. Prepare
and review the bootstrap CLI configuration before controlled activation.

Local fixture checks passed preservation of node/quorum/data/retention, unique
security replacements, literal secret references, active/backup preservation,
exclusive creation and rejection after base modification. POSIX owner/mode
operations were mocked on Windows. No local Kafka 4.3 parser/runtime result is
claimed. Private evidence is infrastructure/.state/kafka-tls-validation/stage-tls-validation.json.

References: [Kafka 4.3 SSL authentication](https://kafka.apache.org/43/security/encryption-and-authentication-using-ssl/),
[listener roles](https://kafka.apache.org/43/security/listener-configuration/),
[StandardAuthorizer and certificate principals](https://kafka.apache.org/43/security/authorization-and-acls/),
[configuration providers](https://kafka.apache.org/43/configuration/configuration-providers/).

## TLS bootstrap client creation failure (supplied VM traceback)

The 2026-10-18 all-lines reader failed with:

~~~text
ValueError: dictionary update sequence element #3 has length 1; 2 is required
~~~

At least one nonblank/non-comment source line selected by that reader has no
'=' separator. The exact VM line is still unknown. Do not assume a particular
stray token or change source lines without inspection. This failure occurred
before os.open, so this attempt did not create or alter the client file.
No subsequent metadata or diff output was supplied. The previously successful
Kafka parser check is retained; it does not validate this custom Python reader.

## Fragment diagnosis and explicit TLS client creation (verified VM output)

Create the client from known TLS settings rather than attempting to parse all
broker properties using a simplistic reader. The client references the existing
node keystore and protected password provider; it contains no password values.
The node identity is retained for internal/bootstrap use, not application access.

~~~bash
sudo awk 'NF && $0 !~ /^[[:space:]]*[#!]/ && index($0, "=") == 0 {printf "%d:%s\n", NR, $0}' /etc/kafka/server.tls-bootstrap.properties
sudo python3 -c 'import grp, os; data="security.protocol=SSL\nconfig.providers=directory\nconfig.providers.directory.class=org.apache.kafka.common.config.provider.DirectoryConfigProvider\nconfig.providers.directory.param.allowed.paths=/etc/kafka/secrets\nssl.keystore.type=PKCS12\nssl.keystore.location=/etc/kafka/tls/kafka-node.p12\nssl.keystore.password=${directory:/etc/kafka/secrets:keystore.password}\nssl.key.password=${directory:/etc/kafka/secrets:keystore.password}\nssl.truststore.type=PEM\nssl.truststore.location=/etc/kafka/tls/ca.crt\nssl.endpoint.identification.algorithm=https\n".encode(); fd=os.open("/etc/kafka/bootstrap-client.properties",os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.fchown(fd,0,grp.getgrnam("kafka").gr_gid); assert os.write(fd,data)==len(data), "Incomplete client config write"; os.fchmod(fd,0o640); os.fsync(fd); os.close(fd); print("TLS bootstrap client configuration created.")'
sudo stat -c '%U:%G %a %n' /etc/kafka/server.tls-bootstrap.properties /etc/kafka/bootstrap-client.properties
~~~

1. List numbered nonblank/non-comment staged-file lines lacking '='. Expect one
   or more lines that explain the reader failure; actual content requires review.
   This command is read-only and does not inspect the password file.
2. Create /etc/kafka/bootstrap-client.properties exclusively as root:kafka 640
   using explicit SSL, PKCS12 node identity, PEM CA trust, hostname verification
   and bounded DirectoryConfigProvider settings. Expect TLS bootstrap client
   configuration created. Existing client files are not overwritten.
3. Inspect staged broker and client file metadata. Expect root:kafka 640 on both.
   The active broker configuration and original backup are not modified.

Supplied VM output identifies the following source fragments:

~~~text
8:  :9093
10:  //127.0.0.1:9093
12:  ER:PLAINTEXT
~~~

Their contents are consistent with earlier split listener edits. They explain
why the all-lines '=' reader failed; they are not complete intended settings.
The corrected command printed TLS bootstrap client configuration created.
Stat verifies root:kafka 640 on both server.tls-bootstrap.properties and
bootstrap-client.properties. Client artifact creation and metadata now pass;
no live TLS/client authentication, ACL or SCRAM result is established.
Review the stage after removing only these known fragments before activation.

Local validation reproduced the original ValueError before file creation.
Corrected explicit generation passed identity/CA/hostname/provider references,
source preservation and no-overwrite checks. POSIX owner/mode calls were mocked
on Windows; VM stat is still required. Private evidence:
infrastructure/.state/kafka-tls-validation/bootstrap-client-parser-repair-validation.json.

References: [Kafka 4.3 TLS client configuration](https://kafka.apache.org/43/security/encryption-and-authentication-using-ssl/#configuring-kafka-clients),
[configuration providers](https://kafka.apache.org/43/configuration/configuration-providers/).

## Cleaned staged configuration and final diff (verified VM output)

Remove only the three now-identified fragment lines from the separate stage.
The current broker configuration and its original before-auth backup are retained.
Run the cleanup first and stop if its exact-fragment precondition fails.

~~~bash
sudo python3 -c 'from pathlib import Path; p=Path("/etc/kafka/server.tls-bootstrap.properties"); lines=p.read_bytes().splitlines(keepends=True); fragments={b":9093",b"//127.0.0.1:9093",b"ER:PLAINTEXT"}; found=[x.strip() for x in lines if x.strip() in fragments]; assert len(found)==3 and set(found)==fragments, "Expected exactly the three reported fragments; stop"; p.write_bytes(b"".join(x for x in lines if x.strip() not in fragments)); print("Removed the 3 confirmed listener fragments.")'
sudo -u kafka env --chdir=/var/lib/kafka LOG_DIR=/var/log/kafka /opt/kafka_2.13-4.3.1/bin/kafka-storage.sh info --config /etc/kafka/server.tls-bootstrap.properties
sudo diff -u /etc/kafka/server.properties.before-auth /etc/kafka/server.tls-bootstrap.properties
~~~

1. Require each exact reported fragment once, remove those three whole lines,
   and preserve every other byte in the staged file. Expect Removed the 3
   confirmed listener fragments. This does not match valid settings merely
   containing those values and does not edit the original active config/backup.
2. Re-run Kafka storage info as kafka after the staged content change. Expect
   /var/lib/kafka/data and the same cluster 8GgFebaBSvCO9YkQUXSiNg,
   directory VlrLTBNKQYaDtb3NUabsWQ, node 1/version 1, without problems.
   This parses/inspects existing storage; it does not format or start Kafka.
3. Review the full unified diff against server.properties.before-auth. Expect
   removal of the fragment lines and replacement of old listener settings with
   BROKER/CONTROLLER SSL, broker-only advertisement, TLS/provider settings,
   StandardAuthorizer/default deny and the node certificate bootstrap superuser.
   Process/node/quorum/data/retention values must be preserved. Password fields
   should show provider references. A diff exit status of 1 means differences
   were found and is expected; status 2 indicates an error.

Supplied VM output confirms exact removal of all three fragments and refreshed
Kafka parser/storage recognition with the same cluster, directory and node IDs.
The complete supplied unified diff was reviewed: only original listener/fragment
lines are removed and the intended mutual-TLS bootstrap block is added. Other
process/node/quorum/data/internal-topic/retention settings remain unchanged.
The block matches the staged listener, provider, identity/trust, client-auth and
default-deny authorizer design. The reviewed stage is ready for activation;
no live TLS/ACL/SCRAM result is established by the diff or parser output.

Local fixture checks passed exact-fragment removal, byte preservation of all
other content (including listener values, unrelated comments/properties and
secret references), and missing/duplicate rejection without modifying the file.
Temporary fixtures were removed. Private evidence:
infrastructure/.state/kafka-tls-validation/listener-fragment-cleanup-validation.json.

## Initial live TLS quorum check (verified VM output)

Install the reviewed stage and perform a Kafka-only controlled restart. This
briefly interrupts the single-node broker. The existing before-auth backup,
source PKI and formatted data remain available. Run in order and stop on errors;
do not reformat storage or blindly repeat restart attempts if startup fails.

~~~bash
sudo install -o root -g kafka -m 640 /etc/kafka/server.tls-bootstrap.properties /etc/kafka/server.properties
sudo systemctl restart kafka
sudo -u kafka env --chdir=/var/lib/kafka LOG_DIR=/var/log/kafka /opt/kafka_2.13-4.3.1/bin/kafka-metadata-quorum.sh --bootstrap-server 127.0.0.1:9092 --command-config /etc/kafka/bootstrap-client.properties describe --status
~~~

1. Install the reviewed stage at /etc/kafka/server.properties as root:kafka 640.
   Expect no output. This is the active configuration change; the original
   server.properties.before-auth backup is not overwritten.
2. Restart kafka.service so the process loads TLS and StandardAuthorizer settings.
   Expect no output and the prompt to return. Type=exec startup completion alone
   is not application readiness; the following authenticated request is required.
3. Query metadata quorum status through the broker using the prepared SSL client
   properties, node identity, explicit CA trust and hostname verification. This
   can take a few seconds during startup. Expect ClusterId
   8GgFebaBSvCO9YkQUXSiNg, LeaderId 1, MaxFollowerLag 0 and CurrentVoters containing
   node 1 with directory VlrLTBNKQYaDtb3NUabsWQ at CONTROLLER://127.0.0.1:9093.
   LeaderEpoch/HighWatermark may advance; do not require earlier counter values.

The user supplied successful output from the SSL-client quorum request:

~~~text
ClusterId: 8GgFebaBSvCO9YkQUXSiNg
LeaderId: 1
LeaderEpoch: 5
HighWatermark: 44177
MaxFollowerLag: 0
MaxFollowerLagTimeMs: 0
CurrentVoters: node 1, directory VlrLTBNKQYaDtb3NUabsWQ, CONTROLLER://127.0.0.1:9093
CurrentObservers: []
~~~

The live positive TLS AdminClient/quorum check passes with the existing node
identity, CA trust and hostname checking. Individual install/restart outputs were
not pasted, so their exact execution/service state is not independently observed.
Service/socket stability and explicit missing-client-certificate denial are next.
This result does not complete negative authentication/hostname tests, ACL scope,
per-service SCRAM or application integration. On any later error, preserve its
output for targeted diagnosis rather than inferring rollback from client error
alone.

References: [Kafka 4.3 metadata quorum tool](https://kafka.apache.org/43/operations/kraft/#metadata-quorum-tool),
[MetadataQuorumCommand options and AdminClient configuration](https://raw.githubusercontent.com/apache/kafka/4.3/tools/src/main/java/org/apache/kafka/tools/MetadataQuorumCommand.java),
[TLS client configuration](https://kafka.apache.org/43/security/encryption-and-authentication-using-ssl/#configuring-kafka-clients).

## Service stability, local sockets and broker denial (user-confirmed)

All three commands are read-only. The third deliberately attempts TLS without
presenting a client certificate, while retaining server CA/IP verification.
Its expected certificate-required failure is a passing negative-test result.

~~~bash
sudo systemctl show kafka -p ActiveState -p SubState -p MainPID -p ExecMainStartTimestamp -p NRestarts
sudo ss -ltnp '( sport = :9092 or sport = :9093 )'
sudo timeout 10s openssl s_client -connect 127.0.0.1:9092 -CAfile /etc/kafka/tls/ca.crt -verify_ip 127.0.0.1 -verify_return_error -tls1_3 -brief -ign_eof < /dev/null
~~~

1. Inspect active/substate, PID, start timestamp and automatic restart count
   without printing arguments/secrets. Expect active/running, a nonzero PID and
   NRestarts=0; unexpected restarts require inspection rather than being ignored.
2. Inspect the two Kafka listening ports. Expect Java listening on 9092/9093 only
   at 127.0.0.1 (possibly displayed as [::ffff:127.0.0.1]). Public/wildcard binds
   are not the intended configuration.
3. Connect with TLS 1.3 and no client certificate. Expect a fatal certificate
   required alert (typically tlsv13 alert certificate required, alert 116) and a
   nonzero result. OpenJDK 21 explicitly emits CERTIFICATE_REQUIRED when a required
   TLS 1.3 client chain is empty. Verification: OK may appear first and only means
   the server certificate was verified. A timeout, refused connection, generic
   error or CA/IP verification failure is not sufficient evidence of the intended
   denial. -ign_eof keeps reading the server response after stdin EOF; timeout
   limits the probe to 10 seconds if no conclusive alert arrives.

The user confirmed the expected results of all three checks without pasting raw
output. Active/running with zero automatic restarts, local-only Kafka sockets and
the intended broker certificate-required alert pass at that evidence level; no
specific new PID/timestamp is recorded. These checks were read-only. Controller
certificate denial, live hostname rejection and application ACL/SCRAM acceptance
remain pending.

References: [OpenSSL 3.0 s_client options and noninteractive behavior](https://docs.openssl.org/3.0/man1/openssl-s_client/),
[OpenJDK 21 TLS certificate consumer](https://raw.githubusercontent.com/openjdk/jdk21u/master/src/java.base/share/classes/sun/security/ssl/CertificateMessage.java).

## Controller/hostname denials and TLS checkpoint copy (verified VM output)

The first two commands deliberately fail for specific security reasons; both
are bounded to 10 seconds. The third saves the working TLS configuration before
later SCRAM edits, preserving the earlier before-auth backup separately.

~~~bash
sudo timeout 10s openssl s_client -connect 127.0.0.1:9093 -CAfile /etc/kafka/tls/ca.crt -verify_ip 127.0.0.1 -verify_return_error -tls1_3 -brief -ign_eof < /dev/null
sudo timeout 10s openssl s_client -connect 127.0.0.1:9092 -CAfile /etc/kafka/tls/ca.crt -verify_hostname wrong-host.invalid -verify_return_error -tls1_3 -brief -ign_eof < /dev/null
sudo cp -a --update=none /etc/kafka/server.properties /etc/kafka/server.properties.before-scram
~~~

1. Probe controller port 9093 without a client certificate, while trusting the
   CA and checking the server IP. Expect a certificate required alert (typically
   TLS alert 116). A timeout/refusal or server-verification failure is not proof.
2. Connect to broker port 9092 while demanding the absent wrong-host.invalid
   identity. Expect hostname mismatch and certificate verify failed. This is
   live client-side hostname enforcement, not a claim that the server checks its
   own hostname. No client key is needed because server verification should fail
   first. A missing-client-certificate alert alone is not this test's passing
   outcome; inspect the actual hostname error.
3. Save server.properties.before-scram with original ownership/permissions.
   Expect no output. --update=none preserves any existing destination. Thus a
   successful command alone does not establish fresh byte equality if a checkpoint
   already exists; check equality/metadata before subsequent dependent edits.

Supplied VM output confirms controller TLS 1.3/CA-IP verification followed by
certificate-required alert 116, and broker hostname-mismatch error 62 followed
by certificate verify failed. Both intended negative tests pass. The checkpoint
copy command completed with no output; actual equality/metadata is checked next.
No service restart, format or SCRAM credential creation occurred. The copy is a
configuration checkpoint and will not roll back later Kafka metadata credentials.
Technical credentials will be provisioned over authenticated TLS in a later batch.

References: [OpenSSL 3.0 hostname/IP verification](https://docs.openssl.org/3.0/man1/openssl-verification-options/),
[OpenSSL s_client verification and noninteractive options](https://docs.openssl.org/3.0/man1/openssl-s_client/),
[Kafka 4.3 dynamic SCRAM credential management](https://kafka.apache.org/43/security/authentication-using-sasl/#authentication-using-saslscram).

## SCRAM checkpoint/password preparation (user-confirmed)

Create independent passwords for planned technical identities sahha-kafka-broker
and sahha-kafka-admin. The broker must read its own connection secret; the admin
secret is kept in a separate root-only directory. These are infrastructure
identities and do not grant clinical application access. Run in order and stop
on an unexpected error or checkpoint difference.

~~~bash
sudo cmp /etc/kafka/server.properties /etc/kafka/server.properties.before-scram
sudo python3 -c 'import grp, os, secrets; from pathlib import Path; broker=Path("/etc/kafka/secrets/broker.password"); admin=Path("/etc/sahha/kafka-admin/admin.password"); assert not os.path.lexists(broker) and not os.path.lexists(admin), "A password file already exists; stop"; admin.parent.mkdir(mode=0o700,exist_ok=True); os.chown(admin.parent,0,0); os.chmod(admin.parent,0o700); b=secrets.token_hex(32).encode(); a=secrets.token_hex(32).encode(); fd=os.open(broker,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.fchown(fd,0,grp.getgrnam("kafka").gr_gid); assert os.write(fd,b)==len(b), "Incomplete broker password write"; os.fchmod(fd,0o640); os.fsync(fd); os.close(fd); fd=os.open(admin,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.fchown(fd,0,0); assert os.write(fd,a)==len(a), "Incomplete administrator password write"; os.fchmod(fd,0o600); os.fsync(fd); os.close(fd); print("Broker and administrator password files created.")'
sudo stat -c '%U:%G %a %s %n' /etc/kafka/server.properties.before-scram /etc/kafka/secrets/broker.password /etc/sahha/kafka-admin /etc/sahha/kafka-admin/admin.password
~~~

1. Compare active configuration and before-scram checkpoint. Expect no output and
   the prompt to return. Differences/missing files must be resolved before edits.
2. Generate two independent secrets with Python secrets.token_hex(32), storing
   64 ASCII bytes each without a newline or terminal disclosure. Expect Broker
   and administrator password files created. Both paths are checked first and
   exclusive creation prevents overwrite. On a failure, stop and inspect the
   actual state rather than rotating a successfully written secret by retrying.
3. Inspect only metadata, not secret values. Expect root:kafka 640 for the
   checkpoint (size varies); root:kafka 640 and 64 bytes for broker.password;
   root:root 700 for /etc/sahha/kafka-admin; root:root 600 and 64 bytes for
   admin.password. Directory size is filesystem-dependent.

The user confirmed expected checkpoint equality and secret creation/metadata
without pasting raw output. These checks pass at that evidence level; no actual
secret was disclosed. Secret files are plaintext protected by filesystem modes,
not claimed encrypted at rest. Preparation registered no Kafka users and changed
no listeners or ACLs. Registration over the working TLS connection is next.

Local disposable validation passed distinct hex passwords of the expected size,
no newline or stdout disclosure, and preservation of existing full/partial secret
states. POSIX ownership/mode calls were mocked on Windows; VM stat is required.
Evidence: infrastructure/.state/kafka-tls-validation/scram-password-preparation-validation.json.

Reference: [Kafka 4.3 SCRAM credentials and broker/client identities](https://kafka.apache.org/43/security/authentication-using-sasl/#authentication-using-saslscram).

## Broker/admin SCRAM registration (user-confirmed)

Register the two planned technical identities with SCRAM-SHA-512 and 8192
iterations. These credentials must exist before later inter-broker SASL startup.
Use the current mutually authenticated TLS node identity for administration.
Run in order and stop if either registration fails; do not regenerate passwords.

~~~bash
sudo python3 -c 'import os, re, subprocess; from pathlib import Path; os.umask(0o077); p=Path("/etc/kafka/secrets/broker.password").read_text(encoding="ascii"); assert re.fullmatch("[0-9a-f]{64}",p), "Invalid password file; stop"; r=subprocess.run(["env","--chdir=/etc/sahha/kafka-admin","LOG_DIR=/etc/sahha/kafka-admin","/opt/kafka_2.13-4.3.1/bin/kafka-configs.sh","--bootstrap-server","127.0.0.1:9092","--command-config","/etc/kafka/bootstrap-client.properties","--alter","--entity-type","users","--entity-name","sahha-kafka-broker","--add-config-file","/dev/stdin"],input=("SCRAM-SHA-512=iterations=8192,password="+p+"\n").encode(),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=90); Path("/etc/sahha/kafka-admin/provision-broker.log").write_bytes(r.stdout.replace(p.encode(),b"[REDACTED]")) if r.returncode else None; assert r.returncode==0, "Kafka registration failed; redacted details saved in /etc/sahha/kafka-admin/provision-broker.log"; print("Registered SCRAM-SHA-512 for sahha-kafka-broker (8192 iterations).")'
sudo python3 -c 'import os, re, subprocess; from pathlib import Path; os.umask(0o077); p=Path("/etc/sahha/kafka-admin/admin.password").read_text(encoding="ascii"); assert re.fullmatch("[0-9a-f]{64}",p), "Invalid password file; stop"; r=subprocess.run(["env","--chdir=/etc/sahha/kafka-admin","LOG_DIR=/etc/sahha/kafka-admin","/opt/kafka_2.13-4.3.1/bin/kafka-configs.sh","--bootstrap-server","127.0.0.1:9092","--command-config","/etc/kafka/bootstrap-client.properties","--alter","--entity-type","users","--entity-name","sahha-kafka-admin","--add-config-file","/dev/stdin"],input=("SCRAM-SHA-512=iterations=8192,password="+p+"\n").encode(),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=90); Path("/etc/sahha/kafka-admin/provision-admin.log").write_bytes(r.stdout.replace(p.encode(),b"[REDACTED]")) if r.returncode else None; assert r.returncode==0, "Kafka registration failed; redacted details saved in /etc/sahha/kafka-admin/provision-admin.log"; print("Registered SCRAM-SHA-512 for sahha-kafka-admin (8192 iterations).")'
sudo -u kafka env --chdir=/var/lib/kafka LOG_DIR=/var/log/kafka /opt/kafka_2.13-4.3.1/bin/kafka-configs.sh --bootstrap-server 127.0.0.1:9092 --command-config /etc/kafka/bootstrap-client.properties --describe --entity-type users
~~~

1. Read broker.password privately, validate exact lowercase hex/length and register
   sahha-kafka-broker. Expect Registered SCRAM-SHA-512 for sahha-kafka-broker
   (8192 iterations). This prepares the broker's later SASL connection identity.
2. Read the root-only admin.password and register sahha-kafka-admin. Expect
   Registered SCRAM-SHA-512 for sahha-kafka-admin (8192 iterations). Administrative
   privileges and actual SASL login are configured/tested in later batches.
3. Describe registered user credentials through the existing TLS connection.
   Expect both user-principal names with SCRAM-SHA-512=iterations=8192. Output
   lists mechanisms/iterations, not passwords or credential hashes.

The two Python commands run the trusted Kafka administration CLI as root with a
root-only cwd/LOG_DIR and umask 077. They send an unbracketed Java-properties line
through stdin to /dev/stdin; passwords never enter argv/environment and no
credential payload file is created. Kafka 4.3 --add-config-file loads values
without removing shell grouping brackets, hence the deliberate unbracketed value.
CLI output is captured. On failure, password-redacted output is saved privately
in provision-broker.log or provision-admin.log under /etc/sahha/kafka-admin, and
the command stops with the log path. Do not paste unreviewed secret files.

The user confirmed both registrations and the expected SCRAM-SHA-512/8192
inventory without pasting raw output. Credential registration passes at that
reported evidence level. SASL listeners, new superuser privileges and actual
SCRAM login are not yet activated/tested. Registration changes Kafka metadata;
configuration-only rollback does not remove these records. Existing saved
passwords are retained and must not be regenerated during the transition.

Local mocked checks passed per-role input format/TLS arguments, no secret argv or
stdout, redacted failure diagnostics and malformed-secret rejection before any
network call. No real local broker, Linux stdin pipeline or SCRAM mutation was
executed; VM output is required. Evidence:
infrastructure/.state/kafka-tls-validation/scram-registration-validation.json.

References: [Kafka 4.3 SCRAM credential management](https://kafka.apache.org/43/security/authentication-using-sasl/#authentication-using-saslscram),
[Apache Kafka 4.3 ConfigCommand file parsing and SCRAM format](https://raw.githubusercontent.com/apache/kafka/4.3/core/src/main/scala/kafka/admin/ConfigCommand.scala).

## SASL_SSL broker/admin staging and parser inspection (user-confirmed)

Stage BROKER:SASL_SSL with SCRAM-SHA-512 and keep CONTROLLER:SSL with required
client certificates. Clients on the broker listener authenticate using SCRAM and
trust the public CA, so that listener explicitly does not require a client
certificate. The controller retains the node's existing mTLS identity/trust.
Only internal node/broker/admin identities are superusers; application principals
must receive later scoped ACLs. Run in order and stop on errors.

~~~bash
sudo python3 -c 'import grp, os; from pathlib import Path; base=Path("/etc/kafka/server.properties").read_bytes(); assert base==Path("/etc/kafka/server.properties.before-scram").read_bytes(), "Active TLS config differs from checkpoint; stop"; patch="listener.security.protocol.map=BROKER:SASL_SSL,CONTROLLER:SSL\nsasl.enabled.mechanisms=SCRAM-SHA-512\nsasl.mechanism.inter.broker.protocol=SCRAM-SHA-512\nlistener.name.broker.ssl.client.auth=none\nlistener.name.controller.ssl.client.auth=required\nlistener.name.broker.scram-sha-512.sasl.jaas.config=org.apache.kafka.common.security.scram.ScramLoginModule required username=\"sahha-kafka-broker\" password=\"${directory:/etc/kafka/secrets:broker.password}\";\nsuper.users=User:CN=sahha-kafka-node;User:sahha-kafka-broker;User:sahha-kafka-admin\n"; keys={x.split("=",1)[0] for x in patch.splitlines()}; data=("\n".join(x for x in base.decode().splitlines() if x.split("=",1)[0].strip() not in keys)+"\n\n# SCRAM over TLS\n"+patch).encode(); fd=os.open("/etc/kafka/server.sasl.properties",os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.fchown(fd,0,grp.getgrnam("kafka").gr_gid); assert os.write(fd,data)==len(data), "Incomplete broker config write"; os.fchmod(fd,0o640); os.fsync(fd); os.close(fd); print("SASL_SSL broker configuration staged.")'
sudo python3 -c 'import os; data="security.protocol=SASL_SSL\nsasl.mechanism=SCRAM-SHA-512\nconfig.providers=directory\nconfig.providers.directory.class=org.apache.kafka.common.config.provider.DirectoryConfigProvider\nconfig.providers.directory.param.allowed.paths=/etc/sahha/kafka-admin\nsasl.jaas.config=org.apache.kafka.common.security.scram.ScramLoginModule required username=\"sahha-kafka-admin\" password=\"${directory:/etc/sahha/kafka-admin:admin.password}\";\nssl.truststore.type=PEM\nssl.truststore.location=/etc/kafka/tls/ca.crt\nssl.endpoint.identification.algorithm=https\n".encode(); fd=os.open("/etc/sahha/kafka-admin/client.properties",os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.fchown(fd,0,0); assert os.write(fd,data)==len(data), "Incomplete administrator config write"; os.fchmod(fd,0o600); os.fsync(fd); os.close(fd); print("SCRAM administrator client configuration created.")'
sudo -u kafka env --chdir=/var/lib/kafka LOG_DIR=/var/log/kafka /opt/kafka_2.13-4.3.1/bin/kafka-storage.sh info --config /etc/kafka/server.sasl.properties
~~~

1. Require the active TLS config to match before-scram, preserve other settings,
   and exclusively create /etc/kafka/server.sasl.properties as root:kafka 640.
   Expect SASL_SSL broker configuration staged. Broker JAAS uses its bounded
   password reference; controller identity, default deny and data settings remain.
2. Exclusively create /etc/sahha/kafka-admin/client.properties as root:root 600.
   Expect SCRAM administrator client configuration created. It selects SASL_SSL,
   SCRAM-SHA-512 and the admin password-provider reference, explicit PEM CA trust
   and hostname verification. It contains no node keystore/private-key settings.
3. Run the VM's Kafka 4.3.1 parser/storage inspection as kafka on the staged file.
   Expect /var/lib/kafka/data and existing cluster 8GgFebaBSvCO9YkQUXSiNg,
   directory VlrLTBNKQYaDtb3NUabsWQ, node 1/version 1 with no reported problems.
   This is info, not format or a second broker startup.

The user confirmed expected broker stage/admin client creation and Kafka 4.3.1
storage-info results without pasting raw output. These pass at the reported
user-confirmation level. New file metadata/full diff remain to be supplied.
Only references were generated, never password values. Active installation,
restart, new privileges and actual SCRAM login are not yet performed/verified.
Review metadata/full diff before controlled activation. Login/denial tests and
application ACL provisioning remain required.

Local fixtures passed settings/data/retention preservation, listener separation,
technical-only superusers, separate password references, file preservation and
changed-base rejection. Kafka clients 4.2.1 JaasConfig on Java 21.0.12 parsed both
login strings using synthetic substituted secrets. It is not a Kafka 4.3.1
broker/runtime test. POSIX owner/mode calls were mocked on Windows; VM metadata
must still be obtained. Evidence:
infrastructure/.state/kafka-tls-validation/sasl-staging-validation.json.

References: [Kafka 4.3 listener/mechanism-specific JAAS](https://kafka.apache.org/43/security/authentication-using-sasl/),
[listener roles](https://kafka.apache.org/43/security/listener-configuration/),
[authorizer and superusers](https://kafka.apache.org/43/security/authorization-and-acls/).

## SASL permissions, complete diff and administrator settings (verified VM output)

Review the prepared artifacts before replacing the active configuration. These
three commands are read-only; diff returning 1 for differences is expected.

~~~bash
sudo stat -c '%U:%G %a %n' /etc/kafka/server.sasl.properties /etc/sahha/kafka-admin/client.properties
sudo diff -u /etc/kafka/server.properties.before-scram /etc/kafka/server.sasl.properties
sudo grep -E '^(security\.protocol|sasl\.mechanism|config\.providers\.directory\.param\.allowed\.paths|ssl\.truststore\.type|ssl\.truststore\.location|ssl\.endpoint\.identification\.algorithm)=' /etc/sahha/kafka-admin/client.properties
~~~

1. Expect root:kafka 640 for server.sasl.properties and root:root 600 for the
   administrator client.properties. These protect broker-readable settings and
   keep the admin connection settings under root control.
2. Expect only the intended map change to BROKER:SASL_SSL/CONTROLLER:SSL,
   SCRAM-SHA-512 mechanism and broker JAAS reference, broker client-auth none,
   controller client-auth required, and node/broker/admin technical superusers.
   Other process/node/quorum/data/retention/default-deny settings must be retained.
   Passwords in this diff should be provider references. Diff status 1 is normal;
   status 2 indicates an error. Review actual output before activation.
3. Expect security.protocol=SASL_SSL, sasl.mechanism=SCRAM-SHA-512,
   allowed.paths=/etc/sahha/kafka-admin, PEM trust at /etc/kafka/tls/ca.crt and
   hostname verification https. The allowlist excludes JAAS/password fields.

Supplied VM output verifies root:kafka 640 for the broker stage and root:root
600 for the admin client. The complete diff contains only the intended protocol
map, SCRAM broker/inter-broker mechanism, listener-specific client-auth, broker
JAAS reference and technical-superuser changes. All other configuration remains
as in before-scram. Administrator output verifies SASL_SSL, SCRAM-SHA-512,
allowed.paths=/etc/sahha/kafka-admin, PEM trust at /etc/kafka/tls/ca.crt and
https hostname checking. Artifact review passes; live activation is next.

## SASL_SSL activation and SCRAM administrator login (user-confirmed)

Install the reviewed stage and restart Kafka once to activate broker SCRAM over
TLS and the reviewed technical superusers. Controller mTLS stays configured.
Run in order and stop if installation/restart fails. The single-node broker is
briefly unavailable during restart; the before-scram TLS checkpoint is retained.

~~~bash
sudo install -o root -g kafka -m 640 /etc/kafka/server.sasl.properties /etc/kafka/server.properties
sudo systemctl restart kafka
sudo timeout 90s env --chdir=/etc/sahha/kafka-admin LOG_DIR=/etc/sahha/kafka-admin /opt/kafka_2.13-4.3.1/bin/kafka-metadata-quorum.sh --bootstrap-server 127.0.0.1:9092 --command-config /etc/sahha/kafka-admin/client.properties describe --status
~~~

1. Install server.sasl.properties at the active server.properties path as
   root:kafka 640. Expect no output. Do not overwrite the before-scram checkpoint.
2. Restart kafka.service to load the security transition. Expect no output and
   the prompt to return; service process startup alone is not application readiness.
3. Query quorum status using /etc/sahha/kafka-admin/client.properties as root,
   with private cwd/LOG_DIR and a 90-second cap. The client uses SCRAM-SHA-512,
   its own password-provider reference, public CA trust and hostname verification,
   without node keystore/private-key settings. Expect cluster
   8GgFebaBSvCO9YkQUXSiNg, LeaderId 1, MaxFollowerLag 0 and node 1/directory
   VlrLTBNKQYaDtb3NUabsWQ in CurrentVoters. Epoch/watermark may advance.

The user confirmed expected activation/restart and SCRAM administrator quorum
results without pasting raw output. Initial positive TLS/SCRAM/admin-authorization
and quorum checks pass at that reported evidence level. New runtime counters were
not supplied. Negative login tests, post-transition controller protection, scoped
application ACLs and release acceptance remain open. No credential rotation or
storage formatting was requested. Preserve any error for targeted diagnosis;
do not infer rollback from a client-side error alone.

References: [Kafka 4.3 SCRAM broker/client configuration](https://kafka.apache.org/43/security/authentication-using-sasl/#authentication-using-saslscram),
[metadata quorum tool](https://kafka.apache.org/43/operations/kraft/#metadata-quorum-tool).

## Kafka live final PASS (2026-10-18; supplied output verified)

The repaired VM verify run reports:

~~~text
Plan: 0 new topics, 0 new service identities, 0 missing ACL entries.
PASS: auth login and cluster-administration denial.
PASS: clinical login and cluster-administration denial.
PASS: communication login and cluster-administration denial.
PASS: file login and cluster-administration denial.
PASS: notification login and cluster-administration denial.
PASS: organisation login and cluster-administration denial.
PASS: patient login and cluster-administration denial.
PASS: scheduling login and cluster-administration denial.
PASS: 8 foreign-topic write denials, service publish/consume, foreign-group denial.
PASS: Kafka application provisioning and checks complete. Runtime app integration remains pending.
~~~

This verifies the helper's complete resource/ACL and login checks, exact synthetic
message roundtrip, denied foreign writes/groups and final success after temporary
resource cleanup. The Kafka operator setup checkpoint is complete. Do not rerun
installation, certificate creation, registration or provisioning just to continue
the deployment. Later per-service runtime configuration must still supply each
application its own SCRAM credentials and CA settings; actual domain event flows
and overall release/reboot acceptance remain open.

Resume the SeaweedFS binary/account/data-directory batch below using the already
verified 4.48 artifact. Previous storage system-install results were not supplied.
The account command now displays an existing record or creates it only when
absent, avoiding deletion/recreation. Storage ownership, credentials, systemd,
private listeners, signed operations/anonymous denial and persistence still need
their own verification. No additional paid cloud resource is requested.

## Kafka consume-verifier repair (2026-10-18; retry passed subsequently)

The user supplied eight PASS lines for service logins and cluster-administration
denials, followed by STOP: Synthetic service consume failed. The helper definitely
ran on the VM, resolving the earlier delivery ambiguity. Full verification is
not complete. Existing application topic/ACL checks precede these PASS lines;
this is execution-path evidence, not a separate raw inventory.

A defect in the helper can force that consume assertion to fail: Kafka 4.3.1
prints deprecation notices to stdout for --consumer.config and --consumer-property.
The verifier compares stdout with exactly one synthetic payload line. Use the
supported --command-config and --command-property options for both console tools
rather than weakening payload checks. Upstream confirms the notices; the provided
STOP alone does not establish whether the original message actually arrived.

Run three commands in Ubuntu. Keep the heredoc closing delimiter in column one.

1. Preserve a code-only backup of the helper. This does not copy credentials.
   Expect no output. Existing backup is retained.

   ~~~bash
   cp -a --update=none /home/azureuser/azure_kafka.py /home/azureuser/azure_kafka.py.before-cli-fix
   ~~~

2. Patch the exact old CLI-option occurrences. Guard failures stop before writing,
   and Python syntax is checked first. No broker config or service credentials are
   accessed. Expect Updated Kafka CLI flags. Credentials and broker settings were
   not changed. Do not proceed if this reports unexpected script contents.

   ~~~bash
   python3 - <<'SAHHA_KAFKA_FIX'
   from pathlib import Path
   
   path = Path("/home/azureuser/azure_kafka.py")
   text = path.read_text(encoding="utf-8")
   changes = [
       ('config_flag = {"console-producer": "--producer.config", "console-consumer": "--consumer.config"}.get(tool, "--command-config")',
        'config_flag = "--command-config"', 1),
       ('"--producer-property"', '"--command-property"', 5),
       ('"--consumer-property"', '"--command-property"', 1),
   ]
   for before, after, expected in changes:
       if text.count(before) != expected:
           raise SystemExit("STOP: unexpected script contents; no file was changed.")
       text = text.replace(before, after)
   compile(text, str(path), "exec")
   path.write_text(text, encoding="utf-8")
   print("Updated Kafka CLI flags. Credentials and broker settings were not changed.")
   SAHHA_KAFKA_FIX
   ~~~

3. Rerun only verification. This retains application accounts/passwords/topics/
   ACLs and creates/removes its normal temporary synthetic resources. Expect the
   eight login/admin-denial PASS lines again, followed by synthetic roundtrip/
   topic/group-denial checks and the final application provisioning/checks PASS.
   A new STOP remains a failed verification and requires investigation.

   ~~~bash
   sudo python3 /home/azureuser/azure_kafka.py verify
   ~~~

Regression evidence: a CLI-warning model fails the prior helper both in the
dedicated transport test and full synthetic workflow. After replacing deprecated
flags, all 19 local unittest cases pass. Guarded patch checks prove result/source
equality, syntax validity and no write on unexpected input. Evidence:
infrastructure/.state/kafka-tls-validation/cli-repair-validation.json.
The repair batch is saved beside it as repair-kafka-cli.sh. The full pasteable
setup artifact was regenerated with corrected helper source for future installs.
No live Ubuntu repair success is claimed until the user supplies its result.
SeaweedFS remains waiting under the user's requested order.

References: [Kafka 4.3.1 console consumer options and stdout notices](https://raw.githubusercontent.com/apache/kafka/4.3.1/tools/src/main/java/org/apache/kafka/tools/consumer/ConsoleConsumerOptions.java),
[Kafka 4.3.1 console producer options](https://raw.githubusercontent.com/apache/kafka/4.3.1/tools/src/main/java/org/apache/kafka/tools/ConsoleProducer.java).

## Full pasteable Kafka helper handoff (2026-10-18; VM consume-check repair follows)

The user requested the script contents directly in chat and wants Kafka finished
before resuming SeaweedFS. Provide the entire quoted-heredoc block from
infrastructure/.state/kafka-tls-validation/paste-kafka-setup.sh. It is generated
from the exact scripts/azure_kafka.py source (473 lines including the wrapper),
not a shortened alternative. The opening line attaches the heredoc to cat and
chains sudo Python apply with &&; the closing SAHHA_KAFKA_PY must start in column
one. Copy the complete code block once into the Ubuntu SSH terminal. The source
contains no real credentials; the generated per-service secrets remain private
on the VM. No upload or clone is required. The wrapper replaces only the named
operator helper under /home/azureuser; it does not touch broker configuration.

The helper prints preflight progress, a resource plan, created topics/identities,
ACL progress every five entries and the live verification results. Existing
managed resources/passwords are retained. It uses the already configured SCRAM
administrator client; no certificate, restart, reformat or installation round is
requested. Expect the final line:

`PASS: Kafka application provisioning and checks complete. Runtime app integration remains pending.`

Only that successful live run establishes the helper's completion. STOP, timeout
or traceback requires diagnosis before moving on. Send the final output, without
secret-file contents. Application runtime SASL settings and real event acceptance
remain separate deployment work even after helper PASS.

Local verification after progress-message changes: all 18 unittest cases passed,
and Python parsing, Bash wrapper parsing, column-one delimiter and exact embedded
source equality passed. These local checks do not establish VM execution.
SeaweedFS archive/checksum/version evidence remains verified; its system install
and subsequent configuration are waiting for the Kafka result under the user's
latest ordering instruction. No further storage commands accompany this handoff.

## Kafka test-script location and evidence clarification (2026-10-18)

`scripts/test_azure_kafka.py` is the portable test suite, and
`scripts/azure_kafka.py` is the separate Ubuntu VM provisioning helper. The test
suite imports the helper and checks code/resource contracts plus modeled safety
and workflow cases. It does not connect to or configure the VM. All 18 tests were
rerun successfully when the user asked for their location; they are not remaining
VM tests. Run the tests locally in Windows PowerShell:

~~~powershell
python -B "C:\Users\LENOVO\Desktop\sahha\scripts\test_azure_kafka.py" -v
~~~

Expect `Ran 18 tests` followed by `OK`. The project source tree must be present
because the contracts also inspect service application properties. No service
startup or credential creation is performed by this test suite.

The earlier "it passed correctly" was taken as confirmation of VM apply without
explicit command/final-PASS evidence. The user's subsequent question makes that
assumption uncertain, so bundled VM provisioning is awaiting clarification.
The previously verified Kafka install/TLS/SCRAM foundation is unchanged. Use the
documented upload/plan/apply batch below if the helper has not yet run on the VM;
local test success does not substitute for its live checks. Storage-preflight
results remain verified, and download/runtime outputs are still pending.

## Kafka listener identification without jcmd (2026-10-25; next VM batch)

Supplied post-restart SeaweedFS output passes: active/running/enabled, PID 3592,
NRestarts=0, MemoryCurrent=116064256 bytes, all eight weed TCP listeners still
on 127.0.0.1. The guarded JVM check stopped because the matching jcmd executable
is unavailable. No management-status query ran. Do not install a full JDK merely
to repeat that diagnostic; native runtime tools are enough for the next checks.

OpenJDK 21's local JMX connector normally uses LocalRMIServerSocketFactory when
local.only is true (the default). Its socket can be wildcard-bound while the
accept implementation rejects nonlocal clients. This is a candidate explanation
for 45313, not a VM conclusion: inspect runtime/startup settings and test actual
protocol/reachability. A TCP test also does not establish JMX authorization or
the effective Azure NSG policy for every source.

Run these three checks in their stated terminals:

1. In Ubuntu, inspect the current Kafka runtime version and only whitelisted JVM
   startup properties. No full command line, environment or secret property is
   printed. Extra Java-option environment and alternate management configuration
   are reported as booleans, since they limit conclusions from startup flags.
   Expect PID 714, Java executable/version and selected property values or
   (unset on command line). Actual output is needed before interpreting them.

~~~bash
sudo python3 - <<'PY'
from pathlib import Path
import subprocess

try:
    pid = subprocess.check_output(["systemctl", "show", "kafka.service", "-p", "MainPID", "--value"], text=True, timeout=10).strip()
    if not pid.isdigit() or int(pid) == 0:
        raise SystemExit("STOP: Kafka has no active process ID.")
    proc = Path("/proc") / pid
    args = (proc / "cmdline").read_bytes().split(b"\0")
    if b"kafka.Kafka" not in args:
        raise SystemExit("STOP: Process does not identify as Kafka.")
    java = (proc / "exe").resolve(strict=True)
    print("Kafka PID:", pid)
    print("Java executable:", java)
    release = java.parent.parent / "release"
    if release.is_file():
        for line in release.read_text().splitlines():
            if line.startswith(("JAVA_VERSION=", "IMPLEMENTOR=")):
                print(line)
    properties = {}
    for arg in args:
        if arg.startswith(b"-D"):
            name, _, value = arg[2:].decode("utf-8", "replace").partition("=")
            properties[name] = value
    allowed = ("com.sun.management.jmxremote", "com.sun.management.jmxremote.port", "com.sun.management.jmxremote.rmi.port", "com.sun.management.jmxremote.host", "com.sun.management.jmxremote.local.only", "com.sun.management.jmxremote.local.port", "com.sun.management.jmxremote.authenticate", "com.sun.management.jmxremote.ssl", "java.rmi.server.hostname")
    for name in allowed:
        print(name + "=" + properties.get(name, "(unset on command line)"))
    print("Alternate management configuration requested:", "com.sun.management.config.file" in properties)
    environment = (proc / "environ").read_bytes().split(b"\0")
    print("Extra Java options environment present:", any(item.startswith((b"JAVA_TOOL_OPTIONS=", b"JDK_JAVA_OPTIONS=", b"_JAVA_OPTIONS=")) for item in environment))
except (OSError, subprocess.SubprocessError):
    raise SystemExit("STOP: Runtime inspection unavailable; raw diagnostics suppressed.")
PY
~~~

2. In Ubuntu, test only the observed local port's transport handshake. It sends
   JRMI/version-2/stream-protocol bytes, reads at most one response byte and
   closes the socket, without an RMI invocation or credential exchange.
   Expected if this is Java RMI: RMI response: 4e (protocol acknowledgment).
   Another response/error is diagnostic evidence, not a JMX/security pass.

   ~~~bash
   python3 -c 'import socket; s = socket.create_connection(("127.0.0.1", 45313), 3); s.sendall(bytes.fromhex("4a524d4900024b")); print("RMI response:", s.recv(1).hex()); s.close()'
   ~~~

3. In LOCAL Windows PowerShell (not Ubuntu), test this port through the VM's
   recorded public address. Expected for the intended restricted network:
   TcpTestSucceeded : False. The test may take several seconds; ping results
   do not substitute for the TCP result. A True result requires more review,
   not an automatic conclusion about successful remote JMX access. A False
   result applies only to this source/path/time, not every possible network.

   ~~~powershell
   Test-NetConnection -ComputerName 158.158.50.10 -Port 45313 -InformationLevel Detailed
   ~~~

Review actual outputs before any package, Kafka or network configuration change.
Do not infer a live property value solely from (unset on command line), especially
if either override indicator is True. Local Python/Bash syntax, output filtering,
target guards and exact handshake/closure behavior pass fixture validation; no
actual VM or public-port request was performed by the agent.
References: [OpenJDK local connector defaults](https://raw.githubusercontent.com/openjdk/jdk21u/master/src/jdk.management.agent/share/classes/sun/management/jmxremote/ConnectorBootstrap.java),
[local-only socket acceptance](https://raw.githubusercontent.com/openjdk/jdk21u/master/src/jdk.management.agent/share/classes/sun/management/jmxremote/LocalRMIServerSocketFactory.java),
[JRMI transport constants](https://raw.githubusercontent.com/openjdk/jdk21u/master/src/java.rmi/share/classes/sun/rmi/transport/TransportConstants.java),
and [Microsoft TCP connection test](https://learn.microsoft.com/en-us/powershell/module/nettcpip/test-netconnection?view=windowsserver2025-ps).

## Post-storage status and Java listener identification (2026-10-25; status/socket checks passed, jcmd unavailable)

Supplied results: SeaweedFS PID 3592, NRestarts=0, active/running/enabled,
MemoryCurrent=116064256 bytes and all eight loopback weed listeners. Kafka PID
714 still owns *:45313 alongside loopback 9092/9093. The final command below
stopped at missing matching jcmd before running a JVM status query. Use the
no-install fallback above next; do not repeat already-passed storage checks.

The user confirmed correct next after restarting SeaweedFS, verifying the
retained bytes and running cleanup. Matching bytes across a controlled service
restart and expected owned-object absence/probe-state removal are user-confirmed.
Raw PASS output and the new PID were not supplied. Do not repeat probe prepare
or cleanup. Full VM reboot recovery and File Service SDK/runtime integration
remain separate open gates.

The earlier Java PID 714 wildcard socket *:45313 still needs identification.
Kafka's 4.3.1 launcher sets JMX management flags by default; this makes a JVM
management listener a candidate, not an established VM conclusion or external
exposure finding. Query current process state before any proposed change.

Run these three read-only checks in Ubuntu:

1. Obtain the post-restart SeaweedFS state, current PID, restart count, boot
   enablement and memory use. Expect active/running, enabled and NRestarts=0.
   The manual restart should have created a new process; record the actual PID.

   ~~~bash
   sudo systemctl show seaweedfs.service -p ActiveState -p SubState -p MainPID -p NRestarts -p UnitFileState -p MemoryCurrent
   ~~~

2. Inspect all TCP listeners again. The eight SeaweedFS rows must remain
   loopback-only; identify current Java PID/port rows without changing them.

   ~~~bash
   sudo ss -ltnp
   ~~~

3. Inspect only selected Kafka JVM management status. The wrapper guards against
   zero/stale/wrong target IDs, chooses the matching JDK's jcmd and executes
   ManagementAgent.status under Kafka's OS identity. No agent is started/stopped,
   no service is restarted and no environment/configuration is changed.
   It suppresses connector URLs, credential-related fields, full command lines
   and raw diagnostic output. Expect a Kafka PID and selected status fields;
   a missing tool/attach failure is reported for diagnosis, not a status pass.

~~~bash
sudo python3 - <<'PY'
from pathlib import Path
import subprocess

try:
    pid = subprocess.check_output(["systemctl", "show", "kafka.service", "-p", "MainPID", "--value"], text=True, timeout=10).strip()
    if not pid.isdigit() or int(pid) == 0:
        raise SystemExit("STOP: Kafka has no active process ID.")
    proc = Path("/proc") / pid
    if b"kafka.Kafka" not in (proc / "cmdline").read_bytes().split(b"\0"):
        raise SystemExit("STOP: Process does not identify as Kafka.")
    jcmd = (proc / "exe").resolve(strict=True).with_name("jcmd")
    if not jcmd.is_file():
        raise SystemExit("STOP: Matching JDK diagnostic tool is unavailable.")
    result = subprocess.run(["sudo", "-u", "kafka", str(jcmd), pid, "ManagementAgent.status"], cwd="/var/lib/kafka", capture_output=True, text=True, timeout=15)
    if result.returncode:
        raise SystemExit("STOP: JVM status query failed; raw diagnostics suppressed.")
    allowed = {
        "com.sun.management.jmxremote",
        "com.sun.management.jmxremote.port",
        "com.sun.management.jmxremote.rmi.port",
        "com.sun.management.jmxremote.host",
        "com.sun.management.jmxremote.local.only",
        "com.sun.management.jmxremote.local.port",
        "com.sun.management.jmxremote.authenticate",
        "com.sun.management.jmxremote.ssl",
        "java.rmi.server.hostname",
    }
    lines = [line.strip() for line in result.stdout.splitlines()]
    selected = [line for line in lines if line.startswith(("Agent:", "Connection Type:", "Protocol:", "Host:")) or line.partition("=")[0].strip() in allowed]
    if not selected:
        raise SystemExit("STOP: No selected management status fields were returned.")
    print("Kafka PID:", pid)
    print("\n".join(selected))
except (OSError, subprocess.SubprocessError):
    raise SystemExit("STOP: JVM inspection unavailable; raw diagnostics suppressed.")
PY
~~~

Paste actual output from all three checks to interpret the listener. These
diagnostics alone do not prove the wildcard port's protocol or external reach;
if a local management agent is reported, verify the applicable JDK socket
behavior before claiming exposure or proposing configuration changes.
Local Python/Bash syntax, filter and process-target guards pass; no actual VM
diagnostic command was executed by the agent.
References: [Kafka 4.3.1 management defaults](https://raw.githubusercontent.com/apache/kafka/4.3.1/bin/kafka-run-class.sh)
and [Java 21 jcmd status and identity requirements](https://docs.oracle.com/en/java/javase/21/docs/specs/man/jcmd.html).

## SeaweedFS retained-object restart check (2026-10-25; user-confirmed)

The user confirmed restart/readback/cleanup correct. The expected matching
retained bytes and owned-object/state cleanup are user-confirmed without raw
output. The following commands are retained as history, not repeat instructions.

The user confirmed correct after upload, prepare and safe service readback.
Signed upload/download, anonymous/wrong-key object denial, signed foreign-bucket
denial and a retained synthetic object are user-confirmed, without raw helper
output. Pre-restart active/running PID 2993 with NRestarts=0 is user-confirmed
against the earlier raw baseline. Actual persistence is still unverified.

Run these three commands one at a time in Ubuntu. Stop on any error; cleanup
must follow a successful verify so failed-readback evidence is retained.

1. Restart only SeaweedFS. This is a controlled storage restart; no Kafka,
   Redis or PostgreSQL restart/reset is involved. Expect no output.

   ~~~bash
   sudo systemctl restart seaweedfs.service
   ~~~

2. Allow five seconds for the combined server's delayed components, then verify
   the SAME retained object against the original bytes. Do not rerun prepare.
   The delay is not proof of readiness; matching signed readback is required.
   If startup is slower or verification fails, report the error and preserve
   the existing state/object for diagnosis. Expect:
   PASS retained object matches the original synthetic bytes

   ~~~bash
   sleep 5 && sudo python3 /home/azureuser/azure_storage.py verify
   ~~~

3. Only after verification passes, remove the helper's uniquely marked object,
   confirm its absence and remove its non-secret probe state. This does not
   delete the bucket, other objects, runtime configuration or credentials.
   Expect: PASS only the marked synthetic object and its probe state removed

   ~~~bash
   sudo python3 /home/azureuser/azure_storage.py cleanup
   ~~~

Actual VM restart/retained readback/cleanup are pending. A successful result will
establish this object surviving a controlled service restart; full VM reboot,
service stability after restart and application SDK/runtime integration remain
separate checks. The unrelated Java PID 714 wildcard-port review remains open.
The helper is unchanged; its 12 tests and actual-curl synthetic fixture already
passed. Local handoff syntax checking does not execute any VM command.

## SeaweedFS signed synthetic probe (2026-10-25; user-confirmed)

The user confirmed this upload/prepare/state batch correct. All five expected
PASS results and intended pre-restart service state are user-confirmed without
raw output. Preserve its retained object until the restart check above succeeds;
do not repeat prepare or rotate credentials. The commands below are history.

Supplied live checks passed: active/running PID 2993, NRestarts=0, start time
2026-10-25 08:25:49 UTC, MemoryCurrent=29859840 bytes. All eight weed TCP ports
bind 127.0.0.1, and anonymous root S3 GET returns HTTP 403. No additional weed
TCP listener appears in the supplied all-listeners output. These checks do not
prove signed credentials, correct object bytes, bucket scope or persistence.

The all-listeners output also shows Java PID 714 on *:45313 in addition to
loopback Kafka 9092/9093. Its protocol/purpose and effective network exposure
remain unknown. Identify it and review binding/NSG boundaries as a separate
follow-up; no Kafka restart/termination/port change is authorized by this record.

scripts/azure_storage.py uses native curl's AWS SigV4 support and the existing
/etc/seaweedfs/s3.json. No package install or credential rotation is needed.
It fixes the endpoint to http://127.0.0.1:8333 and bucket to sahha-medical-files;
the root-operator CLI has no remote-target or force/reset options. Credentials
are supplied through stdin to curl --config -, never argument values or a new
environment. Default curl configuration/proxies are bypassed, redirects are not
followed, and connection/total/response-size limits apply. Exact bytes are checked
without newline conversion. Raw diagnostics/response bodies are not printed.

prepare ensures the intended bucket exists, creates one uniquely named synthetic
object under bootstrap/sahha-storage-probe-HEX.txt, checks signed upload/readback,
anonymous/wrong-key read denials and a signed HEAD denial on a different bucket.
It retains the object and /etc/seaweedfs/storage-probe.json (root-only 0600,
synthetic key/payload only, no credentials) for restart verification. An existing
state refuses repeat prepare. Do not delete it blindly after a STOP.
verify reads/checks the retained bytes. cleanup validates the exact marked
synthetic naming/payload, deletes only that object, verifies HTTP 404, then
removes its state. The bucket and all unrelated objects remain intact.

Run these three commands, stopping on an error:

1. In a SECOND local Windows PowerShell window, upload the non-secret helper.
   Keep the existing Ubuntu SSH terminal open. This is a one-time operator
   verification helper, not the application's future CI/CD release mechanism.
   The VM address is the current session's recorded address; use the existing
   trusted host identity. Expect SCP transfer progress ending at 100 percent.

   ~~~powershell
   scp -i "C:\Users\LENOVO\Downloads\sahha-demo-vm_key.pem" "C:\Users\LENOVO\Desktop\sahha\scripts\azure_storage.py" azureuser@158.158.50.10:/home/azureuser/azure_storage.py
   ~~~

2. In the existing Ubuntu SSH terminal, run the signed probe. Credentials stay
   on the VM; only safe PASS/STOP messages are printed.

   ~~~bash
   sudo python3 /home/azureuser/azure_storage.py prepare
   ~~~

   Expect five PASS lines: signed upload/download, anonymous object denial,
   wrong-key denial, foreign-bucket denial, synthetic object retained for restart.

3. In Ubuntu, check that the service remains running after these requests.
   Expect active/running, MainPID=2993 and NRestarts=0 relative to supplied
   baseline. Inspect any unexpected PID/restart/state change rather than
   claiming stable operation from probe output alone.

   ~~~bash
   sudo systemctl show seaweedfs.service -p ActiveState -p SubState -p MainPID -p NRestarts
   ~~~

VM upload/probe/state results are pending. After reviewing them, the next batch
will restart only SeaweedFS, run verify against the same retained object, and
run cleanup. Actual VM reboot recovery and File Service's real AWS SDK/runtime
credential integration remain separate open gates.

Validation: python -B -m unittest discover -s scripts -p test_azure_storage.py -v
passes all 12 cases. A disposable local HTTP fixture independently verified
actual curl SigV4 signatures and exercised prepare/verify/cleanup, three expected
denials and unrelated-object preservation. Evidence:
infrastructure/.state/seaweedfs-validation/storage-probe-validation.json.
No actual SeaweedFS or Azure request was performed by the agent. Reference:
[curl AWS SigV4 and stdin configuration](https://curl.se/docs/manpage.html).

## SeaweedFS live listeners and anonymous denial (2026-10-25; supplied output verified)

The user supplied all three results: PID 2993 active/running with zero restarts,
all eight expected weed TCP listeners on 127.0.0.1 and anonymous HTTP 403.
This batch is complete for those checks; use the signed-probe section above next.

The user confirmed correct after the verify/load, enable/start and property
readback batch. Initial loaded/enabled, active/running, seaweedfs identity,
nonzero PID, zero automatic restarts and intended memory limits are
user-confirmed. Raw output/numeric PID were not supplied. Do not repeat startup.

Run these three read-only commands in Ubuntu:

1. Inspect follow-up state, start time, automatic restarts and current memory.
   Expect active/running, a nonzero PID and NRestarts=0. No raw PID baseline
   was supplied earlier, so do not assert numeric PID equality without one.

   ~~~bash
   sudo systemctl show seaweedfs.service -p ActiveState -p SubState -p MainPID -p ExecMainStartTimestamp -p NRestarts -p MemoryCurrent
   ~~~

2. Inspect all listening TCP sockets, including unexpected ports, without
   process arguments. SeaweedFS/weed rows should use 127.0.0.1 at HTTP ports
   8333/9333/18080/18888 and gRPC ports 18333/19333/28080/28888. Existing
   PostgreSQL/Redis/Kafka and SSH rows are expected separate infrastructure;
   preserve them. Inspect any wildcard/non-loopback SeaweedFS listener or
   missing expected port before treating listener verification as complete.

   ~~~bash
   sudo ss -ltnp
   ~~~

3. Query the S3 root without credentials. Bypass HTTP proxy environment settings,
   bound connection/total time and print only status, not a response body.
   Expected: HTTP 403. HTTP 000 or a connection error is not a denial pass;
   200 would need investigation before any storage acceptance claim.

   ~~~bash
   curl --noproxy '*' --connect-timeout 3 --max-time 10 -sS -o /dev/null -w 'HTTP %{http_code}\n' http://127.0.0.1:8333/
   ~~~

Review all outputs before signed verification. A 403 for this request is one
anonymous denial, not proof of correct credentials, bucket scope, byte roundtrip
or persistence. Those checks, stable operation under synthetic load and actual
VM reboot recovery remain pending. No runtime setting or credential is changed
by this batch. Local Bash syntax passes; actual VM results remain pending.
Reference: [SeaweedFS 4.48 authenticated S3 root route](https://raw.githubusercontent.com/seaweedfs/seaweedfs/4.48/weed/s3api/s3api_server.go).

## SeaweedFS initial service start (2026-10-25; user-confirmed)

The user confirmed this batch correct. Initial start/boot enablement and expected
property readback are user-confirmed without raw output/numeric PID. Commands
below are retained as history; the live read-only batch above is the next step.

The supplied eight-port ss query returned its column header only: no listeners
were present at that instant. Unit-creation and systemd-analyze success were not
separately supplied; recheck the unit as a gate before loading it. Do not repeat
the exclusive unit-writing block if the file already exists.

Run these three command lines in Ubuntu, stopping on any error:

1. Verify the installed unit, then reload systemd's configuration only if the
   verification exits successfully. Expect no output. This resolves the missing
   unit-verification evidence before startup; it does not start any service.

   ~~~bash
   sudo systemd-analyze verify /etc/systemd/system/seaweedfs.service && sudo systemctl daemon-reload
   ~~~

2. Enable SeaweedFS for future VM boots and start it now. Expect a Created symlink
   message for initial enablement; inspect any startup error before continuing.

   ~~~bash
   sudo systemctl enable --now seaweedfs.service
   ~~~

3. Read selected properties without printing arguments or runtime secrets.
   Expected: loaded/enabled, active/running, nonzero MainPID, seaweedfs user/group,
   NRestarts=0, MemoryHigh=805306368 and MemoryMax=1073741824 (bytes). Ordering may
   vary. A different result needs diagnosis; do not keep blindly restarting.

   ~~~bash
   sudo systemctl show seaweedfs.service -p LoadState -p UnitFileState -p ActiveState -p SubState -p MainPID -p NRestarts -p User -p Group -p MemoryHigh -p MemoryMax
   ~~~

Actual startup and properties remain pending. Initial active state is not S3
readiness or an authentication assertion. Next establish stable PID/restart
count, local-only HTTP/gRPC sockets, anonymous/foreign-bucket denials and an
authenticated synthetic object roundtrip, followed by retained data after restart.
VM reboot recovery and eventual application credential handoff remain separate.
Local Bash syntax validation does not run systemd or start any local/VM process.

## SeaweedFS systemd service (2026-10-25; port preflight passed, unit check repeated before start)

The user confirmed correct after the S3-file creation and metadata commands.
Record creation and root:seaweedfs 0750/0640 directory/file metadata as
user-confirmed, without raw output or secret values. Keep those credentials.
This checkpoint does not establish that S3 is running or authentication works.

Use the existing binary/account/data directory. The combined server keeps volume
data, master metadata and the default filerldb2 metadata under /var/lib/seaweedfs;
server.go sets the default filer-store directory from master.dir. No unverified
filer.dir flag is used. Ports explicitly avoid Sahha's 8080/8888 interfaces.
MemoryHigh/Max bound the service cgroup; GOMEMLIMIT is a Go runtime soft target,
not a substitute for the hard memory cap. Actual memory requirements remain a
live synthetic-load check. Localhost IP filters supplement explicit bind flags;
eBPF support/effective filtering is not assumed from a written unit alone.

Run these three commands in Ubuntu, stopping on an error:

1. Create the root-owned unit with mode 0644. The shell's noclobber setting
   refuses an existing unit rather than silently replacing it. Copy the complete
   block through EOF, which must be on its own line. Expect no output. This
   writes configuration only; it does not reload, enable or start the service.

~~~bash
sudo sh -c 'umask 022; set -C; cat > /etc/systemd/system/seaweedfs.service' <<'EOF'
[Unit]
Description=Sahha private SeaweedFS storage
After=network.target
StartLimitIntervalSec=60
StartLimitBurst=3

[Service]
Type=simple
User=seaweedfs
Group=seaweedfs
WorkingDirectory=/var/lib/seaweedfs
ExecStartPre=/usr/bin/test -r /etc/seaweedfs/s3.json
ExecStartPre=/usr/bin/test -w /var/lib/seaweedfs
ExecStart=/opt/seaweedfs-4.48/weed -config_dir=/etc/seaweedfs -logtostderr=true server -dir=/var/lib/seaweedfs -ip=127.0.0.1 -ip.bind=127.0.0.1 -master.dir=/var/lib/seaweedfs -master.port=9333 -master.port.grpc=19333 -master.telemetry=false -master.volumeSizeLimitMB=1024 -volume.port=18080 -volume.port.grpc=28080 -volume.max=8 -filer -filer.port=18888 -filer.port.grpc=28888 -filer.disableDirListing=true -s3 -s3.ip.bind=127.0.0.1 -s3.port=8333 -s3.port.grpc=18333 -s3.port.iceberg=0 -s3.port.lance=0 -s3.iam=false -s3.config=/etc/seaweedfs/s3.json
Environment=GOMEMLIMIT=768MiB
Restart=on-failure
RestartSec=5
TimeoutStopSec=60
UMask=0077
LimitNOFILE=65536
MemoryHigh=768M
MemoryMax=1G
NoNewPrivileges=yes
CapabilityBoundingSet=
PrivateTmp=yes
PrivateDevices=yes
ProtectHome=yes
ProtectSystem=strict
ReadWritePaths=/var/lib/seaweedfs
ProtectKernelTunables=yes
ProtectKernelModules=yes
ProtectControlGroups=yes
RestrictSUIDSGID=yes
IPAddressDeny=any
IPAddressAllow=localhost

[Install]
WantedBy=multi-user.target
EOF
~~~

2. Have the VM's systemd analyze the installed unit and referenced executables.
   Expect no output for this unit. Report any warning/error before continuing;
   this does not validate the Go application's flag parser or live behavior.

   ~~~bash
   sudo systemd-analyze verify /etc/systemd/system/seaweedfs.service
   ~~~

3. Check all eight HTTP/gRPC ports for conflicts. S3 gRPC 18333 is included
   explicitly in addition to the earlier seven-port preflight. Expect the
   column header only. Inspect an existing listener rather than killing it.

   ~~~bash
   sudo ss -ltnp '( sport = :8333 or sport = :9333 or sport = :18080 or sport = :18888 or sport = :18333 or sport = :19333 or sport = :28080 or sport = :28888 )'
   ~~~

The supplied port query returned the header only. Unit creation/verification
were not separately reported; the startup batch above gates reload on a fresh
verification instead of inferring success. Later
checks must establish actual service identity, local-only sockets, stable process
and bounded memory settings, denied anonymous/foreign-bucket access, authenticated
object roundtrip, restart persistence and eventual VM reboot recovery. No file
contents/credentials should be pasted into chat. Application settings will use
the same credential pair later, not a newly generated replacement.

Validation: local Bash syntax, unit/command structure and overwrite-refusal checks
pass; evidence is under infrastructure/.state/seaweedfs-validation. These checks
do not run Linux systemd-analyze or prove actual VM creation/startup/isolation.
References: [SeaweedFS 4.48 server flags and store defaults](https://raw.githubusercontent.com/seaweedfs/seaweedfs/4.48/weed/command/server.go),
[filer metadata path](https://raw.githubusercontent.com/seaweedfs/seaweedfs/4.48/weed/command/filer.go),
[Ubuntu execution settings](https://manpages.ubuntu.com/manpages/noble/man5/systemd.exec.5.html),
[resource and IP controls](https://manpages.ubuntu.com/manpages/noble/man5/systemd.resource-control.5.html),
and [systemd-analyze verify](https://manpages.ubuntu.com/manpages/noble/man1/systemd-analyze.1.html).

## SeaweedFS existing configuration inspection (2026-10-25; supplied inventory reviewed)

All requested inventory results have now been supplied: zero matching service
unit files; no weed/seaweedfs process lines; no candidate filenames or errors
from the bounded search below. The prior stat errors establish the expected
/etc/seaweedfs and s3.json paths are absent. No matching service/process/config
was found by these checks; this is not an exhaustive inventory of arbitrary
names or paths. Resume the S3 authentication-file creation batch in the next
section. Binary/account/data-directory installation remains user-confirmed and
does not need repetition. No VM mutation is claimed from these inspection steps.

Supplied first-check output: stat reports No such file or directory for both
/etc/seaweedfs and /etc/seaweedfs/s3.json. This establishes absence only at those
paths. Skip the JSON inspection below at the missing path. Before any creation,
obtain this read-only inventory instead:

~~~bash
systemctl list-unit-files --type=service --no-pager '*seaweed*' '*weed*'
~~~

~~~bash
ps -C weed,seaweedfs -o user=,pid=,comm=
~~~

~~~bash
sudo find /etc /opt /home/azureuser /var/lib/seaweedfs -maxdepth 4 -type f \( -iname '*seaweed*' -o -iname 's3*.json' -o -iname '*weed*.service' \) -print
~~~

The first command lists matching unit files and enablement. The second prints
only process owner, PID and command name; no matching process means no lines.
The final bounded search prints candidate paths, not contents. It is not an
exhaustive search of arbitrary filenames/locations. Inspect any missing-directory
or access error rather than treating that search subtree as verified empty.
Review returned units/paths before selecting the actual configuration or creating
new files. No mutation or existing-service state change is included.

The user believes the S3 setup may already be complete. Local prepared commands
and dry-run records alone did not prove absence on the VM. The credential-creation
batch below was deferred until the now-supplied read-only inventory was reviewed.
An agent SSH attempt to the recorded address returned connection-level
Permission denied before remote execution; no VM file or service was inspected.

Earlier read-only batch (retained for reference):

1. Inspect metadata for the expected configuration directory and JSON file.
   Expected prepared metadata is root:seaweedfs 750 for the directory and
   root:seaweedfs 640 for a regular JSON file. A missing-path error is useful
   inventory evidence; it does not trigger recreation.

   ~~~bash
   sudo stat -c '%U:%G %a %F %n' /etc/seaweedfs /etc/seaweedfs/s3.json
   ~~~

2. Inspect JSON identities, permissions and whether credential pairs are present.
   No access/secret-key values are printed. Report existing names and scope
   rather than treating any difference from the prepared template as absence.

~~~bash
sudo python3 - <<'PY'
import json
from pathlib import Path

path = Path("/etc/seaweedfs/s3.json")
if not path.is_file():
    print("S3 configuration file not found at the expected path.")
else:
    data = json.loads(path.read_text())
    identities = data.get("identities", [])
    print("Identity count:", len(identities))
    for identity in identities:
        print("Identity:", identity.get("name"))
        print("Permissions:", identity.get("actions", []))
        credentials = identity.get("credentials", [])
        print("Credential pair present:", any(c.get("accessKey") and c.get("secretKey") for c in credentials))
        print("Local-development credentials present:", any(c.get("accessKey") == "sahha-local-access-key" or c.get("secretKey") == "sahha-local-secret-key" for c in credentials))
PY
~~~

3. Discover existing service unit names and enablement without printing unit
   content, command arguments or environment secrets. Expect matching unit
   entries, or zero unit files listed if none match. This is an inventory,
   not a running/readiness/authentication assertion.

   ~~~bash
   systemctl list-unit-files --type=service --no-pager '*seaweed*' '*weed*'
   ~~~

Review all results before proposing changes. If a unit uses another S3 config
path, inspect that path next; missing /etc/seaweedfs/s3.json alone does not prove
the VM has no S3 authentication configuration. The actual supplied inventory is
summarized at the top of this section; JSON inspection at the absent path was skipped.

## SeaweedFS S3 authentication file (2026-10-25; user-confirmed)

The user confirmed this batch correct after the supplied inventory and creation
handoff. Creation and intended directory/file ownership/modes are user-confirmed;
raw outputs and credentials were not supplied. Preserve the file and do not repeat
credential generation. The following commands are retained as the completed
preparation record; the systemd section above is the current next VM batch.

The user confirmed the preceding installed-version, account and metadata checks
as correct. Raw outputs were not supplied; retain that evidence limit. The
installed 4.48 binary, dedicated non-login account and persistent-directory
preparation are user-confirmed. Storage startup/authentication is not yet proven.
The subsequent supplied inventory found no matching service or running process
and no candidate configuration paths in the bounded search. The expected S3
configuration directory/file are missing, so proceed with this creation batch.

Run these three commands in the Ubuntu SSH terminal, stopping on an error.

1. Create the root-managed configuration directory. Mode 0750 lets the seaweedfs
   group traverse/read it while keeping configuration writes with root. Expect
   no output.

   ~~~bash
   sudo install -d -o root -g seaweedfs -m 750 /etc/seaweedfs
   ~~~

2. Generate new independent credentials directly into the protected S3 JSON
   configuration. Paste the complete block, including the final PY line. It
   prints only a success message, never credentials. The exclusive/no-follow
   open refuses an existing destination, including a symbolic link; do not
   remove or rotate an existing file to make this command pass. Initial mode
   is 0600; after the content is written, ownership becomes root:seaweedfs and
   mode 0640 so the future storage process can read it. The bucket-scoped Admin
   grant accommodates the File Service's head/create-bucket path and object
   operations without a global Admin grant. Expect exactly:
   S3 authentication file created.

~~~bash
sudo python3 - <<'PY'
import grp
import json
import os
import secrets

group_id = grp.getgrnam("seaweedfs").gr_gid
config = {"identities": [{
    "name": "sahha-file-service",
    "credentials": [{"accessKey": secrets.token_hex(16), "secretKey": secrets.token_hex(32)}],
    "actions": ["Admin:sahha-medical-files"]
}]}
fd = os.open("/etc/seaweedfs/s3.json", os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
with os.fdopen(fd, "w", encoding="utf-8") as output:
    json.dump(config, output, indent=2)
    output.write("\n")
    output.flush()
    os.fchown(output.fileno(), 0, group_id)
    os.fchmod(output.fileno(), 0o640)
    os.fsync(output.fileno())
print("S3 authentication file created.")
PY
~~~

3. Read metadata only. Expect root:seaweedfs 750 for the directory and
   root:seaweedfs 640 for the regular JSON file. No secret contents are printed.

   ~~~bash
   sudo stat -c '%U:%G %a %F %n' /etc/seaweedfs /etc/seaweedfs/s3.json
   ~~~

Actual VM creation/metadata are pending. The File Service's matching protected
runtime settings will be derived from this file later, rather than generating
a second credential pair. Next prepare the loopback-only systemd unit; live
authenticated/unauthenticated and foreign-bucket denial checks, object roundtrip,
restart persistence and application integration remain separate gates.

Validation: Python and Bash syntax plus local synthetic creation/refusal checks
pass. Local mocks validate ownership/mode call intent, not Linux enforcement.
Reference: [SeaweedFS 4.48 bucket-scoped authorization](https://raw.githubusercontent.com/seaweedfs/seaweedfs/4.48/weed/s3api/auth_credentials.go).

## SeaweedFS binary/account/data directory (2026-10-18; user-confirmed 2026-10-25)

The supplied archive check reports OK at
/home/azureuser/sahha-seaweedfs-4.48.u9JNnC/linux_amd64.tar.gz. The extracted
program reports:

`version 30GB 4.48 530be3e37337488ecc34d58441e0bc476e121c93 linux amd64`

Download integrity, extraction and version execution pass from the supplied
output. The version banner's 30GB build label does not report allocated disk
space. The program has not been launched as a storage server.

Run these three commands in the Ubuntu SSH terminal:

1. Install the verified executable in a versioned root-owned program directory.
   Root ownership keeps the eventual service account from modifying its own
   executable. Expect no output on success; no daemon starts.

   ~~~bash
   sudo install -D -o root -g root -m 755 /home/azureuser/sahha-seaweedfs-4.48.u9JNnC/weed /opt/seaweedfs-4.48/weed
   ~~~

2. Look up or create a dedicated non-login system account/group for storage. This keeps
   storage process permissions separate from azureuser, Kafka and deployment.
   Its persistent data directory is created explicitly by command 3. Expect
   no output when a new account is created, or an existing passwd record.
   Preserve an existing identity; inspect any unexpected home/shell or error
   before service configuration. No account is deleted or recreated.

   ~~~bash
   getent passwd seaweedfs || sudo useradd --system --user-group --no-create-home --home-dir /var/lib/seaweedfs --shell /usr/sbin/nologin seaweedfs
   ~~~

3. Create the persistent data directory owned by seaweedfs, mode 0750. It is
   required for stored object bytes and metadata to survive normal restarts;
   this is service state, not an interactive user's workspace. Expect no output.

   ~~~bash
   sudo install -d -o seaweedfs -g seaweedfs -m 750 /var/lib/seaweedfs
   ~~~

Installation/account/directory checks were user-confirmed on 2026-10-25 after
the installed binary version, account record and stat commands were provided.
No raw output or numeric UID/GID was supplied. The following next-configuration
description is now expanded into the dated S3 authentication-file batch above.
Next configuration will create a root-managed S3 authentication file with
independent credentials and a systemd unit with loopback listeners. It must not
copy local-development credentials. No config, bucket, daemon startup or
storage authentication/persistence success is claimed by this preparation.
The Kafka VM execution question is resolved by the supplied live final PASS
recorded above. These storage steps remain separate from application runtime
credential handoff and event-flow verification.

Validation: reviewed supplied checksum/version output, account options against
the Ubuntu manual and Bash command syntax locally. This does not verify actual
VM ownership or service startup. No local project service was launched.
Reference: [Ubuntu useradd](https://manpages.ubuntu.com/manpages/noble/man8/useradd.8.html).

## SeaweedFS 4.48 download, integrity and version (2026-10-18; supplied output verified)

The supplied VM output establishes x86_64 architecture, /dev/root 61G total,
3.9G used and 58G available (7% usage), and no TCP listeners on the seven
queried storage ports. This is a preflight result, not a storage startup check.
The current local Windows baseline is 4.41; the VM will pin upstream 4.48,
identified from the official latest-release redirect on 2026-10-18. File Service
adapter compatibility still requires live VM storage/integration checks.

The official release asset is linux_amd64.tar.gz (approximately 43.9 MB). Its
published SHA-256 digest is:

`4a7d108384d044d95212d1342cdda9533fa55842c1c9b41f606ca3c8a9561124`

Run this batch in the same Ubuntu SSH session so sahhaWeedDir remains set.
These commands download and extract under a fresh private Azure-user home
directory. They do not use sudo, install a system binary or launch a server.

1. Create a fresh download directory and fetch the pinned Linux x86_64 archive
   from upstream over HTTPS. The dependency operator prevents download if
   directory creation fails. Expect curl download progress and a completed
   transfer. Keep the generated directory for the subsequent installation batch.

   ~~~bash
   sahhaWeedDir=$(mktemp -d /home/azureuser/sahha-seaweedfs-4.48.XXXXXX) && curl -fL --retry 3 --proto '=https' --tlsv1.2 -o "$sahhaWeedDir/linux_amd64.tar.gz" https://github.com/seaweedfs/seaweedfs/releases/download/4.48/linux_amd64.tar.gz
   ~~~

2. Verify the archive against the release page's published SHA-256. Expect
   /home/azureuser/sahha-seaweedfs-4.48.RANDOM/linux_amd64.tar.gz: OK. A mismatch
   or failed download must be resolved before extracting/running the binary.

   ~~~bash
   printf '%s  %s\n' '4a7d108384d044d95212d1342cdda9533fa55842c1c9b41f606ca3c8a9561124' "$sahhaWeedDir/linux_amd64.tar.gz" | sha256sum --check
   ~~~

3. After command 2 reports OK, unpack inside the fresh directory and print the
   program version. The version command runs only if tar succeeds. Expect
   a version line containing 4.48, linux and amd64; upstream may also print
   enterprise-edition information. This does not start storage.

   ~~~bash
   tar -xzf "$sahhaWeedDir/linux_amd64.tar.gz" -C "$sahhaWeedDir" --no-same-owner && "$sahhaWeedDir/weed" version
   ~~~

Local validation covered command/Bash syntax and upstream release/digest/
version-command review. The later supplied VM output verifies the matching
digest, extraction and version 4.48 linux amd64. Next install the verified binary
with root ownership, create the dedicated account/private persistent storage,
configure independent S3 credentials and supervise loopback-only storage with
systemd. Authentication/anonymous denial, persistence/restart and File Service
integration remain open. No local project service was started.

References: [SeaweedFS 4.48 release](https://github.com/seaweedfs/seaweedfs/releases/tag/4.48),
[official release assets and SHA-256 digests](https://github.com/seaweedfs/seaweedfs/releases/expanded_assets/4.48),
[4.48 version command](https://raw.githubusercontent.com/seaweedfs/seaweedfs/4.48/weed/command/version.go).

## Private file-storage preflight (2026-10-18; supplied output verified)

After the Kafka helper handoff, the user reported that it passed correctly.
Record the bundled Kafka result as user-confirmed; exact inventory/PASS output
was not supplied. No further Kafka provisioning batch is requested. Application
runtime credential handoff and real event-flow acceptance remain pending.

File Service uses SeaweedFS's S3-compatible API for private file bytes, with
PostgreSQL retaining metadata, grants and authorization. Browser traffic follows
Gateway -> File Service -> storage. Use the existing native port layout without
colliding with Gateway 8080 or Config Server 8888: S3 8333, master 9333, volume
18080, filer 18888, plus internal master/volume/filer ports 19333/28080/28888.
Storage listeners must bind loopback and stay closed in the Azure NSG. Install
on this existing VM; no additional paid Azure service is planned.

Run this batch in the Ubuntu SSH session:

1. Identify the CPU architecture so the download matches the VM. This is
   read-only; expect `x86_64` from the earlier Ubuntu banner.

   ~~~bash
   uname -m
   ~~~

2. Check the filesystem holding the planned `/var/lib/seaweedfs` data directory.
   This reports existing usage/available space and changes nothing. Expect a
   filesystem row with ample available space; report the actual values rather
   than assuming the earlier 60 GB disk still has the same free capacity.

   ~~~bash
   df -h /var/lib
   ~~~

3. Check the intended storage HTTP/internal ports for conflicts before starting
   anything. This is a read-only TCP-listener query. Expect the column header
   only if all ports are unused. Existing listeners require inspection before
   choosing ports or creating a service; do not terminate them blindly.

   ~~~bash
   sudo ss -ltnp '( sport = :8333 or sport = :9333 or sport = :18080 or sport = :18888 or sport = :19333 or sport = :28080 or sport = :28888 )'
   ~~~

VM results, pinned release/download verification, a dedicated storage OS account,
private persistent directories, independent VM credentials, loopback service
configuration, systemd startup and authenticated/anonymous storage checks remain
pending. Source-controlled local-development credentials are unsuitable for the
VM. These preflight commands do not install storage or change running services.
Reference: [SeaweedFS S3 API and gateway roles](https://github.com/seaweedfs/seaweedfs/wiki/Amazon-S3-API).

## Consolidated application Kafka setup (2026-10-18; explicit VM confirmation pending)

The user confirmed the post-SASL service-state, renewed controller certificate
requirement and self-checking wrong-password results, without supplying raw
output. Installation/TLS/technical SCRAM setup is finished at that evidence level.
The remaining Kafka operator work is application topics, identities, ACLs and
verification. Estimate 30-60 minutes assuming checks pass, including transfer and
review; this is separate from application deployment and CI/CD.

Use `scripts/azure_kafka.py` to consolidate those changes. It requires root on
`sahha-demo-vm`, the existing Kafka 4.3.1 binaries and cluster
`8GgFebaBSvCO9YkQUXSiNg`, the current loopback SASL_SSL/default-deny broker settings
and the existing root-only administrator client. It does not reinstall, restart,
format Kafka, change the broker configuration or rotate saved passwords.

The application code defines this exact access matrix:

| Service / SCRAM username | Produces | Consumes / group |
| --- | --- | --- |
| auth / sahha-auth-service | sahha.auth.security-events.v1 | None |
| organisation / sahha-organisation-service | sahha.organisation.events.v1 | None |
| patient / sahha-patient-service | sahha.patient.events.v1 | None |
| scheduling / sahha-scheduling-service | sahha.scheduling.appointments.v1 | sahha.clinical.consultations.v1 / sahha-scheduling-clinical-v1 |
| clinical / sahha-clinical-service | sahha.clinical.consultations.v1 | None |
| communication / sahha-communication-service | sahha.communication.messages.v1; sahha.communication.referrals.v1 | None |
| file / sahha-file-service | sahha.file.medical-files.v1 | None |
| notification / sahha-notification-service | None | appointments / sahha-notification-appointments-v1; messages / sahha-notification-communication-v1; referrals / sahha-notification-referrals-v1 |

Audit has no Kafka integration in the current implementation; gateway, config and
discovery likewise receive no Kafka credentials. Topics use one partition and one
replica for this single-node demo. Existing unexpected topology stops the helper,
which never resizes or deletes business topics.

The 35 ACL entries are literal, restricted to 127.0.0.1 and the exact service
principal: Write/Describe owned producer topics, Read/Describe consumed topics,
Read exact consumer groups, and cluster IdempotentWrite only for the seven
producers. No application gets Create/Delete/Alter/All or superuser rights.
Unexpected application grants or wildcard-principal ACLs stop the run rather than
being silently removed. Other principals' unrelated ACLs are preserved.

Run these **three commands in Windows PowerShell**, using the same `$sahhaKey`
variable as the existing SSH connection. The address below is the user's last
working VM address; use the current address if Azure has changed it. `-t` permits
the remote sudo prompt. Run command 3 only after command 2 completes successfully
and its plan matches the intended eight services/topics.

1. Transfer the helper so all remaining changes can be executed together. Expect
   SCP progress and a normal prompt; the file contains no real credentials.

   ~~~powershell
   scp -i "$sahhaKey" "C:\Users\LENOVO\Desktop\sahha\scripts\azure_kafka.py" azureuser@158.158.50.10:/home/azureuser/azure_kafka.py
   ~~~

2. Inspect the live cluster and calculate missing resources without creating
   topics, service credentials or ACLs. If none exist yet, expect
   `Plan: 8 new topics, 8 new service identities, 35 missing ACL entries.` followed
   by `No topics, credentials, ACLs or broker settings changed.` Lower counts
   are possible on a rerun. A STOP/error requires diagnosis before apply.

   ~~~powershell
   ssh -t -i "$sahhaKey" azureuser@158.158.50.10 "sudo python3 /home/azureuser/azure_kafka.py plan"
   ~~~

3. Create only missing resources and run the live checks. Expect progress without
   passwords, eight login/admin-denial PASS lines, synthetic roundtrip/denial PASS
   and finally `PASS: Kafka application provisioning and checks complete. Runtime
   app integration remains pending.` Allow several minutes for the Kafka CLI
   processes; a running command with no fresh line is not automatically stuck.

   ~~~powershell
   ssh -t -i "$sahhaKey" azureuser@158.158.50.10 "sudo python3 /home/azureuser/azure_kafka.py apply"
   ~~~

Passwords/client files are staged under
`/etc/sahha/kafka-services/SERVICE/`: root-owned directories 0700 and files 0600.
Each client uses only its own bounded password provider plus public CA trust and
hostname verification. It does not receive the node keystore or administrator
credential. Later runtime setup must supply each service only its own secret and
SASL settings; these operator client files alone do not configure Spring Boot.
Keep them off GitHub, CI artifacts and chat. Reruns preserve saved passwords and
skip existing SCRAM registration; an existing identity without its managed local
secret is refused. Partial runs retain business resources for recovery.

Verification authenticates each service using allowed-topic offsets and checks
cluster-administration rejection. A freshly generated synthetic topic receives
eight denied foreign-topic writes before any test grants. Temporary literal ACLs
then permit auth to publish and notification to consume one synthetic message;
notification's access to a different group must be rejected. The helper removes
only this run's temporary ACLs/topic and any saved test group, then checks topic
absence and the exact application ACL set. Normal exceptions trigger cleanup.
An abrupt VM/process kill can leave synthetic resources/grants; subsequent runs
refuse unexpected managed ACLs, requiring targeted cleanup using the reported
resource names. Business data is never used for test messages or deleted.

The `verify` mode repeats checks without provisioning business resources; it does
create and clean temporary synthetic resources. Timeouts, wrong passwords and
connection failures do not count as authorization denials. CLI raw error output is
not printed because it may contain sensitive values; STOP does not imply rollback
of earlier successful provisioning steps.

Local validation: `python -B -m unittest discover -s scripts -p test_azure_kafka.py -v`
passed 18 tests on Windows. Coverage includes source topic/group contracts,
permissions, credential preservation, strict inventory parsing, secret transport,
plan/apply reruns and success/failure cleanup. Kafka is modeled and POSIX metadata
uses fixtures/mocks. The later user report confirms the bundled VM step without
raw output; it does not turn mocked local tests into independently collected VM
evidence. No project process was started for the local tests. Application event flows, service runtime
permissions, VM reboot recovery and overall release acceptance remain open.

References: [Kafka authorization and ACLs](https://kafka.apache.org/43/security/authorization-and-acls/),
[Kafka 4.3 ConfigCommand](https://raw.githubusercontent.com/apache/kafka/4.3/core/src/main/scala/kafka/admin/ConfigCommand.scala),
[Kafka 4.3.1 AclCommand](https://raw.githubusercontent.com/apache/kafka/4.3.1/tools/src/main/java/org/apache/kafka/tools/AclCommand.java),
[Kafka 4.3 console consumer](https://raw.githubusercontent.com/apache/kafka/4.3/tools/src/main/java/org/apache/kafka/tools/consumer/ConsoleConsumer.java).

## Post-SASL state, controller protection and wrong-password denial (user-confirmed)

Check the new running process and both authentication boundaries after the SASL
transition. The controller probe intentionally returns a TLS error; the final
probe returns a public PASS only when the intended SCRAM rejection is observed.

~~~bash
sudo systemctl show kafka -p ActiveState -p SubState -p MainPID -p NRestarts
sudo timeout 10s openssl s_client -connect 127.0.0.1:9093 -CAfile /etc/kafka/tls/ca.crt -verify_ip 127.0.0.1 -verify_return_error -tls1_3 -brief -ign_eof < /dev/null
sudo python3 -c 'import os, subprocess; from pathlib import Path; os.umask(0o077); text=Path("/etc/sahha/kafka-admin/client.properties").read_text(); marker="${directory:/etc/sahha/kafka-admin:admin.password}"; assert text.count(marker)==1, "Expected one administrator password reference; stop"; bad=text.replace(marker,"deliberately-incorrect-sahha-password"); r=subprocess.run(["env","--chdir=/etc/sahha/kafka-admin","LOG_DIR=/etc/sahha/kafka-admin","/opt/kafka_2.13-4.3.1/bin/kafka-metadata-quorum.sh","--bootstrap-server","127.0.0.1:9092","--command-config","/dev/stdin","describe","--status"],input=bad.encode(),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=90); out=r.stdout.decode("utf-8","replace"); ok=r.returncode!=0 and "SaslAuthenticationException" in out and "invalid" in out.lower() and "credential" in out.lower(); Path("/etc/sahha/kafka-admin/wrong-password-test.log").write_text(out) if not ok else None; assert ok, "Expected invalid-credential rejection not observed; see /etc/sahha/kafka-admin/wrong-password-test.log"; print("PASS: incorrect SCRAM password rejected.")'
~~~

1. Expect active/running, a nonzero MainPID and NRestarts=0. Review actual state
   rather than assuming the earlier process/stability check still applies.
2. Probe controller 9093 without a client certificate after the security change.
   Expect certificate required/TLS alert 116. This checks that controller mTLS
   remains required while broker clients now use SASL over TLS. A timeout or
   refused connection is not this negative test's passing evidence.
3. Read only the root-owned administrator client configuration, replace exactly
   one password-provider reference with a deliberately incorrect public test
   value in memory and pass it through stdin to a bounded root CLI. Expect PASS:
   incorrect SCRAM password rejected. Require nonzero exit, SaslAuthenticationException
   and invalid/credential message evidence. Other failures or successful login
   cause the check to fail; unexpected output is saved privately in
   /etc/sahha/kafka-admin/wrong-password-test.log for diagnosis.

VM check results remain pending. The probe does not read or change admin.password,
update Kafka credentials or modify the saved client configuration. It preserves
username, TLS protocol/mechanism, CA trust and hostname verification in the test.
There is no restart or format in this batch. Actual application credential/ACL
provisioning and denial/scope tests remain subsequent work.

Local mocked validation passed intended rejection, preserved client bytes,
refusal to accept success/network/other-SASL errors/timeouts, and missing-reference
rejection before network calls. Root umask/subprocess behavior was mocked; real
Linux stdin and authentication rejection require VM output. Evidence:
infrastructure/.state/kafka-tls-validation/wrong-scram-password-validation.json.

Reference: [Kafka 4.3.1 SASL authentication exception and cause](https://kafka.apache.org/43/javadoc/org/apache/kafka/common/errors/SaslAuthenticationException.html).

## Remaining deployment work and planning estimate (2026-10-17)

This estimate covers the existing native demonstration VM and repeatable Azure
DevOps CI/CD, with synthetic data and the current internship scope. It is an
engineering estimate, not a provider promise or evidence of completed work.

| Stage | Remaining work | Focused effort estimate |
| --- | --- | --- |
| Kafka security | Runtime TLS/trust settings, listener security, SCRAM identities, topics/ACLs and live positive/denial tests | 2-4 hours |
| Storage and Redis integration | Private S3-compatible storage, credentials/policies and application Redis settings | 3-5 hours |
| Application runtime | Reviewed VM profiles, JWT signing keys, per-service secrets/users, systemd/memory bounds and Flyway startup | 4-7 hours |
| HTTPS and routing | Domain/DNS readiness, website certificate and frontend/Gateway/WebSocket reverse-proxy routing | 2-3 hours |
| Azure DevOps CI/CD | Agent environment registration/service, GitHub source connection, build/test/artifacts, restricted promotion helper and health/rollback jobs | 5-8 hours |
| Release acceptance | Synthetic end-to-end workflow, permission denials, outstanding acceptance fixes, reboot/recovery and rollback/backup checks | 4-8 hours |

Total: approximately 20-35 focused hours, roughly 3-5 full working days. The
interactive three-command batches spread this across multiple sessions while
reducing handoff overhead compared with the earlier single-command format.
Access/DNS/CI queue waits, VM availability and larger application fixes can extend
calendar time or effort. The Phase 8 booking-retry-after-rescheduling issue remains
an explicit verification/fix gate; complete release readiness is not established
merely by successful service startup. Pipeline YAML and agent registration are
still pending. No resource provisioning, live release or phase completion is
claimed by this planning update.

Reference: [Azure Pipelines Environment VM deployment resources](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/environments-virtual-machines?view=azure-devops).

References: [Azure Pipelines Environment VM resources](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/environments-virtual-machines?view=azure-devops),
[Linux agents](https://learn.microsoft.com/en-us/azure/devops/pipelines/agents/linux-agent?view=azure-devops).

## Current boundary

The user reports Java 21 and PostgreSQL 18/main installed and checked. On
2026-10-09 the user supplied the VM database helper's successful init output:
nine own-service logins, nine wrong-password denials and 72 cross-service denials,
with restricted-role/schema checks and credentials saved privately. Empty
database/account provisioning is verified from that output; do not rerun init.
Redis authentication, 256 MiB/noeviction, disabled persistence and local listeners
passed the supplied restart checks; later post-boot local listeners also pass.
The initial and recursive Kafka inventories found no matches in the searched locations.
The supplied Kafka 4.3.1 archive SHA-512 matches Apache's published value and
the user confirms successful extraction/CLI version 4.3.1 and the dedicated
kafka account (UID 999, GID 988, non-login shell). The installed binaries
under /opt are now user-confirmed with root:root 755 on the installation root
and startup script. The three runtime directories are user-confirmed as
kafka:kafka 750. The user advanced after /etc/kafka creation; writing the
broker settings is acknowledged and root:kafka 750/640 on the directory/file
is user-confirmed. The first storage inspection failed parsing the protocol map.
Supplied grep output confirms the three repaired listener settings. After the
October 10 shutdown and subsequent reconnection, the user supplied storage-info
output showing /var/lib/kafka/data found and not formatted. Configuration parsing
now passes. The corrected directory inspection later returned no output according
to the user, confirming empty, readable storage. Formatting and stored cluster/node
identity were subsequently verified. Supplied systemd status/logs now confirm
Kafka 4.3.1 started as node 1 on October 11 at 15:52 UTC with the intended heap,
configuration and log paths. Later socket/quorum checks, message roundtrip,
controlled restart persistence and probe cleanup passed supplied/confirmed
results. The user confirmed creation of Kafka's boot startup link; a real VM
reboot is not verified. Client security and application integration remain
pending. The earlier
shutdown trigger and allocation state during the interruption remain unknown.
Flyway creates application tables on
correctly configured service startup;
Hibernate remains in validate mode. The helper does not run migrations, seed
accounts, change PostgreSQL configuration, or start application services.

Redis application integration, Kafka, private file storage, stable signing keys,
reviewed non-local
runtime configuration, per-service OS isolation, process supervision, HTTPS/Gateway
routing, demo seeding and live acceptance remain to be configured/verified. Never
activate local/synthetic profiles on this VM. Do not upload the whole worktree:
it contains ignored credentials and retained local state. Application delivery
will use reviewed JARs/frontend assets and non-secret configuration separately.

## One-time automatic database setup

Already completed on this VM according to the supplied PASS output. These steps
are retained as the setup record; use verify for a later recheck, not init.

The self-contained Python 3 helper uses the PostgreSQL 18 client installed with
the server. No pip packages, Node runtime or build tools are needed for it.

1. In a new LOCAL Windows PowerShell terminal, upload only the helper:

   ~~~powershell
   scp -i "C:\Users\LENOVO\Downloads\sahha-demo-vm_key.pem" "C:\Users\LENOVO\Desktop\sahha\scripts\azure_database.py" azureuser@158.158.50.10:/home/azureuser/azure_database.py
   ~~~

   Use the verified SSH host identity; never bypass host checking. If the IP
   changes, confirm it in Azure and verify the host before reconnecting.

2. In the Ubuntu SSH session, check prerequisites without database writes:

   ~~~bash
   sudo /usr/bin/python3 -I -B /home/azureuser/azure_database.py check
   ~~~

   Expected: PostgreSQL 18, loopback only, btree_gist available, all nine target
   database/role names unused. If the earlier manual setup was already run, this
   refuses; stop and review rather than deleting or adopting those resources.

3. Only after that passes, initialise once:

   ~~~bash
   sudo /usr/bin/python3 -I -B /home/azureuser/azure_database.py init
   ~~~

   This saves all nine unique random passwords before creating databases, revokes
   public database/schema access, and runs verification. No password entry is
   needed and none are printed. Keep TCP 5432 closed in the NSG.

4. Later, verify again without database writes or password rotation:

   ~~~bash
   sudo /usr/bin/python3 -I -B /home/azureuser/azure_database.py verify
   ~~~

Expected summary: nine own-database logins, nine wrong-password denials and 72
cross-database denials, plus restricted-role, ownership and schema checks. Send
only the summary or sanitised STOP message, not credentials or raw database logs.
Verify uses an operation lock and temporary private password files.

If interrupted or failed, preserve all saved files/databases and request review.
Init never overwrites, rotates, adopts, drops or resets existing resources. Partial
setup is retained for investigation, not automatically repaired or rolled back.

## Native Redis installation (verified from supplied VM output)

The user supplied redis-server/tools version 5:7.0.15-1ubuntu0.24.04.5, active
status, PONG and listeners only on 127.0.0.1:6379 and [::1]:6379. Peer Address
wildcards in ss output are not public listeners. Installation/connectivity are
verified from that output; the commands below are retained as a setup record.

In the Ubuntu SSH session, install the Ubuntu repository packages and enable the
service. Do not add an Azure Redis resource or open NSG port 6379:

~~~bash
sudo apt update
sudo apt install -y redis-server redis-tools
sudo systemctl enable --now redis-server
dpkg-query -W redis-server redis-tools
systemctl is-active redis-server
redis-cli -h 127.0.0.1 -p 6379 ping
sudo ss -ltnp '( sport = :6379 )'
~~~

Review the installed package revision, active status, PONG and loopback-only
listeners (127.0.0.1 and optionally ::1). If a listener is 0.0.0.0, [::] or *,
stop Redis and review its bind configuration before continuing. Do not paste
passwords or full configuration files. This initial package/connectivity check
did not complete Redis security or application integration. The subsequent
authentication/memory checkpoint below supersedes that initial state.
Auth supports AUTH_REDIS_PASSWORD; Communication can consume the standard Spring
SPRING_DATA_REDIS_PASSWORD override. Final per-service runtime credentials still
need configuration and verification; no application code change is needed here.

## Redis authentication and memory settings (verified from supplied VM output)

On 2026-10-10 the user supplied the completed configuration/restart output:
active service, unauthenticated NOAUTH, authenticated PONG, maxmemory 268435456,
noeviction, protected-mode yes, empty save and appendonly no. Both listeners are
loopback only. After the intervening VM shutdown and boot, ss again shows only
127.0.0.1:6379 and [::1]:6379. The transcript does not establish the shutdown
trigger or Azure deallocation; post-boot authentication/settings were not repeated.
This verifies the host settings, not application integration or per-service ACLs.
The setup commands below are a historical record: retain the existing password
and do not repeat generation or append a second configuration block.

Do not share the generated password or the complete Redis configuration in chat.
Generate one password in the VM terminal and save it privately in a password
manager for the later runtime configuration. The generation command has no secret
argument, but its OUTPUT is secret:

~~~bash
openssl rand -hex 32
sudo cp -a --update=none /etc/redis/redis.conf /etc/redis/redis.conf.before-sahha
sudo nano /etc/redis/redis.conf
~~~

Append this block ONCE at the bottom, replacing the password placeholder with the
generated hex value before saving. A final save-empty directive clears preceding
snapshot schedules. Keep other distro service, logging and directory settings.

~~~text
# Sahha demo
bind 127.0.0.1 -::1
protected-mode yes
maxmemory 256mb
maxmemory-policy noeviction
save ""
appendonly no
requirepass REPLACE_WITH_GENERATED_PASSWORD
~~~

In nano, Ctrl+O then Enter saves; Ctrl+X exits. Restrict config access and restart:

~~~bash
sudo chown root:redis /etc/redis/redis.conf
sudo chmod 640 /etc/redis/redis.conf
sudo systemctl restart redis-server
systemctl is-active redis-server
redis-cli -h 127.0.0.1 -p 6379 ping
sudo ss -ltnp '( sport = :6379 )'
~~~

Expected: active, NOAUTH Authentication required, and only loopback listeners.
If restart fails, stop here and request review; do not paste the entire config or
raw logs, which can include a malformed secret-bearing directive. No automatic
rollback or reset is intended. The retained backup predates password configuration.

Connect with a hidden password prompt (not a password in command arguments):

~~~bash
redis-cli -h 127.0.0.1 -p 6379 --askpass
~~~

Inside redis-cli, run these non-secret checks and then exit:

~~~text
PING
CONFIG GET bind protected-mode maxmemory maxmemory-policy save appendonly
QUIT
~~~

Expected: PONG, loopback bind, protected-mode yes, maxmemory 268435456,
maxmemory-policy noeviction, save empty and appendonly no. Send only these checks'
output, not the password, CONFIG GET requirepass, ACL output or configuration file.
The 256 MiB setting limits Redis-accounted data memory, not total RSS. Noeviction
avoids removing rate-limit counters under pressure; memory-growing writes instead
fail. Existing Auth/Communication fallback handling was inspected but still needs
cloud integration validation. These are initial local demo server settings, not
a completed application-role ACL design or production cache/secret-management claim.

## Existing Kafka inventory (completed from supplied VM output)

The user questioned whether Kafka was already downloaded and configured.
The supplied transcript verifies Redis, while the local Windows Kafka baseline
does not establish VM installation. The initial read-only commands below have
already been run: the user supplied 0 matching unit files, an ss header without
listener rows, and no displayed matching paths. They are retained as history,
not instructions to repeat:

~~~bash
systemctl list-unit-files '*kafka*' --no-pager
sudo ss -ltnp '( sport = :9092 or sport = :9093 )'
ls -d /opt/*kafka* /home/azureuser/*kafka* 2>/dev/null
~~~

These empty results do not prove Kafka is absent: another path, service name
or port may have been used, and the last command hid errors. The subsequent
recursive read-only search below also returned no matches or displayed errors.
The first attempt split the line after -iname and failed; the corrected command
completed. These commands are retained as the inventory record:

~~~bash
sudo find /opt /usr/local /home /root /etc /var/lib /tmp /var/tmp -iname '*kafka*' -print
~~~

- sudo allows directory traversal where ordinary users lack access.
- find searches the listed directory trees recursively. /opt and /usr/local
  cover common software installations; /home and /root cover user downloads;
  /etc covers configuration; /var/lib covers persistent service data; /tmp and
  /var/tmp cover temporary downloads/extraction.
- -iname matches names case-insensitively. The quoted *kafka* pattern matches
  any name containing kafka; quotes leave wildcard handling to find.
- -print displays matching file/directory/link paths. No file contents are read
  by the search, no configuration is changed and no service is started/stopped.
  Errors remain visible. Output can include client libraries or documentation,
  so matches must be inspected before concluding a broker is installed.
- No output and no errors means no matching names in these trees; renamed files,
  other locations and symlink targets outside the trees can still be missed.

No existing Kafka installation was found in these locations. Preserve unrelated
files and use a fresh staging directory for acquisition. Explain each subsequent
command's purpose, arguments/options, effects and expected output as requested
by the user.

## Kafka 4.3.1 download and checksum (verified from supplied VM output)

The user supplied the archive SHA-512 and full path on 2026-10-10:
 /home/azureuser/sahha-kafka-4.3.1.aztWII/kafka_2.13-4.3.1.tgz
The full 128-character checksum exactly matches Apache's official checksum below.
This confirms the supplied archive fingerprint, not a separate PGP signature
check or agent-run VM verification. Keep this archive; do not repeat acquisition.
The commands below are the completed setup record.

Use the same version as scripts/synthetic/kafka-runtime.mjs. Apache's release
index and SHA-512 were rechecked on 2026-10-10. Run each command as a single line,
in order in the same Ubuntu SSH session. Stop on an error.

1. Create a fresh private staging directory and remember its path:

~~~bash
sahhaKafkaStage=$(mktemp -d /home/azureuser/sahha-kafka-4.3.1.XXXXXX)
~~~

mktemp -d creates a directory; the six X characters are replaced by a unique
suffix. The assignment and $(...) save the resulting path in the shell variable
sahhaKafkaStage. It normally prints nothing because output is captured.
It creates only this directory, owned by the current user, and needs no sudo.
The variable lasts for this shell session; an SSH reconnect does not retain it.

2. Download the official archive into that directory:

~~~bash
curl --fail --show-error --location --output "$sahhaKafkaStage/kafka_2.13-4.3.1.tgz" https://downloads.apache.org/kafka/4.3.1/kafka_2.13-4.3.1.tgz
~~~

curl transfers the file over HTTPS; --fail reports HTTP errors such as 404;
--show-error keeps error reporting enabled; --location follows HTTP redirects;
--output selects the local destination. Quotes preserve the path as one argument.
The URL identifies Apache's Kafka 4.3.1 binary archive, approximately 130 MiB.
This writes that archive (or a partial file if interrupted); it does not extract,
execute, configure or start Kafka. Expect a progress meter and return to the prompt.
Only proceed if the download completes without an error.

3. Compute the downloaded archive's SHA-512 fingerprint:

~~~bash
sha512sum "$sahhaKafkaStage/kafka_2.13-4.3.1.tgz"
~~~

sha512sum reads the file without changing it and prints a 128-character hexadecimal
hash followed by the full filename. Printing a hash is not itself verification.
Supply that line for comparison with Apache's published value before extraction:

~~~text
c7d7b2318cb51aa0c61d3246a51c349210073c5c9b754947ef965a439f2f939e8600f204e134a75ac31faf3829c9370960ef7c6a9886c8a1dbf0339a21f4c54c
~~~

The download and matching checksum are recorded above. The user subsequently
confirmed successful extraction and the expected CLI version 4.3.1. Supply one
command at a time, explain it fully and wait for the result before advancing.

## Kafka extraction and CLI version (user-confirmed)

The user confirmed the expected 4.3.1 version after extraction on 2026-10-10.
Raw CLI output was not supplied. This is a user-confirmed tool launch, not broker
or application readiness. The extraction command is retained as history:

~~~bash
tar -xzf /home/azureuser/sahha-kafka-4.3.1.aztWII/kafka_2.13-4.3.1.tgz -C /home/azureuser/sahha-kafka-4.3.1.aztWII --keep-old-files
~~~

- tar reads and unpacks the archive. -x requests extraction, -z decompresses
  gzip, and -f identifies the archive file immediately following those flags.
- -C selects the existing staging directory as the extraction destination.
  It does not change the interactive shell's current directory.
- --keep-old-files refuses to replace existing files. If the command reports
  existing files or another error, preserve the directory and review the error
  before retrying; do not remove that guard.
- No sudo is used. Extraction creates the kafka_2.13-4.3.1 directory and its
  contents under the staging directory, leaving the original archive in place.
  It does not execute Kafka, format storage, configure services or open ports.
- Successful extraction normally prints nothing and returns to the prompt.

The completed version check used:

~~~bash
/home/azureuser/sahha-kafka-4.3.1.aztWII/kafka_2.13-4.3.1/bin/kafka-topics.sh --version
~~~

The script invokes Kafka's topic CLI with Java; --version prints the version and
exits without starting the broker or creating topics. The user confirms 4.3.1.

## Kafka service account (user-confirmed)

The user reported kafka UID 999, primary/member GID 988 and confirmed the expected
getent passwd entry with /var/lib/kafka and /usr/sbin/nologin. These numeric IDs
need not match and must not be changed to match an example. The creation command
below is retained as a completed setup record; do not rerun it:

~~~bash
sudo useradd --system --user-group --home-dir /var/lib/kafka --no-create-home --shell /usr/sbin/nologin kafka
~~~

- sudo permits the account-management operation; useradd creates a Linux account.
- --system selects a service/system account rather than a normal human account.
- --user-group creates a matching kafka group and makes it the primary group.
- --home-dir /var/lib/kafka records the planned home/data location in the account.
- --no-create-home prevents this operation from creating that directory. Its
  ownership and permissions will be established in a separate subsequent step.
- --shell /usr/sbin/nologin prevents a normal interactive login shell while
  allowing systemd to run the broker under this account.
- kafka is the account name. No password is supplied; useradd creates a locked
  password by default, and this command grants no sudo or supplementary groups.

This changes the VM's user/group records only; it does not start Kafka, open
ports or configure the broker. Normally it prints nothing. If the account or
group already exists, report the error and inspect the existing identity rather
than modifying, deleting or automatically adopting it. After success, verify the
identity before installing binaries or assigning filesystem ownership.
The completed read-only checks were id kafka (user and group memberships) and
getent passwd kafka (home path and login shell). Account state is recorded from
the user's reports; data-directory creation and broker startup are still pending.

## Root-owned Kafka program installation (user-confirmed)

The user confirmed root:root 755 for /opt/kafka_2.13-4.3.1 and its broker startup
script after installation. These are two metadata checks, not a recursive audit.
The command below is retained as completed setup history:

~~~bash
sudo tar -xzf /home/azureuser/sahha-kafka-4.3.1.aztWII/kafka_2.13-4.3.1.tgz -C /opt --no-same-owner --no-same-permissions --keep-old-files
~~~

- sudo permits writes under /opt and runs extraction as root.
- tar unpacks the archive: -x extracts, -z decompresses gzip, and -f identifies
  the following archive path.
- -C /opt chooses /opt as the destination; the archive contains the
  kafka_2.13-4.3.1 top-level directory, so installation is version-specific.
- --no-same-owner uses the extracting user's ownership (root here), ignoring
  the original archive owner's numeric identity.
- --no-same-permissions applies the extracting process's umask to archived
  permission bits instead of preserving every archived permission.
- --keep-old-files refuses to overwrite existing files; if it reports a
  collision or partial failure, preserve state and review before retrying.

This creates the distribution under /opt/kafka_2.13-4.3.1 and preserves both the
archive and staging copy. It does not run scripts, format Kafka storage or start
a broker/service. Success normally prints nothing. The user confirmed the
expected output of this read-only ownership check:

~~~bash
stat -c '%U:%G %a %n' /opt/kafka_2.13-4.3.1 /opt/kafka_2.13-4.3.1/bin/kafka-server-start.sh
~~~

stat reads metadata; -c formats user/group (%U:%G), numeric permissions (%a) and
path (%n). Both reported root:root 755. Execution as kafka is still pending.

## Kafka writable runtime directories (user-confirmed)

The user confirmed kafka:kafka 750 for all three paths below. Retain the creation
command as setup history; directory creation need not be repeated:

~~~bash
sudo install -d -o kafka -g kafka -m 750 /var/lib/kafka /var/lib/kafka/data /var/log/kafka
~~~

- sudo permits creating/changing these system directories.
- install is a filesystem utility here, not a package download or Kafka startup.
- -d creates the listed directories; -o kafka and -g kafka assign their owner
  and group; -m 750 sets owner read/write/traverse, group read/traverse and no
  access for other users.
- /var/lib/kafka creates the home path recorded on the service account.
- /var/lib/kafka/data will hold persistent Kafka event segments and KRaft
  metadata. It is not disposable application logging.
- /var/log/kafka will hold diagnostic logs used to troubleshoot the process.

The command creates directories and sets their ownership/modes; if named
directories already exist, those attributes can be updated without deleting
their contents. It does not format storage, start Kafka or change the installed
program files. Success normally prints nothing. The user confirmed the expected
output from this read-only metadata check:

~~~bash
sudo stat -c '%U:%G %a %n' /var/lib/kafka /var/lib/kafka/data /var/log/kafka
~~~

sudo permits access inside the restricted parent; stat reads user/group, octal
permissions and path. All three are confirmed as kafka:kafka 750.
Later broker configuration must set log.dirs=/var/lib/kafka/data and its service
environment must set LOG_DIR=/var/log/kafka so the program directory stays
root-owned and Kafka writes only to its intended runtime paths.

## Kafka configuration directory (creation acknowledged by user)

The user advanced after the following command. Separate directory metadata
output has not yet been supplied; retain it as the creation record:

~~~bash
sudo install -d -o root -g kafka -m 750 /etc/kafka
~~~

- sudo permits directory management under /etc; install is the filesystem utility.
- -d creates a directory, -o root assigns root ownership and -g kafka assigns
  the Kafka group so the service account can access configuration.
- -m 750 gives root read/write/traverse, the kafka group read/traverse and other
  users no access. Group write permission is absent.
- /etc/kafka is the destination for the broker settings and related configuration.

The command creates the directory or updates its ownership/mode if it exists,
without deleting contents. It does not create a configuration file, change
broker settings or start Kafka. Success normally prints nothing. The user has
acknowledged this step; writing/checking the configuration file is next.

## Broker configuration file (save and permissions user-confirmed)

Run one command in Ubuntu:

~~~bash
sudo nano /etc/kafka/server.properties

~~~

sudo opens the nano terminal editor with permission to save under /etc/kafka.
The path selects the broker configuration file. Paste this file content into
the editor (it is configuration text, not shell commands):

~~~properties
# Single-node KRaft demo
process.roles=broker,controller
node.id=1
controller.quorum.bootstrap.servers=127.0.0.1:9093

# Connections stay inside this VM
listeners=PLAINTEXT://127.0.0.1:9092,CONTROLLER://127.0.0.1:9093
advertised.listeners=PLAINTEXT://127.0.0.1:9092,CONTROLLER://127.0.0.1:9093
inter.broker.listener.name=PLAINTEXT
controller.listener.names=CONTROLLER
listener.security.protocol.map=PLAINTEXT:PLAINTEXT,CONTROLLER:PLAINTEXT

# Event data and explicit topic creation
log.dirs=/var/lib/kafka/data
num.partitions=1
default.replication.factor=1
auto.create.topics.enable=false

# Internal topics for a single broker
offsets.topic.replication.factor=1
offsets.topic.num.partitions=1
transaction.state.log.replication.factor=1
transaction.state.log.min.isr=1
transaction.state.log.num.partitions=1
share.coordinator.state.topic.replication.factor=1
share.coordinator.state.topic.min.isr=1
share.coordinator.state.topic.num.partitions=1

# Demo event retention
log.retention.hours=168
log.retention.bytes=536870912
log.segment.bytes=67108864
log.roll.hours=24
log.retention.check.interval.ms=300000
~~~

Save with Ctrl+O, Enter, then exit with Ctrl+X. This writes a configuration file
only; it does not initialise storage, start Kafka or create topics. The user
then completed chown root:kafka and chmod 640 on the file and confirmed the
expected stat output: root:kafka 750 on /etc/kafka and root:kafka 640 on the file.
The saved file's exact contents and Kafka parser validation are still pending;
test reading/parsing under the service account before formatting storage.

Settings explained:

- process.roles combines the event broker and KRaft metadata controller in one
  process; node.id is its persistent node identity. This is a single-node demo
  with no redundant broker/controller. No ZooKeeper service is required.
- controller.quorum.bootstrap.servers locates the controller on 127.0.0.1:9093.
  Later initialisation must use the dynamic-quorum --standalone workflow; do not
  add controller.quorum.voters or reformat existing storage.
- listeners binds broker traffic on 9092 and controller traffic on 9093 only
  to IPv4 loopback. advertised.listeners publishes those same endpoints.
- inter.broker.listener.name and controller.listener.names select the respective
  named listeners; listener.security.protocol.map assigns their protocols.
- PLAINTEXT provides neither Kafka authentication nor transport encryption.
  This is initial VM-only bootstrap. Any local process with socket access can
  connect; loopback is not per-service authorisation. Authentication/ACLs remain
  required to close the application-deployment security gate. Keep both ports
  closed in the Azure NSG; this configuration must not be bound publicly.
- log.dirs stores event segments and KRaft metadata in /var/lib/kafka/data;
  diagnostic logging is separate and the service must later set
  LOG_DIR=/var/log/kafka. JVM heap limits also belong to the service environment.
- num.partitions and default.replication.factor give new topics one partition
  and one copy by default. auto.create.topics.enable=false requires explicit
  operator topic creation instead of creating streams from a typo.
- offsets.topic settings reduce consumer-progress storage to one partition/copy.
  transaction.state.log settings size transaction coordination for one broker,
  including a minimum of one in-sync replica. share.coordinator.state.topic
  settings do the same for share-group state, though Sahha's current consumers
  use ordinary groups.
- log.retention.hours=168 and log.retention.bytes=536870912 make ordinary
  delete-policy event segments eligible for cleanup on age (seven days) or
  size (512 MiB per partition), whichever condition is met. This is not a total
  disk cap or a guaranteed seven-day event window. Compacted internal topics,
  active segments, indexes, metadata and topic overrides have different effects.
- log.segment.bytes=67108864 uses 64 MiB segments; log.roll.hours=24 requests
  time-based rolling as traffic arrives. log.retention.check.interval.ms=300000
  checks eligibility every five minutes; deletion is segment-based/asynchronous.
  Log compaction retains Kafka's default enabled state.

Local validation covered unique property keys, loopback endpoint policy, correct
paths, explicit topic creation and retention arithmetic, plus the command syntax.
The exact config was reviewed against Apache Kafka 4.3 documentation and the
4.3.1 example. It has not yet been parsed or executed on the VM.

## Reconnection checkpoint (completed)

Check VM status in Azure and start it if stopped. Confirm its current public IP,
then reconnect from local Windows PowerShell using ssh with the existing private
key and azureuser account. The last observed public IP was 158.158.50.10 and the
documented key is C:\Users\LENOVO\Downloads\sahha-demo-vm_key.pem. Expect the
Ubuntu login banner and azureuser@sahha-demo-vm prompt. Do not bypass host checks.

The supplied grep output confirms complete listeners and advertisements at
loopback ports 9092/9093 and map PLAINTEXT:PLAINTEXT,CONTROLLER:PLAINTEXT.
The later storage-info check parsed the configuration. Leading spaces caused the earlier
anchored search to miss the key; Java properties allow that spacing.

## Configuration and storage inspection (completed)

Run this single command in Ubuntu:

~~~bash
sudo -u kafka env --chdir=/var/lib/kafka LOG_DIR=/var/log/kafka /opt/kafka_2.13-4.3.1/bin/kafka-storage.sh info --config /etc/kafka/server.properties
~~~

- sudo -u kafka runs this process as the service account rather than root.
- env supplies environment settings for this process; --chdir=/var/lib/kafka
  selects an accessible working directory without changing the interactive shell.
- LOG_DIR=/var/log/kafka supplies Kafka's diagnostic log directory for this
  invocation; it does not persist a service environment or change event storage.
- The absolute script path selects Kafka 4.3.1's storage administration tool.
- info loads/parses KafkaConfig and inspects configured data-directory metadata.
- --config identifies the root-managed server.properties file to read.

This does not format data, change broker settings, create topics or start Kafka.
Normal Java/diagnostic logging may occur. For the fresh data directory, expected
key lines are:

~~~text
Found log directory:
  /var/lib/kafka/data

Found problem:
  /var/lib/kafka/data is not formatted.
~~~

Kafka returns status 1 for that unformatted-storage report. This is expected
before initialisation, but configuration exceptions, access failures, missing
directories or existing cluster metadata must be reviewed separately. Supply
the complete output; do not automatically treat any error as expected.
An unformatted report only means meta.properties is missing, not that the
directory is otherwise empty. Check emptiness before a later one-time format.
The user supplied exactly this unformatted-directory result on October 11.
Configuration parsing passes; this does not establish directory emptiness or
runtime readiness.

## Data-directory inspection (user-confirmed empty)

Run as the service account:

~~~bash
sudo -u kafka env \
  --chdir=/var/lib/kafka \
  find /var/lib/kafka/data \
  -mindepth 1 -maxdepth 1 -print
~~~

sudo -u kafka uses the service account's access. find lists directory entries;
-mindepth 1 omits the starting directory itself, -maxdepth 1 avoids descending
into subdirectories, and -print displays each entry, including hidden entries.
This only reads the directory. Expect no output and a return to the prompt if
it is empty and readable; any filenames or errors require review before format.
The original command failed restoring /home/azureuser, which kafka cannot access.
The corrected command above starts in /var/lib/kafka; the user confirmed no
output. Empty, readable storage is verified from that report at inspection time.

## Cluster ID generation (user-supplied result)

~~~bash
sudo -u kafka env \
  --chdir=/var/lib/kafka \
  LOG_DIR=/var/log/kafka \
  /opt/kafka_2.13-4.3.1/bin/kafka-storage.sh random-uuid
~~~

This runs Kafka's cluster-ID generator as kafka from its accessible working
directory with the intended diagnostic log path. It prints a random cluster ID;
it does not format storage, save that ID into storage or start the broker.
Keep the printed ID for the subsequent format command. It is an identifier, not
a password. The user supplied 8GgFebaBSvCO9YkQUXSiNg; generation is verified and
formatting remains pending. Apache Kafka's
4.3 quickstart documents random-uuid followed by a separate standalone format.

## Initial KRaft format (user-supplied output recorded; do not rerun)

~~~bash
sudo -u kafka env \
  --chdir=/var/lib/kafka \
  LOG_DIR=/var/log/kafka \
  /opt/kafka_2.13-4.3.1/bin/kafka-storage.sh \
  format --standalone \
  --cluster-id 8GgFebaBSvCO9YkQUXSiNg \
  --config /etc/kafka/server.properties
~~~

Run as kafka so new metadata belongs to the service account. env sets its working
directory and diagnostic log path. format writes Kafka's initial storage metadata
in the configured data directory; it does not format the VM disk. --standalone
bootstraps a controller quorum with this node as the sole initial voter.
--cluster-id assigns the generated identity, and --config loads the checked
configuration targeting /var/lib/kafka/data. This step does not start Kafka.
Expect a formatting message naming /var/lib/kafka/data and a metadata version.
Review the full output before proceeding. Do not add --ignore-formatted or delete
metadata if an existing-format error occurs. The user supplied bootstrap metadata
and the formatting message naming /var/lib/kafka/data with metadata.version
4.3-IV0 (feature level 30), without an error. Initial formatting is recorded;
stored identity readback and runtime readiness remain pending.

## Formatted storage metadata readback (verified from supplied output)

~~~bash
sudo -u kafka env \
  --chdir=/var/lib/kafka \
  LOG_DIR=/var/log/kafka \
  /opt/kafka_2.13-4.3.1/bin/kafka-storage.sh \
  info --config /etc/kafka/server.properties
~~~

This inspects existing storage as the service user without formatting or starting
Kafka. Expect the log directory and metadata containing cluster.id
8GgFebaBSvCO9YkQUXSiNg and node.id 1, without the previous not-formatted problem.
The user supplied cluster.id=8GgFebaBSvCO9YkQUXSiNg, node.id=1,
directory.id=VlrLTBNKQYaDtb3NUabsWQ and version=1. Stored identity matches.

## Kafka unit-file replacement (written; cleanup pending)

Paste the whole block in Ubuntu. This writes the unit file; it neither starts
Kafka nor enables startup at boot. The closing EOF must be on its own line,
without indentation. Keep the entire first line, including the opener, together.
The earlier tee ran without its opener and was interrupted with Ctrl+C; the user
confirmed return to the prompt. Treat the current file as incomplete until this
replacement and a subsequent inspection/validation succeed.

~~~bash
sudo tee /etc/systemd/system/kafka.service <<'EOF'
[Unit]
Description=Sahha Kafka broker and KRaft controller
After=network.target

[Service]
Type=exec
User=kafka
Group=kafka
WorkingDirectory=/var/lib/kafka
Environment=LOG_DIR=/var/log/kafka
Environment='KAFKA_HEAP_OPTS=-Xms256m -Xmx512m'
ExecStart=/opt/kafka_2.13-4.3.1/bin/kafka-server-start.sh \
  /etc/kafka/server.properties
Restart=on-failure
RestartSec=5s
TimeoutStopSec=120s
SuccessExitStatus=143
LimitNOFILE=65536
UMask=0027
NoNewPrivileges=true
PrivateTmp=true
ProtectHome=true
ProtectSystem=strict
ReadWritePaths=/var/lib/kafka /var/log/kafka

[Install]
WantedBy=multi-user.target
EOF
~~~

sudo tee writes as root, replacing the named unit file and printing its contents
to the terminal. The quoted heredoc delimiter sends
the text literally. Type=exec supervises the foreground launcher; it does not
certify broker readiness. The dedicated identity and working/log directories
match the verified setup. Heap starts at 256 MiB and grows to 512 MiB; other JVM
memory is additional. Restart on failure waits five seconds, with systemd start
rate limiting still in force. Shutdown allows 120 seconds and accepts Java's
SIGTERM-related exit code 143. File-descriptor limit is 65536; umask removes
group write and all other-user permissions from newly created files/directories.
NoNewPrivileges prevents privilege elevation through exec; PrivateTmp isolates
temporary directories; ProtectHome hides home paths. ProtectSystem=strict makes
the ordinary filesystem read-only for this service, with data/log write
exceptions and the separately writable private temporary areas. WantedBy sets
the boot target for a later enable command; creating this file does not enable it.
Expect the service contents printed and the normal prompt restored. If the last
EOF line has not been submitted, press Enter. The user supplied completed tee
output and return to the prompt. An indented EOF was included literally before
the true closing delimiter. Remove it before accepting the file as valid.
Systemd validation and runtime checks remain pending.

## Literal EOF-line cleanup (user acknowledged command completion)

~~~bash
sudo sed -i -E \
  '/^[[:space:]]*EOF[[:space:]]*$/d' \
  /etc/systemd/system/kafka.service
~~~

sudo permits editing the root-owned unit. sed -i edits the file in place; -E
selects extended regular expressions. The anchored pattern matches only a line
whose content is EOF, allowing whitespace on either side; d deletes matching
lines. This does not start Kafka or alter storage. Expect no output and return
to the prompt. The user reported no output. Post-edit contents and subsequent
systemd validation have not yet been supplied.

## Service-file validation handoff

~~~bash
sudo systemd-analyze verify /etc/systemd/system/kafka.service
~~~

sudo runs verification with access to system unit files. systemd-analyze verify
checks the unit and its dependencies, reporting issues such as unknown settings,
invalid syntax and missing/non-executable start commands. It does not start or
enable Kafka, reload the running manager, or prove broker runtime readiness.
Expect no output and a return to the prompt if no diagnostics are found; review
any warning/error output before continuing. The user requested the next step
without supplying output or exit status; no captured verification pass is claimed.
Reference: [Ubuntu systemd-analyze manual](https://manpages.ubuntu.com/manpages/noble/man1/systemd-analyze.1.html).

## Systemd unit reload handoff

If verification returned without diagnostics, run:

~~~bash
sudo systemctl daemon-reload
~~~

sudo authorises managing the system service manager. systemctl communicates with
systemd; daemon-reload rereads unit files and rebuilds its dependency information.
It does not start Kafka, enable boot startup, reboot the VM or restart running
services. Expect no output and return to the prompt. The user requested the next
step without supplying output or exit status; no captured reload result is claimed.

## Kafka systemd start (verified from supplied status/logs)

Provided prior verification/reload steps returned without errors, run:

~~~bash
sudo systemctl start kafka
~~~

sudo grants service-management permission; systemctl start requests activation
of kafka.service. Its User=kafka setting runs the broker without root privileges,
using the saved configuration and formatted storage. This starts the broker and
controller; it neither reformats storage nor enables automatic startup at boot.
Expect no output if systemd accepts the start. Type=exec only confirms launcher
execution at that point, not completed Kafka startup. Service state/logs, loopback
listeners and live broker operation must be checked next. The user's subsequent
systemctl status output shows active (running) for 49 seconds, Java PID 3440,
heap -Xms256m -Xmx512m and the intended configuration/log paths. Journal excerpts
show broker 1 accepting connections at 127.0.0.1:9092 and Kafka Server started
with version 4.3.1. First startup passes. The unit remains disabled for boot.

## Kafka listening sockets (verified from supplied output)

~~~bash
sudo ss -ltnp '( sport = :9092 or sport = :9093 )'
~~~

sudo allows process details to be shown; ss inspects sockets. -l selects listening
sockets, -t TCP, -n numeric addresses/ports and -p owning processes. The quoted
filter selects local ports 9092 or 9093. This reads state without changing it.
Expect Java-owned listeners at 127.0.0.1:9092 and 127.0.0.1:9093 in the Local
Address:Port column. Wildcards in the Peer Address column do not indicate a
wildcard local bind. Supplied output shows [::ffff:127.0.0.1]:9092 and :9093,
both owned by Java PID 3440. This IPv4-mapped IPv6 representation is loopback;
the two configured listeners have no wildcard local bind.

## Metadata quorum status (verified from supplied output)

~~~bash
sudo -u kafka env \
  --chdir=/var/lib/kafka \
  LOG_DIR=/var/log/kafka \
  /opt/kafka_2.13-4.3.1/bin/kafka-metadata-quorum.sh \
  --bootstrap-server 127.0.0.1:9092 \
  describe --status
~~~

Run the CLI as kafka from its accessible directory with the prepared diagnostic
log path. --bootstrap-server selects the running broker's loopback endpoint;
describe --status reads controller quorum state through Kafka's protocol. It
does not create topics, produce events or alter quorum membership. Expect
ClusterId 8GgFebaBSvCO9YkQUXSiNg, LeaderId 1 and a single CurrentVoters entry
for node 1 at CONTROLLER://127.0.0.1:9093. Counters may vary with runtime.
The user supplied matching cluster ID, leader 1, epoch 1, high watermark 845,
zero follower lag/time, no observers and the single expected voter with
directoryId VlrLTBNKQYaDtb3NUabsWQ. Broker protocol/quorum identity passes;
this single-node check does not establish redundant replication or event delivery.
Reference: [Apache KRaft metadata quorum tool](https://kafka.apache.org/43/operations/kraft/#metadata-quorum-tool).

## Synthetic probe-topic creation handoff

~~~bash
sudo -u kafka env \
  --chdir=/var/lib/kafka \
  LOG_DIR=/var/log/kafka \
  /opt/kafka_2.13-4.3.1/bin/kafka-topics.sh \
  --bootstrap-server 127.0.0.1:9092 \
  --create --topic sahha.synthetic.probe.v1 \
  --partitions 1 --replication-factor 1
~~~

The account, working directory and diagnostics match previous tools. kafka-topics
connects to the local broker and --create writes metadata for the named topic.
One partition provides one ordered event log; replication factor one stores one
copy on the sole broker, with no broker redundancy. This reuses the repository's
KafkaProbe.java topic name for synthetic CLI infrastructure testing only; no
application or synthetic runtime profile is activated. Broker retention defaults
apply. Expect Created topic sahha.synthetic.probe.v1.; any existing-topic error
requires inspection instead of deletion/recreation. The user requested the next
step without supplying output; a captured creation result remains pending.
After creation, produce and consume a synthetic message, check it survives a
controlled service restart, and clean up only this probe topic.
Reference: [Apache Kafka topic and event quickstart](https://kafka.apache.org/43/getting-started/quickstart/).

## Synthetic probe-message send handoff

If topic creation succeeded, paste this command:

~~~bash
printf '%s\n' 'sahha-kafka-check-20261011-01' | \
  sudo -u kafka env \
  --chdir=/var/lib/kafka \
  LOG_DIR=/var/log/kafka \
  /opt/kafka_2.13-4.3.1/bin/kafka-console-producer.sh \
  --bootstrap-server 127.0.0.1:9092 \
  --topic sahha.synthetic.probe.v1 \
  --sync --request-required-acks all
~~~

printf emits exactly one line and the pipe supplies it to the producer's stdin.
The service identity, working directory and diagnostic path match earlier tools.
The producer connects to the local broker and writes the marker into the probe
topic. --sync waits for each send result; --request-required-acks all requires
acknowledgement from all in-sync replicas, which here is only the sole broker.
The input ends automatically, so no interactive producer prompt needs closing.
Expect no output and return to the shell on success; review any error. The
user acknowledged the step without supplying output or exit status. Consumer
readback is required to verify delivery; restart persistence also remains pending.
Reference: [Kafka 4.3.1 ConsoleProducer](https://raw.githubusercontent.com/apache/kafka/4.3.1/tools/src/main/java/org/apache/kafka/tools/ConsoleProducer.java).

## Synthetic message readback (user-confirmed expected output)

~~~bash
sudo -u kafka env \
  --chdir=/var/lib/kafka \
  LOG_DIR=/var/log/kafka \
  /opt/kafka_2.13-4.3.1/bin/kafka-console-consumer.sh \
  --bootstrap-server 127.0.0.1:9092 \
  --topic sahha.synthetic.probe.v1 \
  --partition 0 --offset earliest \
  --max-messages 1 --timeout-ms 10000
~~~

The service account and accessible working/log directories match earlier tools.
The consumer connects to the local broker, reads the earliest retained message
in the topic's sole partition (numbered zero), and exits after one message.
The timeout exits consumption if no message is available for ten seconds; JVM
startup and cleanup can add time. Reading does not delete the message, so it can
be checked again after a controlled restart. Expect sahha-kafka-check-20261011-01
and Processed a total of 1 messages. The user confirmed that expected output;
the basic producer/consumer roundtrip passes. Restart persistence is pending.
Reference: [Kafka 4.3.1 consumer options](https://raw.githubusercontent.com/apache/kafka/4.3.1/tools/src/main/java/org/apache/kafka/tools/consumer/ConsoleConsumerOptions.java).

## Controlled Kafka restart (service recovery verified)

~~~bash
sudo systemctl restart kafka
~~~

sudo grants service-management permission. systemctl restart stops and starts
kafka.service using its current unit and saved broker configuration. Kafka is
briefly unavailable while it stops and starts; the service permits up to 120
seconds for shutdown. Existing storage remains in place: no format, topic
recreation or new message is requested. Other services are not restarted.
Expect no output and return to the prompt; the result is pending. Because the
unit uses Type=exec, return alone is not broker readiness. Inspect recovery and
read the existing marker again before claiming restart persistence. Do not
produce another marker before the post-restart readback. Boot enablement is
unchanged by this command. The user acknowledged completion and then supplied
systemctl show properties: MainPID=5694, NRestarts=0, start time 2026-10-11
16:03:51 UTC, ActiveState=active and SubState=running. The earlier PID was 3440;
process replacement and recovery are verified. Existing-message readback remains
pending.

## Existing message after restart (user-confirmed)

~~~bash
sudo -u kafka env \
  --chdir=/var/lib/kafka \
  LOG_DIR=/var/log/kafka \
  /opt/kafka_2.13-4.3.1/bin/kafka-console-consumer.sh \
  --bootstrap-server 127.0.0.1:9092 \
  --topic sahha.synthetic.probe.v1 \
  --partition 0 --offset earliest \
  --max-messages 1 --timeout-ms 10000
~~~

This repeats only the consumer query, using the same service identity, accessible
working directory and log path. It reads the earliest retained record in
partition 0, exits after one message and times out after ten seconds without a
message (startup/cleanup can add time). Do not rerun the producer. Expect the
original sahha-kafka-check-20261011-01 marker and Processed a total of 1 messages.
Matching output will verify this record survived the controlled service restart;
it does not prove power-loss durability or redundant storage. The user confirmed
the exact expected output. Controlled service-restart persistence passes based on
that confirmation and the previously supplied new PID/start timestamp.

## Automatic Kafka startup link (user-confirmed creation)

~~~bash
sudo systemctl enable kafka
~~~

sudo grants permission to modify system service enablement. systemctl enable
uses the unit's WantedBy=multi-user.target to create a startup symlink for
kafka.service, so future normal VM boots start it. This does not reboot the VM,
restart the currently running broker or modify its storage. Expect a Created
symlink message naming multi-user.target.wants/kafka.service; an already enabled
unit may produce no output. The user confirmed the expected symlink creation
and path. Explicit enabled-state verification is next; a real VM reboot test
remains unverified, and the probe topic still needs cleanup.

## Kafka boot enablement handoff

~~~bash
systemctl is-enabled kafka
~~~

systemctl queries the service manager; is-enabled reports the unit's startup
enablement state. This read-only query does not need sudo or change the running
broker. Expect enabled. This verifies configuration for future boots, not actual
startup after a VM reboot. The user requested continuation without supplying
output; startup-link creation is confirmed, and no VM reboot test is claimed.

## Infrastructure-running checkpoint

The user reports Kafka, Redis and PostgreSQL running correctly. Kafka has passed
the supplied/confirmed startup, loopback socket, quorum, message roundtrip and
controlled restart-persistence checks. Redis authentication/settings and database
service-account isolation were checked earlier. This does not establish current
application integration or complete Kafka client authentication/ACLs. Those
remain deployment gates; no overall completion is claimed.

## Temporary probe-topic deletion (user acknowledged completion)

~~~bash
sudo -u kafka env \
  --chdir=/var/lib/kafka \
  LOG_DIR=/var/log/kafka \
  /opt/kafka_2.13-4.3.1/bin/kafka-topics.sh \
  --bootstrap-server 127.0.0.1:9092 \
  --delete --topic '^sahha[.]synthetic[.]probe[.]v1$'
~~~

This removes only the temporary probe topic and its synthetic test record after
the successful message/restart checks. The service identity and working/log
directories match earlier commands. The CLI connects to the local broker and
requests deletion. --topic accepts regex for deletion: anchors and literal-dot
character classes match exactly sahha.synthetic.probe.v1. No other topic or
service data is targeted. Kafka remains running. Expected output is normally
empty; deletion can take time to propagate. Review errors and verify topic
absence next. The user reported the deletion command done; topic absence has
not yet been independently verified by a subsequent broker query.
Reference: [Kafka 4.3.1 TopicCommand](https://raw.githubusercontent.com/apache/kafka/4.3.1/tools/src/main/java/org/apache/kafka/tools/TopicCommand.java).

## Probe-topic absence (user-confirmed)

~~~bash
sudo -u kafka env \
  --chdir=/var/lib/kafka \
  LOG_DIR=/var/log/kafka \
  /opt/kafka_2.13-4.3.1/bin/kafka-topics.sh \
  --bootstrap-server 127.0.0.1:9092 \
  --list --topic '^sahha[.]synthetic[.]probe[.]v1$'
~~~

The service account and accessible working/log directories match earlier CLI
commands. --list queries existing topics through the local broker, filtering
the result to the exact probe name using the anchored literal-dot pattern.
This changes nothing. Expect no topic name and return to the prompt without
errors. Any connection/permission error is not evidence of absence; review it.
The user confirmed no output, verifying probe-topic absence from that report.
Application integration and client security remain separate open gates after
cleanup. Existing service properties configure Kafka endpoints and producer/
consumer behavior, but the inspected files contain no explicit SASL settings.

References: [Ubuntu service settings](https://manpages.ubuntu.com/manpages/noble/man5/systemd.service.5.html),
[execution settings](https://manpages.ubuntu.com/manpages/noble/man5/systemd.exec.5.html),
and [Kafka 4.3.1 launcher](https://raw.githubusercontent.com/apache/kafka/4.3.1/bin/kafka-server-start.sh).

Subsequent steps inspect the formatted metadata and supervise with systemd.
Keep 9092/9093 closed in the Azure NSG. Producer/consumer and restart
verification, application topic configuration and service authentication remain
pending. Do not launch the archive's default server configuration or format an
existing data directory.

## Credentials and security boundary

- Databases: sahha_auth, sahha_organisation, sahha_patient, sahha_scheduling,
  sahha_clinical, sahha_communication, sahha_notification, sahha_file, sahha_audit.
  Each login is its database name followed by _app.
- Each /etc/sahha/database/SERVICE.env contains SERVICE_DB_URL,
  SERVICE_DB_USERNAME and SERVICE_DB_PASSWORD (uppercase prefix). Passwords are
  independent 256-bit random values. /etc/sahha and its database directory must
  be root-owned mode 0700; files are root-owned mode 0600. Do not print/upload
  them, loosen permissions or provide all nine sets to every service. Later
  root-managed service units must supply only their own settings. These files
  are not a complete cloud runtime profile or a production secret vault.
- A root-only manifest records the PostgreSQL system identifier. Verify refuses
  a different cluster, altered settings, unsafe permissions or links.
- The helper targets only the named Linux VM, PostgreSQL 18/main on local socket
  port 5432, and loopback TCP for login tests. No remote target, force, reset or
  credential-rotation options exist.
- App roles have no superuser, database/role creation, replication or RLS bypass
  privileges. Unexpected role memberships are rejected. Isolation is checked
  across the nine service databases; default system-database access and cluster
  HBA configuration are not changed.
- Passwords are excluded from shell history, command arguments, child-process
  environments and console output. CREATE ROLE receives a SCRAM verifier, not
  the clear password; login checks use short-lived private libpq password files.
- The audit database supports the existing persistence foundation only; central
  audit ingestion/history remains deferred.

## Testing

Portable contracts, from the repository root:

~~~powershell
python -B -m unittest discover -s scripts -p test_azure_database.py -v
~~~

Opt in to a NEW disposable native PostgreSQL 18 cluster on a dynamically selected
loopback port (never shared PostgreSQL or the VM):

~~~powershell
$env:SAHHA_AZURE_DB_INTEGRATION='1'
$env:SAHHA_TEST_PG_BIN='C:\Program Files\PostgreSQL\18\bin'
python -B -m unittest discover -s scripts -p test_azure_database.py -v
~~~

Integration exercises provisioning SQL, SCRAM passwords, all 90 connection checks
twice, restricted roles/schemas, repeat-init refusal and zero application tables.
It stops its exact temporary cluster and removes only disposable test data.
Windows integration does not prove Linux sudo, peer authentication, root file
permissions or the Azure VM state; the VM check/init outputs remain required.
No full application build/test pass is implied.

## Cost reminder

The user's VM quote is USD 0.214/hour compute, plus disk/IP and other charges.
Budget alerts remain outstanding and do not impose a spending cap. Auto-shutdown
was unavailable in the user's portal. After a session, stop the VM in Azure and
confirm Stopped (deallocated); disk/IP costs can continue. Guest shutdown or SSH
disconnection is not proof that compute billing stopped.

## References

- [PostgreSQL password authentication](https://www.postgresql.org/docs/18/auth-password.html)
- [PostgreSQL role privileges](https://www.postgresql.org/docs/18/sql-createrole.html)
- [Flyway schema creation](https://documentation.red-gate.com/flyway/reference/configuration/flyway-namespace/flyway-create-schemas-setting)
- [Ubuntu 24.04 Redis packages](https://packages.ubuntu.com/noble/redis)
- [Redis network security](https://redis.io/docs/latest/operate/oss_and_stack/management/security/)
- [Redis 7 configuration reference](https://raw.githubusercontent.com/redis/redis/7.0/redis.conf)
- [Redis CLI hidden password prompt](https://redis.io/docs/latest/develop/tools/cli/)
- [Apache Kafka 4.3.1 release files](https://downloads.apache.org/kafka/4.3.1/)
- [Apache Kafka 4.3.1 binary archive SHA-512](https://downloads.apache.org/kafka/4.3.1/kafka_2.13-4.3.1.tgz.sha512)
- [Kafka 4.3 Java compatibility](https://kafka.apache.org/43/operations/java-version/)
- [Ubuntu 24.04 useradd options](https://manpages.ubuntu.com/manpages/noble/man8/useradd.8.html)
- [Ubuntu tar extraction, ownership and overwrite options](https://manpages.ubuntu.com/manpages/noble/man1/tar.1.html)
- [Kafka 4.3.1 reference server configuration](https://raw.githubusercontent.com/apache/kafka/4.3.1/config/server.properties)
- [Kafka 4.3 KRaft configuration and bootstrap](https://kafka.apache.org/43/operations/kraft/)
- [Kafka 4.3 broker configuration reference](https://kafka.apache.org/43/configuration/broker-configs/)
- [Kafka 4.3.1 storage inspection implementation](https://raw.githubusercontent.com/apache/kafka/4.3.1/core/src/main/scala/kafka/tools/StorageTool.scala)
- [Kafka 4.3.1 CLI launcher environment](https://raw.githubusercontent.com/apache/kafka/4.3.1/bin/kafka-run-class.sh)
- [Ubuntu env command options](https://manpages.ubuntu.com/manpages/noble/man1/env.1.html)
