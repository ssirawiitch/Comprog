s=[]
cmd=False
for i in range(int(input())):
    s.append([e.strip() for e in input().split()])
find=set(input().split())
s.sort()
for j in s:
    s=set([j[1],j[2],j[3]])
    s &= find
    if len(s)==1 and len(find)==1:
        cmd=True
        print(" ".join(j))
    elif len(s)==2 and len(find)==2:
        cmd=True
        print(" ".join(j))
    elif len(s)==3 and len(find)==3:
        cmd=True
        print(" ".join(j))
if not cmd:
    print("Not Found")