import socket

s = socket.socket()
s.connect(("localhost",5001))
print("Files:", s.recv(1024).decode())

name = input("Enter File:")
s.send(name.encode())

data = s.recv(4096)
open("recv_"+name, "wb").write(data)
print("File Recieved")