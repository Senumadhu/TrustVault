
# TrustVault – Secure Document Sharing System

**Snovasys Fresher Hiring Challenge 2026**

TrustVault is a security-focused web application that allows users to upload, manage, and securely share private documents with controlled access permissions and tamper-evident audit logging.

## 1. Project Overview

Traditional document-sharing systems may expose sensitive information through unauthorized access, insecure file URLs, or improperly managed permissions.

TrustVault addresses these problems through authenticated access, private file storage, document-level authorization, immediate access revocation, and hash-chained audit logs.

## 2. Key Features

- User registration, login, and logout
- Secure document upload
- Private document storage
- Personalized user dashboard
- Document-level access control
- View-only and download permissions
- Immediate access revocation for subsequent requests
- Owner-only sharing, revocation, and deletion
- Append-only audit logging
- SHA-256 hash-chain verification
- Owner-specific audit history
- Read-only administrative audit interface
- Responsive user interface
- Environment-based security configuration

## 3. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Django 5.2.20 |
| Frontend | HTML5, CSS3 |
| Database | SQLite |
| Authentication | Django Authentication |
| File Storage | Private local file storage |
| Audit Integrity | SHA-256 Hash Chain |
| Version Control | Git and GitHub |
| Development Environment | Visual Studio Code |

## 4. System Architecture

```text
                  USER BROWSER
                       |
                       v
              DJANGO APPLICATION
                       |
             Authentication Layer
                       |
             Authorization Layer
                       |
        +--------------+--------------+
        |              |              |
        v              v              v
    Document       Permission       Audit
    Management     Management       Logging
        |              |              |
        v              v              v
  Private Storage    SQLite      SHA-256 Chain
```

Every document access request is processed through the application's authentication and authorization layers.

Uploaded documents are not intentionally exposed through public media URLs.

## 5. Access Control Matrix

| Operation | Owner | View Permission | Download Permission | Unauthorized User |
|---|---|---|---|---|
| View | Yes | Yes | Yes | No |
| Download Endpoint | Yes | No | Yes | No |
| Share | Yes | No | No | No |
| Revoke | Yes | No | No | No |
| Delete | Yes | No | No | No |
| Owner Audit History | Yes | No | No | No |

View-only permission restricts the dedicated download endpoint. It does not prevent users from saving content already delivered to their browsers.

## 6. Security Implementation

### Authentication

Django's built-in authentication system provides user registration, password hashing, password validation, and session management.

### Private Document Storage

Uploaded documents are stored inside the private_media directory.

Documents are delivered through protected Django views after permission verification.

### Authorization

Every document view or download request checks whether the authenticated user is the document owner or has the required sharing permission.

### Immediate Revocation

Document owners can revoke previously granted permissions.

After revocation is committed, subsequent access requests are denied unless permission is granted again.

### File Validation

Supported file formats:

- PDF
- PNG
- JPG
- JPEG

Maximum file size: 10 MiB.

The application checks file extensions, file signatures, and file sizes. These checks are not a substitute for malware scanning.

### Audit Logging

The application records successful document operations:

- Upload
- Share
- View
- Download
- Revoke
- Delete

Each audit event contains relevant identifiers, action details, a timestamp, the previous event hash, and the current event hash.

### Tamper-Evident Audit Chain

Each audit event is linked to the previous event using SHA-256.

```text
Genesis Hash
     |
     v
Audit Event 1
     |
     v
Audit Event 2
     |
     v
Audit Event 3
```

The audit verification function recalculates event hashes and checks the links between events.

Model-level restrictions and database triggers prevent ordinary audit updates and deletions.

### Transaction Protection

Database transactions are used to maintain consistency between document operations and audit events.

SQLite IMMEDIATE transactions help serialize concurrent write operations.

### Additional Security Controls

- CSRF protection
- Secure production cookies
- HTTPS redirection in production mode
- Clickjacking protection
- Content-Type sniffing protection
- Private document cache-control headers
- Environment-based secret key configuration
- Environment-based DEBUG configuration
- Restricted allowed hosts

## 7. Project Structure

```text
TrustVault/
|
|-- config/
|   |-- settings.py
|   |-- urls.py
|   |-- asgi.py
|   |-- wsgi.py
|
|-- vault/
|   |-- migrations/
|   |-- static/
|   |-- templates/
|   |-- admin.py
|   |-- audit.py
|   |-- forms.py
|   |-- models.py
|   |-- urls.py
|   |-- views.py
|   |-- tests.py
|
|-- manage.py
|-- requirements.txt
|-- .gitignore
|-- README.md
|-- THREATS.md
|-- PROMPTS.md
```

Runtime databases, private documents, virtual environments, secrets, and collected static files are excluded from Git.

## 8. Local Installation

### Prerequisites

- Python 3.14 (local development version)
- Git
- pip

### Clone the Repository

```bash
git clone https://github.com/Senumadhu/TrustVault.git
cd TrustVault
```

Repository access may be required while the repository is private.

### Create a Virtual Environment

```powershell
python -m venv .venv
```

### Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Configure Environment Variables

Windows PowerShell:

```powershell
$env:DJANGO_SECRET_KEY = (python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())")
$env:DJANGO_DEBUG = "True"
$env:DJANGO_ALLOWED_HOSTS = "localhost,127.0.0.1"
```

Keep the generated secret key private.

### Apply Database Migrations

```bash
python manage.py migrate
```

