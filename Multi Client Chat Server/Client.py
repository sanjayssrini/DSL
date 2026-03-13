import socket,threading

def recv(s):
    while True:
        print(s.recv(1024).decode())
s = socket.socket()
s.connect(("localhost",5002))
threading.Thread(target=recv, args=(s,)).start()

while True:
    s.send(input("Enter Message:").encode())
