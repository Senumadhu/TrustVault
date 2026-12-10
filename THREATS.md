
# TrustVault – Security Threat Model

**Project:** TrustVault – Secure Document Sharing System  
**Developer:** SENU MADHU  
**Challenge:** Snovasys Fresher Hiring Challenge 2026

## 1. Security Objectives

TrustVault is designed around three primary security objectives:

- Confidentiality: Prevent unauthorized access to private documents.
- Integrity: Protect document permissions and audit records against unauthorized modification.
- Accountability: Maintain a traceable history of document-related activities.

Security decisions prioritize server-side authorization rather than relying on frontend restrictions.

## 2. Assets Requiring Protection

| Asset | Security Requirement |
|---|---|
| Uploaded documents | Confidentiality and controlled access |
| User credentials | Secure authentication |
| Session cookies | Protection against session theft |
| Sharing permissions | Integrity and owner-only modification |
| Audit records | Append-only and tamper-evident storage |
| Django secret key | Confidentiality |
| Application database | Restricted access |
| Private storage directory | No direct public access |

## 3. Threat Actors

The application considers the following potential threat actors:

- Unauthenticated external users.
- Authenticated users attempting unauthorized access.
- Recipients attempting to exceed granted permissions.
- Previously authorized users whose access has been revoked.
- Attackers attempting malicious file uploads.
- Attackers attempting to modify or delete audit records.
- Privileged administrators with infrastructure or database access.

## 4. Trust Boundaries

The application establishes the following trust boundaries:

1. User browser and Django application.
2. Django application and authentication system.
3. Authorization layer and document management operations.
4. Application and private file storage.
5. Application and SQLite database.
6. Application and audit logging system.
7. Administrative interface and privileged infrastructure access.

All client-supplied identifiers, form values, and uploaded files are treated as untrusted input.

## 5. Threat Analysis

### T01 – Unauthorized Document Access

Risk: High

Attack Scenario:

An attacker attempts to access another user's document without receiving permission.

Implemented Mitigation:

- Authentication is required for document access.
- Document ownership is verified.
- Sharing permissions are checked for every access request.
- Unauthorized requests are rejected.

Testing Evidence:

Unauthorized view and download requests returned HTTP 403 during local testing.

Residual Risk:

A compromised authorized account may still access documents available to that account.

### T02 – Insecure Direct Object Reference (IDOR)

Risk: High

Attack Scenario:

An authenticated attacker changes a document ID in the URL to access another user's document.

Implemented Mitigation:

- Server-side authorization is performed for each requested document.
- Document IDs are not treated as proof of authorization.
- Ownership or valid sharing permission is required.

Testing Evidence:

Direct document URL requests from unauthorized accounts were rejected.

Residual Risk:

Document existence may be inferred from differences between HTTP 403 and HTTP 404 responses.

### T03 – Direct Private File Access

Risk: Critical

Attack Scenario:

An attacker bypasses Django authorization by requesting an uploaded file through a direct media URL.

Implemented Mitigation:

- Uploaded documents are stored inside private_media.
- Public media-serving routes are not configured.
- Documents are delivered through protected Django views.
- Private storage is excluded from Git.

Testing Evidence:

Direct media URL requests returned HTTP 404 for both authenticated and anonymous users in the local environment.

Residual Risk:

Incorrect production web server configuration could expose private files.

Production deployment must never map private_media to a public URL.

### T04 – Permission Escalation

Risk: High

Attack Scenario:

A recipient with view-only permission attempts to download a document through the dedicated download endpoint.

Implemented Mitigation:

- View and download permissions are evaluated independently.
- Download requests require ownership or download permission.
- The frontend hides unavailable actions.
- Backend authorization remains mandatory.

Testing Evidence:

View-only users received HTTP 403 when directly requesting the download endpoint.

Residual Risk:

A user who can view document content may save browser-delivered bytes, capture screenshots, or use browser tools.

View-only permission is not digital rights management.

### T05 – Access After Revocation

Risk: Critical

Attack Scenario:

A previously authorized recipient attempts to reuse an old document URL after access has been revoked.

Implemented Mitigation:

- Revocation removes the corresponding sharing record.
- Every subsequent request checks current permissions.
- Access decisions are not stored as permanent authorization tokens.
- Document responses use restrictive cache-control headers.

Testing Evidence:

After revocation, previously accessible view and download URLs returned HTTP 403.

Residual Risk:

Revocation cannot recover previously downloaded documents or necessarily terminate transfers that have already started.

### T06 – Unauthorized Sharing, Revocation or Deletion

