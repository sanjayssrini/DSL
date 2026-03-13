from xmlrpc.server import SimpleXMLRPCServer
import time

def check(t):
    return time.time()-t

s = SimpleXMLRPCServer(("localhost",8000))
s.register_function(check)
s.serve_forever()
