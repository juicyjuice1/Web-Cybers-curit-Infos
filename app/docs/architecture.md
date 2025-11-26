
# System & Network Architecture

## 1. High-Level Overview
The CyberNews platform uses a monolithic architecture optimized for simplicity and security. It is designed to be deployed on a Linux VPS protected by a strict firewall and VPN.

## 2. System Diagram


[ Internet ]
      |
      | HTTPS (443)
      v
[ Firewall (UFW) ]
      |
      |-----------------|
      |                 | UDP (51820)
      v                 v
[ Nginx / Gunicorn ] [ WireGuard VPN ]
      |                 |
      |                 | (Secure Tunnel)
      v                 v
[ Reflex App (Python) ] <---- [ Admin Workstation ]
      |
      | SQLModel / SQLAlchemy
      v
[ SQLite DB (Encrypted Data) ]
      |
      v
[ Local File System (/files) ]


## 3. Components

### 3.1 Frontend (Reflex)
- **Technology:** React (wrapped by Reflex Python)
- **Responsibility:** UI rendering, State management.
- **Communication:** WebSockets for real-time updates.

### 3.2 Backend (Reflex/Python)
- **Responsibility:** Business logic, Auth, Validation, File processing.
- **Security:** Handles AES-256 encryption/decryption transparently.

### 3.3 Data Layer
- **Database:** SQLite (file-based).
- **Security:** Sensitive columns encrypted at application level.
- **Storage:** `./reflex.db`

### 3.4 Network Layer
- **Public Zone:** Port 443 (Web), Port 80 (Redirect).
- **Management Zone:** Port 22 (SSH), Port 51820 (VPN).
- **Private Zone:** Port 3000 (Reflex), Database file.

## 4. Data Flow
1. **User Request:** Hits UFW -> Nginx -> Reflex App.
2. **Authentication:** Login -> Hash Verify (Bcrypt) -> Session Token.
3. **Data Submission (e.g., Contact):**
   - Input -> Sanitization -> AES-256 Encrypt -> DB Insert.
4. **Data Retrieval:**
   - DB Select -> AES-256 Decrypt -> UI Render.

## 5. Deployment Topology
- **Single Node (VPS):** Cost-effective for startup phase.
- **Scalability:** Can migrate SQLite to PostgreSQL and split Frontend/Backend if needed.