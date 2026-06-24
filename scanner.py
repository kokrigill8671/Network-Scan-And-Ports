import socket

target = input("Enter IP Address: ")

ports = [
    20,21,22,23,25,
    53,67,68,69,
    80,110,123,135,137,138,139,143,
    161,389,443,445,465,587,
    993,995,
    1433,1521,
    3306,3389,
    5432,5900,
    6379,
    8080,8443,
    8888,9000,9090
]

print(f"\nScanning {target}...\n")

for port in ports:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((target, port))

        print(f"Port {port} -> Result: {result}")

        if result == 0:
            print(f"[OPEN] Port {port}")
        else:
            print(f"[CLOSED] Port {port}")

        sock.close()

    except Exception as e:
        print(f"Error on port {port}: {e}")

print("\n====================")
print("  SCAN COMPLETE")
print("====================")