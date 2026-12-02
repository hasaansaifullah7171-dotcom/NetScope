import socket
import subprocess


def get_local_info():
    hostname = socket.gethostname()

    try:
        ip = socket.gethostbyname(hostname)
    except socket.gaierror:
        ip = "Unknown"

    return hostname, ip


def discover():
    hostname, ip = get_local_info()

    print("\n╔══════════════════════════════════╗")
    print("║       NetScope Discovery        ║")
    print("╠══════════════════════════════════╣")
    print(f"║ Hostname : {hostname:<20}║")
    print(f"║ Local IP : {ip:<20}║")
    print("╚══════════════════════════════════╝")

    print("\n[+] Network interface information:\n")

    try:
        result = subprocess.run(
            ["ip", "-br", "addr"],
            capture_output=True,
            text=True
        )
        print(result.stdout)
    except Exception as e:
        print(f"[!] Error: {e}")
