import subprocess

def is_alive(ip):
    try:
        result = subprocess.run(
            ["ping", "-n", "1", ip],
            capture_output=True,
            text=True
        )
        return "TTL=" in result.stdout
    except:
        return False

for i in range(1, 255):
    ip = f"192.168.1.{i}"

    if is_alive(ip):
        print(f"[+] Alive: {ip}")