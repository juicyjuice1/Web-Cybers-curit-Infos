
# WireGuard VPN Setup Guide

## 1. Overview
WireGuard is a modern, high-performance VPN used here to secure administrative access to the CyberNews backend. Admin interfaces should NEVER be exposed publicly.

## 2. Server Installation
bash
sudo apt install wireguard


## 3. Key Generation
Generate private and public keys for the server:
bash
wg genkey | tee privatekey | wg pubkey > publickey


## 4. Server Configuration (/etc/wireguard/wg0.conf)
Create the interface config:
ini
[Interface]
Address = 10.100.0.1/24
SaveConfig = true
PostUp = ufw route allow in on wg0 out on eth0
PostUp = iptables -t nat -I POSTROUTING -o eth0 -j MASQUERADE
PostDown = ufw route delete allow in on wg0 out on eth0
PostDown = iptables -t nat -D POSTROUTING -o eth0 -j MASQUERADE
ListenPort = 51820
PrivateKey = <SERVER_PRIVATE_KEY>

[Peer] # Admin Laptop 1
PublicKey = <CLIENT_PUBLIC_KEY>
AllowedIPs = 10.100.0.2/32


## 5. Client Configuration (Admin Laptop)
File: `cybernews-admin.conf`
ini
[Interface]
PrivateKey = <CLIENT_PRIVATE_KEY>
Address = 10.100.0.2/24
DNS = 1.1.1.1

[Peer]
PublicKey = <SERVER_PUBLIC_KEY>
Endpoint = <SERVER_PUBLIC_IP>:51820
AllowedIPs = 10.100.0.0/24  # Route VPN traffic only
PersistentKeepalive = 25


## 6. Start VPN
On Server:
bash
sudo wg-quick up wg0
sudo systemctl enable wg-quick@wg0


On Client:
Import the `.conf` file into WireGuard client and connect.

## 7. Accessing Protected Resources
Once connected, you can access internal services (like the database or dev ports) securely via the VPN IP (e.g., `10.100.0.1`).


