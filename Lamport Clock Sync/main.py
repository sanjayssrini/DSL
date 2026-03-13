clock = 0
local = int(input("Local Event:"))
clock = max(clock,local) + 1
print("Clock:", clock)

recv = int(input("Received Timestamp:"))
clock = max(clock,recv) + 1
print("Clock:", clock) 