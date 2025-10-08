#s-use dict to represent information
#ลบข้อมูลใน _dict ใช้ del dict[keys]
bid={}
all_name=[]
for i in range(int(input())):
    c=True
    x=input().split()
    if x[0]=="B":
        cmd,name,goods,price=[e.strip() for e in x]
        if name not in all_name:
            all_name.append(name)
        if goods not in bid:
            bid[goods]=[price,name]
        else:
            for j in bid:
                if price==bid[j][0]:
                    c=False
                    break
            if c:
                bid[goods]=[price,name]

    if x[0]=="W":
        cmd,name,goods=[e.strip() for e in x]
        del bid[goods]
all_name.sort()
ans={}
another={}
for e in all_name:
    for k in bid:
        if bid[k][1] not in another:
            another[bid[k][1]]=list()
            another[bid[k][1]].append(k)
        elif bid[k][1] in another and k not in another[bid[k][1]]:
            another[bid[k][1]].append(k)

        if e == bid[k][1] and bid[k][1] not in ans:
            ans[bid[k][1]]=int(bid[k][0])
        elif e==bid[k][1] and bid[k][1] in ans:
            ans[bid[k][1]]+=int(bid[k][0])
for u in another:
    another[u].sort()
for e in all_name:
    l=True
    for k in bid:
        if e == bid[k][1]:
            if len(another[bid[k][1]])==1:
                l=False
                print(bid[k][1]+": $"+str(ans[bid[k][1]])+" -> "+k)
            elif len(another[bid[k][1]])>1:
                l=False
                print(bid[k][1]+": $"+str(ans[bid[k][1]])+" -> "+" ".join(another[bid[k][1]]))
                break
    if l:
        print(e+": $0")