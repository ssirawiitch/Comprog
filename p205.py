p=input()
q=input()
x=p.lower()
y=q.lower()
word1=""
word2=""
for i in range(len(x)):
    if "a"<=x[i]<="z":
        word1+=x[i]
for j in range(len(y)):
    if "a"<=y[j]<="z":
        word2+=y[j]

a={}
b={}
for i in word1:
    if i not in a:
        a[i]=1
    elif i in a:
        a[i]+=1
for i in word2:
    if i not in b:
        b[i]=1
    elif i in b:
        b[i]+=1
# {'x': 2, 'y': 1, 'z': 3}
# {'z': 1, 'y': 5, 'x': 1}

c={}  #ที่ต้องลบใส่ไว้ใน list
d={}
for i in a:
    if i not in b:
        if i not in c:
            c[i]=a[i]
            a[i]-=a[i]
    if i in b:
        if a[i]>b[i]:
            if i not in c:
                c[i]=(a[i]-b[i])
                a[i]-=(a[i]-b[i])
#a={x:1,y:1,z:1}
#b={z:1,y:5,x:1}
#c={x:1,z:2}
for i in b.keys():
    if i not in a.keys():
        d[i]=(b[i])
        
    if i in a.keys() :
        if b[i]!=a[i]:
            d[i]=(abs(b[i]-a[i]))
#d={y:4}
if len(c)==0:
    print("- None")
else:
    for i in c:
        if c[i]==1:
            u=i
        elif c[i]>1:
            u=i+"'s"
        print("- remove"+" "+str(c[i])+" "+str(u))
print(q)
if len(d)==0:
    print("- None")
else:
    for i in d:
        if d[i]==1:
            u=i
        elif d[i]>1:
            u=i+"'s"
        print("- remove"+" "+str(d[i])+" "+str(u))