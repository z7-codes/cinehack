#!/usr/init/env python3
import os
import sys
import time
import random
import threading
import shutil

# CineHack Professional Hollywood Hacker Terminal v6.0
# Designed for film production, CTF stages, and high-stakes cinematic realism.

THEMES = {
    "matrix": {"fg": "\033[32m", "bright": "\033[1;32m", "accent": "\033[36m"},
    "amber": {"fg": "\033[33m", "bright": "\033[1;33m", "accent": "\033[37m"},
    "red": {"fg": "\033[31m", "bright": "\033[1;31m", "accent": "\033[33m"},
}

EXPLOIT_PAYLOADS = [
    "[+] Initializing zero-day kernel exploit chain...",
    "[+] Bypassing DEP, ASLR, and Kernel Patch Protection (KPP)...",
    "[+] Injecting reflective DLL into PID 4192 (lsass.exe)...",
    "[+] Establishing encrypted AES-256 reverse HTTPS tunnel on port 443...",
    "[!] WARNING: IDS heuristic flagged packet burst. Rerouting via onion proxy...",
    "[+] Deploying privilege escalation vector (CVE-2024-38816)...",
    "[+] Memory address mapped: 0x00007FFF5FBFF800 [RWX - PAGE_EXECUTE_READWRITE]",
    "[+] Hooking WS2_32.dll socket send/recv routines for credential harvesting...",
    "[+] Core dump acquired: 4.2 MB compressed memory snapshot.",
    "[+] ROOT PRIVILEGES CONFIRMED. UID=0 (root) - SYSTEM FULLY COMPROMISED.",
]

PACKET_TRACES = [
    "0x0000   45 00 00 54 ab cd 40 00  40 06 a1 b2 c0 a8 01 64   E..T..@.@......d",
    "0x0010   0a 00 00 01 eb 52 01 bb  3a 4b 88 c1 00 00 00 00   .....R..:K......",
    "[TCP] SYN-ACK handshake established -> 185.199.108.153:443 [ESTABLISHED]",
    "[TLS 1.3] ClientHello -> Cipher: TLS_AES_256_GCM_SHA384",
    "[HTTP/1.1] GET /api/v1/vault/session?token=eyJhbGci... HTTP/1.1",
    "[GEO-TRACE] IP: 185.199.108.153 -> LOCATION: ZURICH, SWITZERLAND (SECURE NODE)",
]

HASH_CRACKS = [
    "CRACKING: $2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2 [bcrypt - 5,420k/s]",
    "STATUS: Key space exhausted 42%. ETA: 00:00:03. MATCH FOUND: 'Admin@987!_Secure'",
    "DECRYPT: AES-256-CBC cipher block decrypted. Key: 0x4F7A9B3C2D1E",
    "JWT SIGNATURE: Verified valid RS256 token payload extracted from header.",
]

MATRIX_CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%^&*()*&^%+-/~\\|<>?;:[]{}abcdefghijklmnopqrstuvwxyz"

def print_help():
    print("""
CineHack Pro v6.0 - Hollywood Cinematic Terminal Engine
Usage: python3 cinehack.py [TARGET_NAME] [theme] [--interactive]
Themes: matrix, amber, red
Example: python3 cinehack.py HRS_GROUP_VAULT matrix
    """)

def main():
    target = "HRS_GROUP_SECURE_VAULT"
    theme_name = "matrix"

    if len(sys.argv) > 1:
        if sys.argv[1] in ["-h", "--help"]:
            print_help()
            sys.exit(0)
        target = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] in THEMES:
        theme_name = sys.argv[2]

    theme = THEMES[theme_name]
    fg = theme["fg"]
    bright = theme["bright"]
    accent = theme["accent"]
    reset = "\033[0m"

    os.system('cls' if os.name == 'nt' else 'clear')
    
    # Cinematic intro banner
    print(f"{bright}=== CINEHACK HOLLYWOOD TERMINAL ENGINE v6.0 ===")
    print(f"{accent}[*] TARGET SPECIFICATION : {target}")
    print(f"{accent}[*] SECURE TUNNEL       : ACTIVE (ENCRYPTED)")
    print(f"{accent}[*] PRESS CTRL+C TO TERMINATE\n{reset}")
    time.sleep(1.5)

    try:
        while True:
            choice = random.choices(
                ["exploit", "packet", "hash", "matrix"],
                weights=[40, 25, 20, 15],
                k=1
            )[0]

            if choice == "exploit":
                print(f"{bright}{random.choice(EXPLOIT_PAYLOADS)}{reset}")
            elif choice == "packet":
                print(f"{accent}{random.choice(PACKET_TRACES)}{reset}")
            elif choice == "hash":
                print(f"{fg}{random.choice(HASH_CRACKS)}{reset}")
            elif choice == "matrix":
                line = "".join(random.choices(MATRIX_CHARS, k=random.randint(70, 110)))
                print(f"{fg}{line}{reset}")

            time.sleep(random.uniform(0.02, 0.07))

    except KeyboardInterrupt:
        print(f"\n\033[1;31m[!] CineHack session terminated securely. Evidence wiped.\033[0m{reset}")

if __name__ == "__main__":
    main()
