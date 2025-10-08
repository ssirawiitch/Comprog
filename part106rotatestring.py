cmd=input().strip()
times=int(input())
t=[]

for i in range(times):
    t+=[input().strip()]
m=len(t[0])
invalid = False
for i in range(1,len(t)):
    if len(t[i]) != m:
        invalid = True
        break
if invalid:
    print("Invalid size")

else:
    if cmd=="90":
        s=""
        for line in t[::-1]:
            s+= line
        for i in range(m):
            print(s[i::m])
    elif cmd=="180":
        for line in t[::-1]:
            print(line[::-1])
    elif cmd=="flip":
        for line in t:
            print(line[::-1])
