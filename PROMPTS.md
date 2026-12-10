
# TrustVault – AI-Assisted Development Documentation

**Project:** TrustVault – Secure Document Sharing System  
**Developer:** SENU MADHU  
**Challenge:** Snovasys Fresher Hiring Challenge 2026  
**AI Tool:** OpenAI ChatGPT  
**Development Approach:** AI-Assisted Development with Human Implementation and Verification

## 1. Purpose

This document describes how artificial intelligence was used during the planning, development, debugging, security hardening, testing, and documentation of TrustVault.

ChatGPT provided technical guidance, code suggestions, implementation instructions, debugging assistance, and security recommendations.

The developer implemented the suggested changes in the local development environment, executed commands, reviewed outputs, and performed functional and security testing.

The representative prompts below are reconstructed summaries of the development interactions rather than exact conversation transcripts.

## 2. Development Environment

- Operating System: Windows
- IDE: Visual Studio Code
- Programming Language: Python
- Backend Framework: Django
- Database: SQLite
- Frontend: HTML and CSS
- Version Control: Git and GitHub
- AI Assistant: ChatGPT

## 3. Prompt History and Development Outcomes

### Prompt 01 – Challenge Requirement Analysis

Representative Prompt:

> Analyze the hiring challenge requirements and explain how to build a secure document-sharing application step by step.

AI Assistance:

- Identified core functional requirements.
- Organized development into manageable milestones.
- Prioritized security requirements.
- Suggested Django as the backend framework.

Outcome:

A structured development roadmap was established for TrustVault.

### Prompt 02 – Project Architecture

Representative Prompt:

> Design a Django architecture for secure document storage, user authentication, document sharing, access revocation, and audit logging.

AI Assistance:

- Proposed the application structure.
- Suggested database models.
- Identified authentication and authorization boundaries.
- Recommended private file storage.

Outcome:

The Django project and vault application were created.

### Prompt 03 – Development Environment Setup

Representative Prompt:

> Guide me through creating a Django project using Python, VS Code, PowerShell, and a virtual environment.

AI Assistance:

- Provided virtual environment commands.
- Explained Django installation.
- Guided project and application creation.
- Provided migration and development server instructions.

Outcome:

The local Django development environment was successfully configured.

### Prompt 04 – Database Model Development

Representative Prompt:

> Create Django models for documents, document owners, and user-specific sharing permissions.

AI Assistance:

- Suggested Document and DocumentShare models.
- Recommended foreign-key relationships.
- Added permission choices.
- Suggested a unique document-sharing constraint.

Outcome:

Document ownership and permission relationships were implemented.

### Prompt 05 – User Authentication

Representative Prompt:

> Implement secure user registration, login, logout, and an authenticated dashboard using Django.

AI Assistance:

- Recommended Django's built-in authentication.
- Suggested registration forms and views.
- Provided authentication templates.
- Added login-required restrictions.

Outcome:

User registration, login, logout, and authenticated dashboards were implemented and locally tested.

### Prompt 06 – Private Document Upload

Representative Prompt:

> Implement document uploading without exposing private documents through public media URLs.

AI Assistance:

- Recommended a separate private storage directory.
- Provided document upload forms and views.
- Assigned document ownership using the authenticated user.
- Recommended protected file-serving endpoints.

Outcome:

Authenticated users could upload and manage private documents.

### Prompt 07 – Document Access Control

Representative Prompt:

> Implement server-side authorization for document viewing and downloading based on ownership and sharing permissions.

AI Assistance:

- Suggested per-request permission checks.
- Separated view and download permissions.
- Recommended HTTP 403 responses for unauthorized access.
- Provided protected file-response logic.

Outcome:

Unauthorized document access was rejected during local testing.

### Prompt 08 – Document Sharing

Representative Prompt:

> Allow document owners to share documents with registered users using view-only or download permissions.

AI Assistance:

- Suggested a document-sharing form.
- Implemented owner-specific authorization.
- Recommended unique sharing records.
- Provided permission update logic.

Outcome:

Document owners could grant and update recipient permissions.

### Prompt 09 – Immediate Access Revocation

Representative Prompt:

> Implement immediate permission revocation so previously shared document URLs cannot be reused after access is removed.

AI Assistance:

- Recommended deleting the corresponding sharing record.
- Required fresh authorization checks for subsequent requests.
- Added owner-only revocation.
- Recommended restrictive cache-control headers.

Outcome:

Previously accessible document URLs returned HTTP 403 after revocation.

Limitation:

Previously downloaded files and already-delivered browser content cannot be recovered.

### Prompt 10 – Tamper-Evident Audit Logging

Representative Prompt:

> Design an append-only audit logging system using SHA-256 hash chaining.

