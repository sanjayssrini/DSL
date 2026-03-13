import socket

s = socket.socket()
s.connect(("localhost", 5000))
x = input("Add value:")
s.send(x.encode())

print("Shared Value:", s.recv(1024).decode())