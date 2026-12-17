#!/usr/bin/env python3
import os
import sys
import time
import random
import shutil

# CineHack Pro - Hollywood Technobabble Terminal Engine
# Inspired by dustinkirkland/hollywood

TARGET = sys.argv[1] if len(sys.argv) > 1 else "HRS_GROUP_SECURE_VAULT"

WIDGETS = [
    "EXPLOIT_ENGINE",
    "PACKET_SNIFFER",
    "HASH_CRACKER",
    "PROCESS_MONITOR",
    "HEX_DUMP",
    "MATRIX_RAIN",
    "APG_PASSWORD",
    "SYSTEM_LOGS"
]

def clear_screen():
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()

def get_widget_content(widget_type, width, height):
    lines = []
    for _ in range(height):
        if widget_type == "EXPLOIT_ENGINE":
            line = random.choice([
                f"[+] Injecting payload into PID {random.randint(1000,9999)}",
                f"[+] Bypassing DEP & ASLR for {TARGET}",
                f"[+] CVE-2024-38816 RCE vector executed",
                f"[+] Establishing reverse shell on port 443",
                f"[!] Warning: firewall rule matched",
            ])
        elif widget_type == "PACKET_SNIFFER":
            ip1 = f"{random.randint(10,192)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}"
            ip2 = f"185.199.108.153"
            line = f"TCP {ip1}:{random.randint(1024,65535)} -> {ip2}:443 [SYN] Seq={random.randint(0,999999)}"
        elif widget_type == "HASH_CRAKER":
            hash_str = "".join(random.choices("0123456789abcdef", k=16))
            line = f"CRACKING $2y$10${hash_str}... [{random.randint(1,9)},{random.randint(100,999)}k h/s]"
        elif widget_type == "PROCESS_MONITOR":
            line = f"PID {random.randint(100,9999)} root      20   0  {random.randint(100,900)}m  {random.randint(10,80)}m  {random.randint(1,9)}s S  {random.randint(0,99)}.{random.randint(0,9)}  {random.randint(0,9)}.{random.randint(0,9)} python3"
        elif widget_type == "HEX_DUMP":
            offset = f"0x{random.randint(0,0xfffff):06x}"
            hexes = " ".join([f"{random.randint(0,255):02x}" for _ in range(8)])
            line = f"{offset}  {hexes}  {TARGET[:8]}"
        elif widget_type == "MATRIX_RAIN":
            line = "".join(random.choices("01abcdefABCDEF@#$%&*+-/\\", k=width-2))
        elif widget_type == "APG_PASSWORD":
            pwd = "".join(random.choices("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$*", k=16))
            line = f"APG GEN: {pwd} (Entropy: {random.randint(110,128)} bits)"
        else:
            line = f"LOG: conn established to {TARGET} [status 200 OK]"
        
        lines.append(line[:width-4])
    return lines

def main():
    try:
        while True:
            cols, rows = shutil.get_terminal_size()
            if rows < 15 or cols < 60:
                print("Terminal too small. Please resize.")
                time.sleep(1)
                continue

            clear_screen()
            
            # Split screen into 4 quadrants
            half_r = rows // 2
            half_c = cols // 2

            widgets = random.sample(WIDGETS, 4)

            # Pane 1: Top-Left
            w1_lines = get_widget_content(widgets[0], half_c, half_r - 1)
            for i, l in enumerate(w1_lines):
                sys.stdout.write(f"\033[{i+1};1H\033[32m{l}\033[0m")

            # Pane 2: Top-Right
            w2_lines = get_widget_content(widgets[1], cols - half_c, half_r - 1)
            for i, l in enumerate(w2_lines):
                sys.stdout.write(f"\033[{i+1};{half_c+1}H\033[36m{l}\033[0m")

            # Pane 3: Bottom-Left
            w3_lines = get_widget_content(widgets[2], half_c, rows - half_r - 2)
            for i, l in enumerate(w3_lines):
                sys.stdout.write(f"\033[{half_r + i + 1};1H\033[33m{l}\033[0m")

            # Pane 4: Bottom-Right
            w4_lines = get_widget_content(widgets[3], cols - half_c, rows - half_r - 2)
            for i, l in enumerate(w4_lines):
                sys.stdout.write(f"\033[{half_r + i + 1};{half_c+1}H\033[35m{l}\033[0m")

            # Status bar
            status = f" CINEHACK HOLLYWOOD ENGINE :: TARGET: {TARGET} :: PRESS CTRL+C TO EXIT "
            sys.stdout.write(f"\033[{rows};1H\033[42m\033[30m{status.center(cols)}\033[0m")
            sys.stdout.flush()

            time.sleep(0.15)

    except KeyboardInterrupt:
        sys.stdout.write("\033[0m\n[!] CineHack Hollywood Session Terminated.\n")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
