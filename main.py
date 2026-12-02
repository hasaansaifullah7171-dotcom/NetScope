#!/usr/bin/env python3

import socket
import subprocess
from scapy.all import sniff


# ==============================
# NETWORK DISCOVERY
# ==============================

def network_discovery():
    print("\n╔══════════════════════════════════╗")
    print("║       NetScope Discovery        ║")
    print("╚══════════════════════════════════╝")

    hostname = socket.gethostname()

    try:
        local_ip = socket.gethostbyname(hostname)
    except socket.gaierror:
        local_ip = "Unknown"

    print(f"\nHostname : {hostname}")
    print(f"Local IP : {local_ip}")

    print("\n[+] Network interfaces:\n")

    try:
        result = subprocess.run(
            ["ip", "-br", "addr"],
            capture_output=True,
            text=True
        )
        print(result.stdout)

    except Exception as error:
        print(f"[!] Error: {error}")


# ==============================
# PACKET SUMMARY
# ==============================

def packet_summary(packet):

    if packet.haslayer("IP"):

        src = packet["IP"].src
        dst = packet["IP"].dst
        proto = packet["IP"].proto

        print(
            f"{src:<16} -> "
            f"{dst:<16} | "
            f"Protocol: {proto}"
        )


# ==============================
# PACKET CAPTURE
# ==============================

def capture_packets():

    print("\n╔══════════════════════════════════╗")
    print("║        NetScope Capture          ║")
    print("╚══════════════════════════════════╝")

    interface = input(
        "\nInterface (example: wlan0): "
    ).strip()

    if not interface:
        print("[!] Interface required.")
        return

    print(f"\n[+] Capturing on: {interface}")
    print("[+] Press Ctrl+C to stop.\n")

    try:

        sniff(
            iface=interface,
            prn=packet_summary,
            store=False
        )

    except KeyboardInterrupt:

        print("\n\n[+] Capture stopped.")

    except PermissionError:

        print(
            "\n[!] Permission denied."
            "\n    Try running with sudo."
        )

    except Exception as error:

        print(f"\n[!] Capture error: {error}")


# ==============================
# MAIN MENU
# ==============================

def main():

    while True:

        print("""
╔══════════════════════════════════╗
║            NetScope              ║
║     Network Analysis Toolkit     ║
╠══════════════════════════════════╣
║  1. Network Discovery            ║
║  2. Packet Capture               ║
║  3. Packet Analysis              ║
║  4. Traffic Statistics           ║
║  5. Generate Report              ║
║  0. Exit                         ║
╚══════════════════════════════════╝
""")

        choice = input("NetScope > ").strip()

        if choice == "1":

            network_discovery()
            input("\nPress Enter to continue...")

        elif choice == "2":

            capture_packets()
            input("\nPress Enter to continue...")

        elif choice == "3":

            print("\n[+] Packet Analysis coming next...")
            input("\nPress Enter to continue...")

        elif choice == "4":

            print("\n[+] Traffic Statistics coming next...")
            input("\nPress Enter to continue...")

        elif choice == "5":

            print("\n[+] Report Generator coming next...")
            input("\nPress Enter to continue...")

        elif choice == "0":

            print("\n[+] Exiting NetScope...")
            break

        else:

            print("\n[!] Invalid option.")


if __name__ == "__main__":
    main()
