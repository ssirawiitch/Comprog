t=input().lower()
count={}
for c in t:
    if "a"<=c<="z":
        if c in count:
            count[c]+=1
        else:
            count[c]=1

x=[]
for c in count:
    x.append([-count[c],c])
x.sort()
for cnt,c in x:
    print(c, "->", -cnt)