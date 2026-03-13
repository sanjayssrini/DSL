import xmlrpc.client, time

s = xmlrpc.client.ServerProxy("http://localhost:8000")
t = time.time()

print("Time Diff:", s.check(t))