AI Assistance:

- Suggested an AuditLog model.
- Designed deterministic event serialization.
- Linked audit events through previous hashes.
- Recommended an audit-chain verification function.

Outcome:

Document operations were recorded in a hash-chained audit history.

### Prompt 11 – Audit Log Protection

Representative Prompt:

> Prevent existing audit records from being modified or deleted through Django models, querysets, and administrative interfaces.

AI Assistance:

- Suggested model-level update and deletion restrictions.
- Recommended database triggers.
- Provided read-only administrative configuration.
- Identified limitations of application-level restrictions.

Outcome:

Ordinary audit update and deletion attempts were rejected during SQLite testing.

### Prompt 12 – Audit Chain Verification

Representative Prompt:

> Create a function that verifies audit event hashes and detects broken hash-chain links.

AI Assistance:

- Provided SHA-256 recalculation logic.
- Recommended checking previous-hash relationships.
- Suggested controlled tampering tests.

Outcome:

The audit verification function detected modified event data during controlled testing.

### Prompt 13 – Concurrent Audit Operations

Representative Prompt:

> Prevent concurrent requests from creating inconsistent audit hash-chain links in SQLite.

AI Assistance:

- Recommended atomic database transactions.
- Suggested SQLite IMMEDIATE transaction mode.
- Provided a concurrent write testing approach.

Outcome:

Ten audit events were created using five worker threads, and the resulting hash chain remained valid.

### Prompt 14 – Owner-Specific Audit History

Representative Prompt:

> Create an audit dashboard where document owners can view the activity history of their own documents.

AI Assistance:

- Suggested owner-specific database filtering.
- Recommended preserving historical identifiers.
- Provided audit dashboard template guidance.

Outcome:

Document owners could view their own audit history without receiving another owner's audit records in the tested scenarios.

### Prompt 15 – Secure Document Deletion

Representative Prompt:

> Implement owner-only document deletion while preserving historical audit records.

AI Assistance:

- Recommended POST-only deletion.
- Added ownership verification.
- Suggested recording deletion events.
- Recommended filesystem cleanup after database commit.

Outcome:

Document deletion removed the document and associated sharing records while preserving historical audit information.

### Prompt 16 – Administrative Security

Representative Prompt:

> Configure Django Admin so document, sharing, and audit records cannot be modified or deleted through administrative interfaces.

AI Assistance:

- Suggested read-only ModelAdmin classes.
- Disabled protected model creation, modification, and deletion.
- Recommended restricting user deletion.

Outcome:

Administrative permission checks and direct deletion URL tests confirmed the configured restrictions.

### Prompt 17 – File Upload Validation

Representative Prompt:

> Secure file uploads by validating file extensions, signatures, empty files, and maximum file size.

AI Assistance:

- Recommended allowing PDF, PNG, JPG, and JPEG files.
- Suggested a maximum upload size of 10 MiB.
- Provided file-signature validation logic.

Outcome:

Unsupported, empty, oversized, and incorrectly identified test files were rejected.

Limitation:

Basic file-signature validation does not provide comprehensive malware detection.

### Prompt 18 – Secure File Response Headers

Representative Prompt:

> Improve protected document responses using browser security headers and restrictive cache-control settings.

AI Assistance:

- Recommended Content-Type validation.
- Added nosniff protection.
- Suggested private and no-store cache directives.
- Recommended restrictive document response security headers.

Outcome:

Expected security headers were verified in local document responses.

### Prompt 19 – Transaction Failure Protection

Representative Prompt:

> Ensure document operations and audit records remain consistent when an operation fails.

AI Assistance:

- Recommended atomic transactions.
- Suggested controlled failure simulations.
- Added upload cleanup logic.
- Recommended post-commit file deletion.

Outcome:

Controlled failure tests confirmed database rollback behavior for upload, sharing, revocation, and deletion.

Limitation:

Database transactions cannot guarantee complete atomicity with filesystem operations.

### Prompt 20 – Authorization and Security Testing

Representative Prompt:

> Provide security tests for unauthorized access, permission escalation, immediate revocation, owner-only controls, CSRF, and direct file URLs.

AI Assistance:

- Suggested positive and negative test scenarios.
- Provided Django test-client commands.
- Explained expected HTTP response codes.
- Guided verification of database consistency.

Outcome:

The tracked local authorization and transaction tests passed.

### Prompt 21 – Professional User Interface

Representative Prompt:

> Design a professional and responsive interface for TrustVault using Django templates, HTML, and CSS.

AI Assistance:

- Suggested a reusable base template.
- Provided navigation and dashboard layouts.
- Designed login, registration, upload, sharing, and audit pages.
- Recommended responsive CSS improvements.

