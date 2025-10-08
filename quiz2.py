r=input()
cmd=input()
fr=open(r,'r')
ans=[]
f=0
m=0
for line in fr:
    x=line.strip().split(",")
    if cmd==x[4]:
        if x[3] not in ans:
            ans.append(x[3])
        if x[1]=="F":
            f+=1
        elif x[1]=="M":
            m+=1
ans=[int(e) for e in ans]
ans.sort()
v=[str(e) for e in ans]
if len(ans)==0:
    print("Not found")
elif len(ans)==1:
    print("Section:",str(ans[0])+" --> "+"F =",str(f)+","+" M =",str(m))
elif len(ans)>1:
    print("Sections:",",".join(v),"--> "+"F =",str(f)+","+" M =",str(m))