### Create an Administrator

```bash
python manage.py createsuperuser
```

### Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### Run the Application

```bash
python manage.py runserver
```

Application login:

http://127.0.0.1:8000/login/

Admin interface:

http://127.0.0.1:8000/admin/

## 9. Environment Variables

| Variable | Purpose |
|---|---|
| DJANGO_SECRET_KEY | Private Django secret key |
| DJANGO_DEBUG | Enables or disables debug mode |
| DJANGO_ALLOWED_HOSTS | Comma-separated allowed hostnames |
| DJANGO_CSRF_TRUSTED_ORIGINS | Comma-separated trusted origins, when required |
| DJANGO_HSTS_SECONDS | HSTS duration after HTTPS verification |

Production deployments must use a separate secret key, DEBUG=False, the correct allowed hostname, HTTPS, and persistent private storage.

## 10. Security Testing

The following scenarios were manually tested in the local development environment.

| Test Scenario | Result |
|---|---|
| User registration and login | Passed |
| Secure document upload | Passed |
| Invalid file rejection | Passed |
| Owner document access | Passed |
| Unauthorized document access | Passed |
| Anonymous access restriction | Passed |
| View-only download endpoint restriction | Passed |
| Download permission | Passed |
| Immediate revocation | Passed |
| Owner-only sharing | Passed |
| Owner-only revocation | Passed |
| Owner-only deletion | Passed |
| Direct media URL restriction | Passed |
| CSRF protection | Passed |
| Owner audit isolation | Passed |
| Audit update prevention | Passed |
| Audit deletion prevention | Passed |
| Audit hash-chain verification | Passed |
| Concurrent SQLite audit writes | Passed |
| Transaction rollback protection | Passed |
| Private file storage consistency | Passed |

During the final local UI and security verification, 45 audit events were successfully validated.

The storage consistency check found:

- Database document records: 3
- Physical document files: 3
- Orphan files: 0
- Missing files: 0

These results describe the tested local environment and do not constitute an independent security certification.

## 11. Verify Audit Integrity

Run the following command:

```bash
python manage.py shell -c "from vault.audit import verify_audit_chain; print(verify_audit_chain())"
```

Expected result for an intact audit chain:

```text
(True, 'Audit hash chain is valid.')
```

## 12. Production Security Check

```bash
python manage.py check --deploy
```

Local production-mode testing reported one expected HSTS warning.

HSTS was enabled after successful live HTTPS verification with max-age=3600.

## 13. Known Limitations

- View-only documents can still be captured or saved after delivery to the browser.
- Revocation cannot recover previously downloaded files or necessarily stop an already-started transfer.
- File signature validation does not provide comprehensive malware detection.
- A privileged database administrator may bypass database-level audit protections.
- The audit chain does not currently use an external integrity anchor.
- SQLite concurrency and scalability are limited compared with larger production database systems.
- Storage failures or unexpected process termination may require orphan-file cleanup.
- Advanced rate limiting and multi-factor authentication are not currently implemented.
- Core live deployment security tests have passed.

## 14. Security Documentation

- THREATS.md: Threat model, security controls, and residual risks.
- PROMPTS.md: AI-assisted development and verification documentation.

## 15. Deployment

GitHub Repository:

https://github.com/Senumadhu/TrustVault

Live Application:

Successfully deployed at https://madhuvault.pythonanywhere.com/login/. See the final production verification section below.

## 16. Author

**SENU MADHU**

B.Tech Final Year – Electronics and Communication Engineering

Vignan's Lara Institute of Technology and Science

Developed for the Snovasys Fresher Hiring Challenge 2026.

---

TrustVault focuses on secure document management, controlled access, accountability, and transparent security limitations.

---

## Live Deployment and Final Verification

**Live Application:** https://madhuvault.pythonanywhere.com/login/

**Hosting Platform:** PythonAnywhere

**Deployment Status:** Successfully deployed

**Verification Date:** December 10, 2026

### Production Security Test Results

| Test | Result |
|---|---|
| User registration and login | PASS |
| Private document upload | PASS |
| Unauthorized document access | PASS |
| View-only permission | PASS |
| Download permission | PASS |
| Immediate access revocation (G2) | PASS |
| Owner-only operations (G4) | PASS |
| Direct media access protection (G1) | PASS |
| Audit modification protection (G5) | PASS |
| Audit deletion protection (G5) | PASS |
| SHA-256 audit chain verification | PASS |
| Document deletion and storage cleanup | PASS |
| HTTPS and HSTS | PASS |

### Final Production Database Results

- Total audit events: 10
- Document deletion events: 1
- Active documents: 0
- Active shares: 0
- Orphan files: 0
- Missing files: 0
- Audit hash chain: Valid
- Storage consistency: Verified

### Security Verification Scope

Browser-based tests were performed using separate owner and
recipient accounts. Owner-only POST authorization was tested
using the Django test client against the production database.

Database-level audit UPDATE and DELETE attempts were blocked
by SQLite protection triggers.

These results represent project-level functional security
testing, not independent security certification.

### Deployment Limitations

- SQLite is used for the current deployment.
- View-only access cannot prevent screenshots or saving rendered content.
- Revocation cannot recover previously downloaded files.
- Audit integrity does not use external hash anchoring.
- PythonAnywhere free hosting requires periodic renewal.
- HSTS subdomain enforcement and preload are intentionally disabled.
