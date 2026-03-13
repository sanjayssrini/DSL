n = int(input("Clocks:"))

clocks = []

for i in range(n):
    clocks.append(int(input("Time:")))

avg = sum(clocks)//n
print("Average:", avg)
for i in range(n):
    print("Clock",i+1,":",avg)
    