Risk: Critical

Attack Scenario:

A recipient attempts to share, revoke access to, or delete a document belonging to another user.

Implemented Mitigation:

- Document management operations require ownership.
- Revocation verifies document ownership and the associated sharing record.
- Deletion and revocation require POST requests.
- CSRF protection is enforced.

Testing Evidence:

Unauthorized share, revoke, and delete requests returned HTTP 404.

The original documents and permissions remained unchanged.

Residual Risk:

A compromised document-owner account can perform legitimate owner operations.

### T07 – Cross-Site Request Forgery (CSRF)

Risk: High

Attack Scenario:

A malicious website attempts to perform document-management operations using an authenticated user's browser session.

Implemented Mitigation:

- Django CSRF middleware is enabled.
- HTML forms include CSRF tokens.
- State-changing document operations use POST requests.
- Production CSRF cookies are configured as secure.

Testing Evidence:

POST requests without valid CSRF credentials were rejected with HTTP 403.

Residual Risk:

A successful same-origin script injection or compromised browser may undermine CSRF protection.

### T08 – Malicious File Upload

Risk: High

Attack Scenario:

An attacker uploads executable files, malicious HTML, oversized files, or files disguised as supported documents.

Implemented Mitigation:

- Allowed extensions are PDF, PNG, JPG, and JPEG.
- File signatures are checked.
- Empty files are rejected.
- Maximum file size is 10 MiB.
- Uploaded files are stored privately.
- Document responses include nosniff and restrictive security headers.

Testing Evidence:

Executable, HTML, fake PDF, empty, and oversized test files were rejected.

Residual Risk:

File signatures do not guarantee that a file is safe.

Malicious PDFs, malformed images, and polyglot files may pass basic validation.

Comprehensive antivirus scanning and sandbox-based content inspection are not implemented.

### T09 – Audit Log Modification

Risk: Critical

Attack Scenario:

An attacker modifies an existing audit record to conceal unauthorized activity.

Implemented Mitigation:

- Each audit event contains a SHA-256 hash.
- Each event references the previous event hash.
- Model-level restrictions reject updates to existing audit records.
- Database triggers reject ordinary audit updates.
- The audit verification function recalculates event hashes.

Testing Evidence:

Attempted audit modifications were rejected by SQLite database triggers.

A controlled tampering test demonstrated that hash verification detects modified event data.

Residual Risk:

An attacker with sufficient database privileges could remove triggers and recompute the entire hash chain.

No external integrity anchor or independently signed checkpoint is currently implemented.

### T10 – Audit Log Deletion

Risk: Critical

Attack Scenario:

An attacker deletes audit records to remove evidence of previous document operations.

Implemented Mitigation:

- Audit model deletion is restricted.
- SQLite database triggers prevent ordinary audit deletion.
- Administrative audit interfaces are read-only.
- Historical audit identifiers are preserved after document deletion.

Testing Evidence:

Audit deletion attempts were rejected.

Document deletion preserved its historical audit events.

Residual Risk:

Privileged database access may bypass these protections.

Deletion of the final portion of the hash chain may not be detected without an independently stored trusted checkpoint.

The audit system is tamper-evident within its defined trust boundary, not absolutely tamper-proof.

### T11 – Concurrent Audit Operations

Risk: High

Attack Scenario:

Multiple simultaneous requests attempt to append audit events using the same previous hash.

Implemented Mitigation:

- Audit creation uses atomic database transactions.
- SQLite uses IMMEDIATE transaction mode.
- Concurrent database write operations are serialized.

Testing Evidence:

A local concurrency test created ten audit events using five worker threads.

The resulting audit chain remained valid.

Residual Risk:

SQLite may experience lock contention under heavy workloads.

PostgreSQL-specific concurrency behavior has not been validated.

### T12 – Transaction Failure and Inconsistent State

Risk: High

Attack Scenario:

A document operation succeeds while its corresponding audit event fails, or an audit event succeeds while the document operation fails.

Implemented Mitigation:

- Upload, sharing, revocation, deletion, and audit creation use atomic database transactions.
- Failed database operations are rolled back.
- Upload cleanup is attempted when document creation or audit recording fails.
- Physical document deletion is scheduled after database commit.

Testing Evidence:

Controlled failure tests confirmed rollback behavior for sharing, revocation, upload, and deletion operations.

Residual Risk:

Database transactions cannot guarantee atomicity across both the database and filesystem.

Unexpected process termination, commit failures, or storage failures may leave orphan files.

### T13 – Session Theft and Network Interception

Risk: High

Attack Scenario:

