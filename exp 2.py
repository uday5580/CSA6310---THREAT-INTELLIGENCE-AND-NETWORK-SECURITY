
import socket

target = input("Enter target IP address: ")

ports = [21, 22, 23, 25, 53, 80, 110, 443, 3306, 8080]

print("\nScanning target:", target)

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((target, port))

    if result == 0:
        print("Port", port, "is OPEN")
    else:
        print("Port", port, "is CLOSED or FILTERED")

    s.close()

print("\nPort scanning completed.")
