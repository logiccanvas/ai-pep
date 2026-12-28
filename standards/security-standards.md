# Security and Privacy Standards

**AI-PEP · SEC**

**Load when:** designing trust boundaries or changing access, identity, data, dependencies, infrastructure, integrations, security-sensitive behavior or release readiness. SEC-01–03 apply to every project; select other controls by affected surface. Read [AI](ai-engineering-standards.md) for runtime AI and [DoD](definition-of-done.md) for acceptance.

**Interpretation:** applicable MUST controls are required at all risk profiles; non-applicability requires a reason. Map product-specific risks and obligations; use qualified review for high-assurance work. No exception can bypass mandatory security, safety or legal obligations.

## S1 · Risk and trust boundaries

| ID | Control | Verification evidence |
|---|---|---|
| SEC-01 | MUST identify assets, actors, data classifications, trust boundaries, attack surfaces, abuse cases and applicable privacy/contractual obligations. Assess changes for new risks and record owners/mitigations. | Threat model/security notes, risk register |
| SEC-02 | MUST apply secure defaults, least privilege and defense in depth. Deny unauthorized access by default; validate at every trusted boundary. UI visibility, model prompts and untrusted metadata cannot authorize access. | Threat/control mapping; negative access tests |
| SEC-03 | MUST restrict agent/developer access to scoped repositories, environments, credentials and network capabilities. No secrets/sensitive raw data in prompts, code, test fixtures or logs; use approved sanitized data. Separately authorize privileged or destructive actions. | Access and secret scan; authorized action records |

## S2 · Identity and application boundaries

| ID | Control | Verification evidence |
|---|---|---|
| SEC-04 | MUST use established authentication/session mechanisms when identity is required; protect credential storage, session lifecycle, recovery and revocation. Apply MFA where risk requires; avoid custom cryptography. | Auth/session tests, recovery/revocation review |
| SEC-05 | MUST authorize each request/resource/action server-side using trusted identity and scope; restrict elevated roles, service identities and tenant/object access. Do not accept client-supplied ownership as proof. | Denied-role, cross-user/tenant and object-access tests |
| SEC-06 | MUST validate identifiers, payloads, file formats/size and external inputs; use parameterized queries/safe APIs, context-appropriate output encoding and safe deserialization. Reject unexpected fields/actions as appropriate. | Malformed/injection/upload and output-handling tests |
| SEC-07 | MUST protect applicable browser/service surfaces: CSRF for cookie-authenticated state changes, constrained CORS, safe redirects, SSRF/network restrictions, secure session cookies and appropriate security headers. | Configuration review and targeted security tests |
| SEC-08 | MUST bound requests/resource use and protect sensitive flows against abuse (e.g., credential guessing, spam, replay or unauthorized repeated actions). Fail safely without leaking implementation details. | Abuse/rate-limit and replay tests |

## S3 · Data and privacy

| ID | Control | Verification evidence |
|---|---|---|
| SEC-09 | MUST minimize collected/retained data, document purpose and allowed use, control access and export, and define retention/deletion including backups and downstream processors. Assess obligations and data residency when relevant. | Data inventory, retention/export/deletion verification |
| SEC-10 | MUST protect sensitive data in transit and at rest according to risk; use established protocols and managed keys/rotation. Keep secrets outside source and client bundles; scope, rotate and revoke credentials. | Configuration and secret-scan evidence; key/access review |
| SEC-11 | MUST maintain enforceable isolation between users/tenants and data environments, including caches, storage, search and backups. Sanitize or synthesize non-production data. | Isolation tests; environment/data-flow review |
| SEC-12 | MUST make security-relevant actions auditable with actor, action, target, time and outcome; protect audit integrity and access. Redact secrets/sensitive payloads, define retention and monitor abuse. | Sample safe audit events, alert and access tests |

## S4 · Supply chain and infrastructure

| ID | Control | Verification evidence |
|---|---|---|
| SEC-13 | MUST review dependencies, artifacts, external providers and tooling for provenance, vulnerabilities and permission scope. Maintain lockfiles/inventory, scan dependencies and source/secrets, and track remediation; use artifact integrity checks where applicable. | Inventory, scan findings and disposition |
| SEC-14 | MUST isolate environments, protect CI/CD with scoped identities and review/approval, minimize public network surfaces and secure infrastructure/configuration. Prevent untrusted builds from accessing release secrets. | Pipeline/IaC/config scan and access review |
| SEC-15 | MUST maintain vulnerability/incident response ownership, escalation, patch timelines based on severity, credential revocation and recovery practices. Test applicable security controls before release and after material changes. | Incident runbook, findings, remediation and verification |

## S5 · Release and assurance

Define severity/release-blocker policy before implementation based on exploitability, impact, obligations and exposed data. MUST block unresolved release blockers and mandatory-control failures; do not substitute a scan for actual authorization and business-logic tests. Residual non-blocking risk needs a named human owner, documented justification and time-bound remediation. High assurance requires independent qualified security review, appropriate adversarial testing and explicit release authorization.

**Informative references (not certification):** [OWASP ASVS](https://asvs.owasp.org/), [NIST SSDF SP 800-218](https://csrc.nist.gov/Pubs/sp/800/218/Final). Select and pin applicable external security requirements for a product when needed; AI-PEP is not a complete compliance framework.