An attacker intercepts authentication cookies or sensitive document traffic.

Implemented Mitigation:

- Django session authentication is used.
- Production HTTPS redirection is configured.
- Production session and CSRF cookies are marked secure.
- Session cookies are HttpOnly.
- SameSite cookie restrictions are configured.

Testing Evidence:

Local production-mode settings verification confirmed that HTTPS redirection and secure cookie flags are enabled when DEBUG is False.

Residual Risk:

Live HTTPS and reverse-proxy configuration have not yet been verified.

Multi-factor authentication is not implemented.

### T14 – Secret Key and Repository Exposure

Risk: Critical

Attack Scenario:

An attacker obtains sensitive configuration, databases, or private documents from the source-code repository.

Implemented Mitigation:

- Django secret key is loaded from an environment variable.
- Sensitive runtime files are excluded through .gitignore.
- Previously committed secret key was rotated.
- Reachable Git history was rewritten to exclude historical sensitive files.

Testing Evidence:

The current reachable Git history contains no database files, private documents, environment files, or Python cache files identified by the filename checks.

The historical database contained zero user accounts, zero sessions, and zero admin log records.

Document-related tables were not present.

Residual Risk:

Old Git objects, cached commits, clones, and local backups may still exist.

Complete removal from GitHub caches has not been independently confirmed.

Production must use a separate secret key.

### T15 – Cross-Site Scripting and Clickjacking

Risk: High

Attack Scenario:

An attacker attempts to inject executable browser content or embed the application inside a malicious frame.

Implemented Mitigation:

- Django template autoescaping is used.
- HTML uploads are rejected.
- X-Frame-Options is configured as DENY.
- Document responses include restrictive Content Security Policy headers.
- Content-Type sniffing protection is enabled.

Residual Risk:

A comprehensive XSS penetration test has not been performed.

A site-wide Content Security Policy is not currently implemented.

### T16 – Brute Force and Denial of Service

Risk: High

Attack Scenario:

An attacker repeatedly attempts passwords, creates excessive accounts, uploads many files, or generates excessive requests.

Implemented Mitigation:

- Django password validators are enabled.
- Individual uploaded files are limited to 10 MiB.
- SQLite database lock timeout is configured.

Residual Risk:

Application-level login rate limiting, account lockout, storage quotas, and comprehensive request throttling are not implemented.

Production infrastructure should enforce request limits and upload body-size limits.

### T17 – Privileged Administrator Abuse

Risk: High

Attack Scenario:

An administrator attempts to modify documents, sharing permissions, or audit records through administrative interfaces.

Implemented Mitigation:

- Document administration is read-only.
- Sharing administration is read-only.
- Audit administration is read-only.
- User deletion through the Django admin interface is restricted.

Testing Evidence:

Administrative permission checks rejected add, change, and delete operations for protected models.

Direct administrative deletion requests returned HTTP 403.

Residual Risk:

Infrastructure administrators and database owners retain privileged access.

The application does not protect against complete server compromise.

### T18 – Data Exposure at Rest

Risk: High

Attack Scenario:

An attacker obtains access to the server filesystem, database backups, or uploaded documents.

Implemented Mitigation:

- Private documents are stored separately from public static files.
- Runtime databases and private files are excluded from Git.
- Document access is controlled by the application.

Residual Risk:

Application-level encryption of uploaded documents is not implemented.

Filesystem permissions, encrypted storage, protected backups, and infrastructure access controls remain deployment responsibilities.

## 6. Security Verification Summary

| Security Control | Local Verification |
|---|---|
| Authentication enforcement | Passed |
| Unauthorized document access prevention | Passed |
| Direct media URL restriction | Passed |
| View-only download endpoint restriction | Passed |
| Download permission enforcement | Passed |
| Immediate access revocation | Passed |
| Owner-only sharing | Passed |
| Owner-only revocation | Passed |
| Owner-only deletion | Passed |
| CSRF protection | Passed |
| Audit update prevention | Passed |
| Audit deletion prevention | Passed |
| Audit hash-chain integrity | Passed |
| Concurrent SQLite audit writes | Passed |
| Transaction rollback protection | Passed |
| Owner audit isolation | Passed |
| Private storage consistency | Passed |
| Production configuration checks | One expected HSTS warning |
| Live deployment verification | Core functional tests passed |

During the final local UI and security verification:

- Audit events verified: 45
- Audit hash chain: Valid
- Database document records: 3
- Physical document files: 3
- Orphan files: 0
- Missing files: 0

These results represent manual local testing and controlled failure tests, not an independent penetration test or security certification.

