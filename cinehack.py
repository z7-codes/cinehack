#!/usr/bin/env python3
import os
import sys
import time
import random

# Raw Hollywood Movie Hacker Terminal - Matrix & Fast-Scrolling Exploit Stream
GREEN = "\033[32m"
BRIGHT_GREEN = "\033[1;32m"
CYAN = "\033[36m"
YELLOW = "\033[1;33m"
RED = "\033[1;31m"
RESET = "\033[0m"
CLEAR = "\033[2J\033[H"

TARGET = sys.argv[1] if len(sys.argv) > 1 else "HRS_GROUP_SECURE_VAULT"

RAW_STREAMS = [
    f"{GREEN}[+] Initializing zero-day kernel payload against {TARGET}...",
    f"{BRIGHT_GREEN}[+] Bypassing DEP, ASLR, and stack canary protections...",
    f"{CYAN}0x0000   45 00 00 54 ab cd 40 00  40 06 a1 b2 c0 a8 01 64   E..T..@.@......d",
    f"{YELLOW}CRACKING HASH: $2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2 [bcrypt - 4,820k/s]",
    f"{GREEN}[+] Injecting shellcode into PID 4192 (lsass.exe) -> MEM_COMMIT|MEM_RESERVE",
    f"{BRIGHT_GREEN}[+] Establishing encrypted reverse HTTPS tunnel on port 443 [ESTABLISHED]",
    f"{RED}[!] WARNING: Intrusion detection heuristic flagged 1 packet. Auto-rerouting proxy...",
    f"{CYAN}[TLS 1.3] ClientHello -> Cipher: TLS_AES_256_GCM_SHA384 (SNI: {TARGET})",
    f"{GREEN}[+] Deploying privilege escalation vector (CVE-2024-38816)...",
    f"{YELLOW}DECRYPT: AES-256-CBC cipher block decrypted successfully. Key: 0x4F7A9B...",
    f"{BRIGHT_GREEN}[+] ROOT PRIVILEGES CONFIRMED. UID=0 (root) - SYSTEM COMPROMISED.",
    f"{CYAN}[HTTP/1.1] GET /api/v1/vault/session?token=eyJhbGci... 200 OK (1420 bytes)",
    f"{GREEN}SYNAPSE: Exfiltrating database schema tables (users, transactions, vault)...",
]

MATRIX_CHARS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%^&*()*&^%+-/~\\|<>?;"

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"{BRIGHT_GREEN}=== CINEHACK HOLLYWOOD TERMINAL ENGINE v5.0 [TARGET: {TARGET}] ==={RESET}\n")
    time.sleep(1)

    try:
        while True:
            # Print 1 to 3 random fast scrolling lines
            batch_size = random.randint(1, 3)
            for _ in range(batch_size):
                line_type = random.choice(["stream", "matrix", "hex"])
                if line_type == "stream":
                    print(random.choice(RAW_STREAMS))
                elif line_type == "matrix":
                    line = "".join(random.choices(MATRIX_CHARS, k=random.randint(60, 100)))
                    print(f"{GREEN}{line}{RESET}")
                else:
                    hex_line = f"0x{random.randint(0,0xffffff):06x}   " + " ".join([f"{random.randint(0,255):02x}" for _ in range(16)] + ["  ", f"TARGET_{random.randint(100,999)}"])
                    print(f"{CYAN}{hex_line}{RESET}")
            
            time.sleep(random.uniform(0.02, 0.08))
    except KeyboardInterrupt:
        print(f"\n{RED}[!] CineHack session safely terminated.{RESET}")

if __name__ == "__main__":
    main()
