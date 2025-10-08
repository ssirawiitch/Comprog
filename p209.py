n = int(input()) # อ่ำนจ ำนวนผลไม้
v = list()
for i in range(n):
    x=input().split()
    v.append(x)
c = input().split()

for j in range(len(v)):
    for i in range(len(v[j])):
        if i != 0:
            v[j][i]=float(v[j][i])

if c[0] == 'show' : 
    a=""
    for i in v:
        for j in i:
            a=a+str(j)+" "
        print(a)
        a=""
    
elif c[0] == 'max' :
    x=[]
    for i in v:
        x.append([i[int(c[1])],i[0]])
    max=x[0][0]
    al=x[0][1]
    for j in x:
        if j[0]>max:
            max=j[0]
            al=j[1]
        elif j[0]==max:
            if j[1]<x[0][1]:
                al=j[1]
    print(al+" "+str(max))

elif c[0] == 'avg' :
    sum=0
    for i in v:
        sum+=i[int(c[1])]
    avg=sum/n
    print( round(avg , 4) )

elif c[0] == 'get' : 
    a=""
    for i in v:
        if c[1]==i[0]:
            for j in i:
                a=a+str(j)+" "
    if len(a)==0:
        a=a+str(c[1])+" not found"
    print(a)

elif c[0] == 'sort' :
    x=[]
    for i in v:
        x.append([i[int(c[1])],i[0]])
    x.sort()
    ans=""
    for i in range(len(x)):
        ans=ans+x[i][1]+" "
    print(ans)