## 7. Hiring Challenge Security Gate Mapping

| Security Objective | Implementation | Status |
|---|---|---|
| G1: Prevent unauthorized access | Authentication and per-request authorization | Locally tested |
| G2: Immediate revocation | Permission removal and fresh authorization checks | Locally tested |
| G4: Owner-only controls | Ownership checks for management operations | Locally tested |
| G5: Tamper-evident audit | SHA-256 hash chain and database triggers | Locally tested |

Final gate acceptance remains subject to the hiring team's evaluation and live deployment testing.

## 8. Production Security Checklist

- [x] Environment-based secret key configuration.
- [x] Environment-based DEBUG configuration.
- [x] Allowed hosts configuration.
- [x] Production HTTPS redirect configuration.
- [x] Production secure cookie configuration.
- [x] CSRF middleware enabled.
- [x] Static files separated from private documents.
- [x] Sensitive runtime files excluded from Git.
- [x] Local deployment security check performed.
- [ ] Configure production-specific secret key.
- [ ] Configure production domain.
- [ ] Verify trusted reverse-proxy configuration, if applicable.
- [ ] Verify live HTTPS.
- [x] Enable HSTS after successful HTTPS verification.
- [ ] Verify persistent database and private storage.
- [ ] Confirm private files cannot be accessed directly.
- [ ] Repeat authorization and revocation tests on the live application.
- [ ] Verify audit integrity on the live application.

## 9. Future Security Improvements

Recommended improvements include:

1. Multi-factor authentication.
2. Login rate limiting and account abuse protection.
3. Antivirus scanning for uploaded documents.
4. Encryption of sensitive documents at rest.
5. External audit hash anchoring or signed checkpoints.
6. Automated security regression tests.
7. Centralized monitoring and security alerts.
8. User-level storage quotas.
9. Secure backup and disaster recovery procedures.
10. Production database scalability and concurrency testing.
11. Site-wide Content Security Policy.
12. Logging of denied access attempts and suspicious activity.

## 10. Security Conclusion

TrustVault implements server-side authorization, private document storage, permission-based sharing, immediate revocation for subsequent requests, and tamper-evident audit logging.

The implemented controls have been manually verified in the local development environment.

Security limitations are documented explicitly to avoid overstating the protection provided by the application.

Final production security depends on correct hosting configuration, infrastructure protection, HTTPS verification, and successful live security testing.

---

## Final Production Security Verification

**Verification Date:** December 10, 2026

**Deployment:** https://madhuvault.pythonanywhere.com/login/

### Hard Gate Verification Results

| Gate | Security Requirement | Result |
|---|---|---|
| G1 | Unauthorized access prevention | PASS |
| G2 | Immediate access revocation | PASS |
| G4 | Owner-only operations | PASS |
| G5 | Audit tamper protection | PASS |

### Production Security Evidence

- Unauthorized document viewing returned HTTP 403.
- Unauthorized document downloading returned HTTP 403.
- Revoked recipients could not access previously shared URLs.
- Unauthorized share, revoke and delete requests returned HTTP 404.
- Direct media access was blocked.
- SQLite triggers blocked audit UPDATE and DELETE attempts.
- All 10 final audit events were preserved.
- SHA-256 audit hash chain verification passed.
- Document deletion removed associated active shares.
- No orphan files or missing files were detected.
- HTTPS redirection and HSTS were enabled.
- Django system check reported no issues.

### Verification Scope

Browser tests were performed using separate owner and recipient
accounts. Owner-only POST authorization tests were performed
using the Django test client against the production database.

Audit tampering tests used database transactions to prevent
permanent test modifications.

### Residual Risks and Limitations

1. View-only access cannot prevent screenshots or saving
   content already delivered to a browser.

2. Revocation cannot recover previously downloaded documents
   or cancel every in-progress transfer.

3. A privileged database administrator may bypass database
   triggers or reconstruct the audit hash chain.

4. External audit hash anchoring is not implemented.

5. File validation does not replace antivirus or malware scanning.

6. Multi-factor authentication and advanced rate limiting
   are not implemented.

7. SQLite has scalability limitations under heavy workloads.

8. HSTS subdomain enforcement and preload remain intentionally
   disabled.

9. Independent penetration testing has not been performed.

10. Production owner and admin audit history UI verification
    after document deletion remains pending.

### Final Security Conclusion

TrustVault passed the recorded functional tests for its core
access control, immediate revocation, owner authorization,
audit tamper protection and storage consistency mechanisms.

These results do not constitute independent security
certification or a guarantee against every possible attack.
