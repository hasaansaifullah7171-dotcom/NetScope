from scapy.all import sniff


def packet_summary(packet):
    if packet.haslayer("IP"):
        src = packet["IP"].src
        dst = packet["IP"].dst
        proto = packet["IP"].proto

        print(f"{src:<16} -> {dst:<16} | Protocol: {proto}")


def capture_packets():
    print("\n╔══════════════════════════════════╗")
    print("║       NetScope Capture           ║")
    print("╚══════════════════════════════════╝")

    interface = input("\nInterface (example: eth0/wlan0): ").strip()

    if not interface:
        print("[!] Interface required.")
        return

    print(f"\n[+] Capturing on {interface}")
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
        print("\n[!] Permission denied. Run with appropriate privileges.")
    except Exception as e:
        print(f"\n[!] Capture error: {e}")
