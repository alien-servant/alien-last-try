"""Port scan — one IP only, an IP you own and have permission to test.

Run on your own computer with Python:
    python3 port_scan.py

It asks for one IP address and the ports you want to check.
It does not scan a network, and it does not scan an IP you do not own.
A web page cannot run this code.
"""

import ipaddress
import socket


def ask_ip():
    while True:
        text = input("IP address: ").strip()
        try:
            ipaddress.IPv4Address(text)
            return text
        except ValueError:
            print("That is not one IPv4 address. Try again.")


def ask_ports():
    while True:
        text = input("Ports, separated by commas: ").strip()
        ports = []
        ok = bool(text)
        for part in text.split(","):
            part = part.strip()
            if not part.isdigit():
                ok = False
                break
            port = int(part)
            if port < 1 or port > 65535:
                ok = False
                break
            ports.append(port)
        if ok and ports:
            return ports
        print("Type ports as numbers, separated by commas.")


def main():
    ip = ask_ip()
    ports = ask_ports()
    print("IP: " + ip)
    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1.0)
        try:
            result = sock.connect_ex((ip, port))
            if result == 0:
                print("Port " + str(port) + ": open")
            else:
                print("Port " + str(port) + ": closed or no reply")
        except OSError as exc:
            print("Port " + str(port) + ": error: " + str(exc))
        finally:
            sock.close()


if __name__ == "__main__":
    main()
