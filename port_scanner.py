import socket

ports = [21,22,23,25,53,80,110,135,139,443,445,3389]

def scan_port(ip, port):

    sock = socket.socket()
    sock.settimeout(1)

    result = sock.connect_ex((ip, port))

    if result == 0:
        print(f"[OPEN] {port}")

    sock.close()