n = int(input("No of Processes:"))
req = []

for i in range(n):
    p = input("Process:")
    t = int(input("TimeStamp:"))
    req.append((t,p))

req.sort()

print("Voting result:")
for r in req:
    print(r[1], "gets vote and enters CS.")