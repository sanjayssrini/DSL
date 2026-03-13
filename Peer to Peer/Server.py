import socket,os

s = socket.socket()
s.bind(("localhost",5001))
s.listen(1)

c,addr = s.accept()

files = os.listdir(".")
c.send(str(files).encode())

name = c.recv(1024).decode()
f = open(name,"rb")

c.send(f.read())
