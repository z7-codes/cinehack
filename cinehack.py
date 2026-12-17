#!/usr/bin/env python3
import os
import sys
import time
import random
import threading
import shutil

# CineHack "Hollywood" Edition - Multi-Pane Split Terminal Simulator
# Replicates the iconic multi-window Hollywood cyber command center experience.

TARGET = sys.argv[1] if len(sys.argv) > 1 else "HRS_GROUP_SECURE_VAULT"

# Clear screen and set up raw terminal
def clear_screen():
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()

# Data generators
EXPLOITS = [
    "EXPLOIT: CVE-2024-38816 [RCE via crafted archive]",
    "BUFFER OVERFLOW: Stack corruption at 0x7fff5fbff800",
    "SHELLCODE: 48 89 e5 48 83 ec 30 48 c7 45 f8 00 00 00 00",
    "BYPASS: SELinux / AppArmor enforcement disabled",
    "PERSISTENCE: Cron job injected into /etc/cron.d/system_update",
    "PRIV_ESC: Kernel exploit successful. UID=0 (root)",
]

PACKETS = [
    "TCP 10.0.0.15:49152 -> 185.199.108.153:443 [SYN] Seq=0 Win=64240",
    "TLSv1.3 Handshake: ClientHello (Cipher: TLS_AES_256_GCM_SHA384)",
    "HTTP/1.1 GET /api/v1/vault/session?user=admin 200 OK (1.4KB)",
    "DNS Query: AAAA target.hrs.com -> 2a04:4e42::400",
    "ICMP Echo Request -> TTL=115 time=14.2ms",
]

HASHES = [
    "CRACKING: $2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC [bcrypt: 4.8M h/s]",
    "RSA KEY: -----BEGIN PRIVATE KEY----- MIIEvgIBADANBgkqhkiG9w0BAQEFA...",
    "JWT DECODE: Header={alg:RS256,typ:JWT} Payload={sub:root,role:admin}",
    "AES-256-CBC: Decrypted payload block 0x4F7A9B3C2D1E [SUCCESS]",
]

PROCESSES = [
    "PID 4192: /usr/bin/lsass.exe [MEMORY INJECTED]",
    "PID 1042: /usr/sbin/sshd -D [LISTENING ON PORT 22]",
    "PID 5821: python3 -c 'import socket,subprocess,os;s=socket.socket()...'",
    "PID 8901: nmap -sS -p- --max-rate=5 185.199.108.153 [ACTIVE]",
]

MATRIX = "0101010101ABCDEFabcdef0123456789@#$%&*X"

def draw_hollywood_screen(rows, cols):
    if rows < 20 or cols < 80:
        print("Terminal window too small. Please resize to at least 80x25.")
        return

    half_r = rows // 2
    half_c = cols // 2

    # We draw 4 distinct split panes using ANSI box characters and data streams
    clear_screen()
    
    # Border & Titles
    sys.stdout.write(f"\033[1;32m") # Green
    
    # Top-Left Pane: Exploit Engine
    sys.stdout.write(f"\033[1;1H+-- EXPLOIT / SHELLCODE ----------------" + "-" * max(0, half_c - 40) + "+")
    for r in range(2, half_r):
        line = random.choice(EXPLOITS)[:half_c - 4]
        sys.stdout.write(f"\033[{r};1H| {line:<{half_c - 3}}|")

    # Top-Right Pane: Packet Sniffer
    sys.stdout.write(f"\033[1;{half_c + 1}H+-- PACKET CAPTURE / TCP ----------------" + "-" * max(0, cols - half_c - 41) + "+")
    for r in range(2, half_r):
        line = random.choice(PACKETS)[:cols - half_c - 4]
        sys.stdout.write(f"\033[{r};{half_c + 1}H| {line:<{cols - half_c - 3}}|")

    # Bottom-Left Pane: Hash Cracking & Decryption
    sys.stdout.write(f"\033[{half_r};1H+-- CRYPTO / DECRYPTION ----------------" + "-" * max(0, half_c - 40) + "+")
    for r in range(half_r + 1, rows - 1):
        line = random.choice(HASHES)[:half_c - 4]
        sys.stdout.write(f"\033[{r};1H| {line:<{half_c - 3}}|")

    # Bottom-Right Pane: Process Monitor & Matrix
    sys.stdout.write(f"\033[{half_r};{half_c + 1}H+-- PROCESS MONITOR / MATRIX ------------" + "-" * max(0, cols - half_c - 41) + "+")
    for r in range(half_r + 1, rows - 1):
        if random.random() > 0.5:
            line = random.choice(PROCESSES)[:cols - half_c - 4]
        else:
            line = "".join(random.choices(MATRIX, k=cols - half_c - 4))
        sys.stdout.write(f"\033[{r};{half_c + 1}H| {line:<{cols - half_c - 3}}|")

    # Status Bar
    sys.stdout.write(f"\033[{rows};1H\033[42m\033[30m TARGET: {TARGET} | STATUS: OVERRIDE IN PROGRESS | PRESS CTRL+C TO EXIT \033[0m")
    sys.stdout.flush()

def main():
    try:
        while True:
            cols, rows = shutil.get_terminal_size()
            draw_hollywood_screen(rows, cols)
            time.sleep(0.1)
    except KeyboardInterrupt:
        sys.stdout.write("\033[0m\n[!] CineHack Hollywood Session Terminated.\n")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
