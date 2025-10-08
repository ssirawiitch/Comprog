want={}
for i in range(int(input())):
    x=input().split()
    want[x[0]]=int(x[1])

s=[]
for k in range(int(input())):
    x=input().split()
    x[0],x[1]=float(x[1]),x[0]
    s.append(x)
s=sorted(s)
ans=[]
for j in s[::-1]:
    cmd=True
    if want[j[2]]!=0:
        want[j[2]]-=1
        ans.append([j[1],j[2]])
    else:
        for e in range(3,6):
            if want[j[e]]!=0 and cmd==True:
                want[j[e]]-=1
                ans.append([j[1],j[e]])
                cmd=False

for e in sorted(ans):
    print(" ".join(e))