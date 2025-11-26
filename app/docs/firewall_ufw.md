
# UFW Firewall Configuration Guide

## 1. Introduction
UFW (Uncomplicated Firewall) is used to secure the CyberNews host. The default policy is "Deny All Incoming", allowing only explicitly permitted traffic.

## 2. Installation
bash
sudo apt update
sudo apt install ufw


## 3. Configuration Rules

### 3.1 Default Policies
Secure the baseline by rejecting all unsolicited incoming connections.
bash
sudo ufw default deny incoming
sudo ufw default allow outgoing


### 3.2 Essential Services
**SSH (Management):**
*Risk: High if exposed to everyone. Best restricted to VPN IP or specific static IPs.*
bash
sudo ufw allow 22/tcp


**Web Traffic (Public):**
bash
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp


**WireGuard VPN (Admin Tunnel):**
bash
sudo ufw allow 51820/udp


**Reflex Dev Server (Optional/VPN only):**
If running dev server remotely, restrict to trusted IPs:
bash
sudo ufw allow from 192.168.1.0/24 to any port 3000


## 4. Activation
**WARNING:** Ensure SSH allow rule is active before enabling, or you will be locked out.
bash
sudo ufw enable


## 5. Verification
Check status and numbered rules:
bash
sudo ufw status verbose


## 6. Logging
Enable logging for audit trails:
bash
sudo ufw logging on

Logs are stored in `/var/log/ufw.log`.