Outcome:

A consistent user interface was implemented and tested locally.

### Prompt 22 – Debugging and Error Resolution

Representative Prompt:

> Analyze Django errors and terminal outputs and provide step-by-step solutions without damaging existing project files.

AI Assistance:

- Interpreted Django tracebacks.
- Identified configuration and implementation problems.
- Suggested corrective changes.
- Recommended system checks after modifications.

Outcome:

Reported development errors were resolved, and Django system checks passed.

### Prompt 23 – Git Repository Security

Representative Prompt:

> Check whether private files, databases, environment variables, or secret keys are exposed through Git history.

AI Assistance:

- Recommended sensitive-file exclusion rules.
- Suggested removing tracked Python cache files.
- Guided Git history inspection.
- Recommended secret key rotation.
- Suggested creating a local safety backup before rewriting history.

Outcome:

Sensitive runtime files were excluded, the old secret key was rotated, and reachable Git history was rewritten with developer approval.

### Prompt 24 – Historical Database Exposure Review

Representative Prompt:

> Inspect the historical SQLite database without displaying passwords, personal information, or modifying the current database.

AI Assistance:

- Suggested reading the historical database into memory.
- Recommended checking record counts instead of displaying sensitive values.

Outcome:

The inspected historical database contained:

- User accounts: 0
- Login sessions: 0
- Admin log records: 0
- Document-related tables: Not present

Limitation:

Complete removal of old GitHub cached objects has not been independently confirmed.

### Prompt 25 – Production Security Configuration

Representative Prompt:

> Configure Django for secure production deployment using environment variables, allowed hosts, HTTPS, secure cookies, and static file collection.

AI Assistance:

- Recommended environment-based secret keys.
- Suggested disabling DEBUG by default.
- Provided allowed-host configuration.
- Recommended secure production cookies.
- Added HTTPS redirection.
- Provided static file configuration.
- Recommended delaying HSTS activation until live HTTPS verification.

Outcome:

Local production-mode configuration checks passed with one expected HSTS warning.

Live deployment verification was pending at this stage and was subsequently performed.

### Prompt 26 – Dependency Management

Representative Prompt:

> Generate a requirements.txt file and verify the installed Python package dependencies.

AI Assistance:

- Recommended pip freeze.
- Suggested pip check for dependency consistency.

Outcome:

The requirements.txt file was generated, and no broken requirements were reported.

Hosting platform compatibility remains to be verified.

### Prompt 27 – Project Documentation

Representative Prompt:

> Prepare professional README.md, THREATS.md, and PROMPTS.md documentation based on the implemented application and actual testing results.

AI Assistance:

- Organized project documentation.
- Described architecture and installation instructions.
- Documented implemented security controls.
- Identified residual risks and known limitations.
- Distinguished local testing from pending production verification.

Outcome:

Project documentation was prepared for hiring challenge evaluation.

## 4. AI Contribution Summary

| Development Area | AI Contribution |
|---|---|
| Requirement analysis | Planning and interpretation |
| Architecture | Design recommendations |
| Backend | Code generation and implementation guidance |
| Database | Model design and transaction recommendations |
| Security | Authorization and hardening guidance |
| Audit logging | Hash-chain design and verification logic |
| Frontend | Template and CSS generation |
| Debugging | Error analysis and corrective suggestions |
| Testing | Test scenarios and verification commands |
| Git security | Repository cleanup and secret protection guidance |
| Deployment preparation | Production configuration guidance |
| Documentation | Draft generation and organization |

AI assistance was substantial and included generated code, technical explanations, debugging guidance, and documentation drafts.

## 5. Human Contribution and Responsibilities

The developer performed the following activities:

- Created and configured the local development environment.
- Created project files and applied suggested code changes.
- Executed Django and Git commands.
- Applied database migrations.
- Created test accounts.
- Uploaded and shared test documents.
- Tested document viewing and downloading.
- Verified permission changes and access revocation.
- Tested document deletion.
- Executed security verification commands.
- Reviewed terminal outputs and reported errors.
- Applied corrective changes.
- Created a local project backup.
- Approved and executed Git history replacement.
- Prepared project files for submission.

The developer remains responsible for reviewing, understanding, maintaining, and validating the submitted application.

## 6. Verification of AI-Generated Code

AI-generated suggestions were not treated as automatically correct.

The development process followed this verification cycle:

1. Identify the requirement.
2. Request technical guidance.
3. Review the suggested implementation.
4. Apply changes in the local environment.
5. Run Django system checks.
6. Execute functional or security tests.
7. Inspect actual results.
8. Report errors and request corrections.
9. Repeat verification after changes.

## 7. Local Testing Evidence

The following results were observed during local development:

| Verification | Observed Result |
|---|---|
| Django system check | No issues |
| Package dependency check | No broken requirements |
| Static files collected | 128 |
| Unauthorized document access | Rejected |
| View-only download endpoint | Rejected |
| Access after revocation | Rejected |
| Unauthorized owner operations | Rejected |
| Direct media URL access | Rejected |
| Invalid file uploads | Rejected |
| Audit update and deletion attempts | Rejected |
| Concurrent audit write test | Valid hash chain |
| Controlled transaction failures | Rollback verified |
| Final local audit events | 45 |
| Final local audit hash chain | Valid |
| Database document records | 3 |
| Physical document files | 3 |
| Orphan files | 0 |
| Missing files | 0 |
| Local production security check | One expected HSTS warning |

These results represent specific manual local tests and controlled test scenarios.

They do not represent an independent security certification or a comprehensive automated regression test suite.

## 8. Security Decisions and AI Limitations

Several design decisions were made with AI guidance:

- Use Django's built-in authentication.
- Store documents outside public static directories.
- Perform authorization on every document access request.
- Use database-backed sharing permissions.
- Use SHA-256 hash chaining for audit integrity.
- Protect audit records with database triggers.
- Use SQLite IMMEDIATE transactions.
- Restrict supported file formats.
- Limit individual uploads to 10 MiB.
- Use environment variables for sensitive configuration.

The following limitations remain:

- AI-generated code may contain errors or security weaknesses.
- View-only access cannot prevent all forms of content copying.
- Privileged infrastructure administrators may bypass application protections.
- Basic file validation is not comprehensive malware scanning.
- The audit chain does not have an external trusted checkpoint.
- Local testing does not guarantee production security.
- PostgreSQL-specific concurrency behavior has not been validated.
- Live deployment and HTTPS verification have been completed.

## 9. Responsible AI Usage

AI was used as a development assistant rather than as a replacement for implementation and verification.

Security-related suggestions were evaluated using local testing and observed application behavior.

Sensitive runtime files and secret values are not included in this document.

Representative prompts are provided for transparency. They summarize the development process and are not presented as verbatim conversation records.

## 10. Final Declaration

TrustVault was developed by SENU MADHU with substantial AI-assisted technical guidance from ChatGPT.

The developer implemented the project locally, executed development and testing commands, and verified the reported behavior through observed results.

This document transparently acknowledges AI-generated contributions, human implementation activities, testing evidence, and remaining limitations.

Final deployment security and hiring challenge acceptance remain subject to live verification and evaluator review.

---

## Final Deployment and Production Verification

**Date:** December 10, 2026

### Prompt 28 - Production Deployment

Objective:
Deploy TrustVault on PythonAnywhere using secure production
configuration.

AI Assistance:
- PythonAnywhere deployment guidance.
- Virtual environment and dependency configuration.
- Environment-based secret key management.
- WSGI configuration.
- Private media and static file configuration.
- HTTPS and HSTS configuration.

Outcome:
TrustVault was successfully deployed at:
https://madhuvault.pythonanywhere.com/login/

### Prompt 29 - Production Access Control Testing

Objective:
Verify document permissions and unauthorized access prevention.

AI Assistance:
- Browser-based owner and recipient testing instructions.
- View-only and download permission verification.
- Immediate revocation testing.
- Owner-only authorization testing using Django test client.
- Direct media access testing.

Outcome:
The recorded G1, G2 and G4 functional tests passed.

### Prompt 30 - Audit Integrity Verification

Objective:
Verify production audit hash chain integrity and database-level
tamper protection.

AI Assistance:
- SHA-256 hash chain verification commands.
- Audit UPDATE and DELETE protection tests.
- Transaction rollback safeguards.
- Document deletion and storage consistency verification.

Outcome:
- Audit UPDATE blocked.
- Audit DELETE blocked.
- Final audit events: 10.
- Hash chain valid.
- Orphan files: 0.
- Missing files: 0.
- Storage consistency verified.

### Prompt 31 - Final Documentation and Submission Preparation

Objective:
Prepare the project repository and documentation for submission.

AI Assistance:
- README.md production verification update.
- THREATS.md security evidence and residual risks.
- PROMPTS.md AI assistance documentation.
- Final repository verification guidance.

### Human Contribution and Verification

The developer used ChatGPT extensively for code generation,
technical guidance, troubleshooting, deployment instructions
and documentation preparation.

The developer applied the changes, executed commands, performed
browser tests, configured the hosting environment and reviewed
the resulting application.

The prompt entries are reconstructed summaries of AI-assisted
development activities, not verbatim conversation transcripts.

The recorded tests represent functional project verification.
Independent security certification has not been performed.
