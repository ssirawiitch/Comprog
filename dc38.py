station=[]
ans=[]
while True:
    x=input().split()
    if len(x)==1:
        y=x[0]
        break
    s1,s2=x
    station.append((s1,s2))
for e in station:
    if e[0]==y and e[1] not in ans:
        ans.append(e[1])
    elif e[1]==y and e[0] not in ans:
        ans.append(e[0])
m=[]
for i in station:
    if i[0] in ans and i[1]!=y and i[1] not in m:
        m.append(i[1])
    elif i[1] in ans and i[0]!=y and i[0] not in m:
        m.append(i[0])
ans.append(y)
#ans.extend(m)  #extend เอาไว้เพิ่ม list2list ไว้ในlost เดียว
for k in m:
    if k not in ans:
        ans.append(k)
for e in sorted(ans):
    print(e)