
# CyberNews Project Management
**Format:** AppFlowy / Markdown

## 1. Executive Summary
Development of a secure, responsive web platform for cybersecurity news and education.
**Stack:** Python (Reflex), SQLite, TailwindCSS.
**Focus:** Security-by-design, RGPD compliance, and secure file handling.

## 2. User Stories & Backlog

### Epic 1: Public Information (Completed)
- [x] **US-01:** As a visitor, I want to view latest cyber news so I can stay informed.
- [x] **US-02:** As a visitor, I want to filter news by category (Alert, Breach).
- [x] **US-03:** As a visitor, I want to see security recommendations tailored to my profile (Individual/Corp).

### Epic 2: Authentication & Identity (Completed)
- [x] **US-04:** As a user, I want to sign up securely with a strong password.
- [x] **US-05:** As a system, I must encrypt sensitive user data (Email, Name) at rest.
- [x] **US-06:** As a user, I want to see my password strength in real-time.

### Epic 3: Secure Interaction (Completed)
- [x] **US-07:** As a user, I want to send encrypted messages to admins.
- [x] **US-08:** As a user, I want to upload files securely (PDF/Img) for analysis.
- [x] **US-09:** As an admin, I want to view and delete uploaded files.

### Epic 4: Compliance & Infrastructure (Completed)
- [x] **US-10:** As a DPO, I want a Privacy Policy page detailing RGPD rights.
- [x] **US-11:** As a DevOps, I want an Ansible playbook for automated deployment.
- [x] **US-12:** As a SecOps, I want a Firewall and VPN configuration guide.

## 3. Technical Architecture Decisions
- **Frontend/Backend:** Reflex (Python) - Chosen for unified codebase and rapid dev.
- **Database:** SQLite (Dev/Small Prod) - Zero config, easy backup.
- **ORM:** SQLModel - Modern, type-safe interaction.
- **Encryption:** AES-256-GCM (Cryptography lib) - Industry standard.
- **CSS:** TailwindCSS - Utility-first, responsive.

## 4. Remote-First Startup Constraints
1. **No Trust Network:** All internal tools require VPN.
2. **Zero Touch Deployment:** Ansible used for all infrastructure changes.
3. **Audit Everything:** All admin actions logged.

## 5. Risk Assessment Matrix
| Risk | Probability | Impact | Mitigation |
|------|------------|--------|------------|
| SQL Injection | Low | High | ORM usage (SQLModel) |
| XSS | Medium | Medium | Reflex strict escaping + CSP |
| Data Leak | Low | Critical | AES-256 Database Encryption |
| DDoS | Medium | Medium | Cloudflare + UFW Rate Limiting |

## 6. Sprint Planning
- **Sprint 1:** Core UI & News Feed (Done)
- **Sprint 2:** Auth & Encryption (Done)
- **Sprint 3:** File Server & Contact (Done)
- **Sprint 4:** Security Audit & DevOps (Done)

## 7. Deployment Pipeline
1. **Code:** Git Push
2. **CI:** Linting (Black/Ruff) + Tests
3. **CD:** Ansible Playbook -> Production Server
   - Updates Code
   - Updates Venv
   - Migrates DB
   - Restarts Service

## 8. Security Compliance Checklist
- [x] HTTPS Enforced (Prod)
- [x] DB Encryption Active
- [x] Weak Passwords Rejected
- [x] CSRF Tokens on Forms
- [x] Admin Routes Protected
- [x] Logs Rotation Configured


