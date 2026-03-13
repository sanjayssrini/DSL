import socket, threading

clients = []

def chat(c):
    while True:
        msg = c.recv(1024)
        print(msg.decode())
        for x in clients:
            x.send(msg)

s = socket.socket()
s.bind(("localhost",5002))
s.listen()

while True:
    c,addr = s.accept()
    clients.append(c)
    threading.Thread(target = chat, args =(c,)).start()
