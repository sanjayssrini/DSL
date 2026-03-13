import socket

value = 0

s = socket.socket()
s.bind(("localhost", 5000))
s.listen()

while True:
    c,addr = s.accept()
    num = int(c.recv(1024).decode())
    value+=num
    print("Value:",value)
    c.send((str(value)).encode())