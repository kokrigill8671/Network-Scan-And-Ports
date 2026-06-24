import socket

target = "10.91.114.156"
port = 8080

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.settimeout(5)

result = sock.connect_ex((target, port))

print("Result =", result)

if result == 0:
    print("OPEN")
else:
    print("CLOSED")

sock.close()