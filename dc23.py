time={}
for k in range(int(input())):
    _,_,genre,t=[e.strip() for e in input().split(",")]
    m,s=[int(i) for i in t.split(":")]
    second=m*60+s
    if genre not in time:
        time[genre]=second
    else:
        time[genre]+=second
times={value:key for key,value in time.items()}
if len(times)<3:
    for i in sorted(times,reverse=True):
        x=i//60
        y=i%60
        print(times[i]+" --> "+str(x)+":"+str(y))
else:
    w=0
    for i in sorted(times,reverse=True):
        x=i//60
        y=i%60
        if y<10:
            y="0"+str(y)
        w+=1
        if w<=3:
            print(times[i]+" --> "+str(x)+":"+str(y))