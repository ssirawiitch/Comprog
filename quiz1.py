x=[int(e) for e in input().split()]
x=sorted(x)
m=len(x)
ans=""
if m%2==0:
    m=m//2
    m=m//2
    q1=x[m]
    q3=x[m+len(x)//2]

else:
    m=m//2
    m=m//2
    q1=(x[m]+x[m-1])/2  #20
    q3=(x[m+len(x)//2+1]+x[m+len(x)//2])/2  #22.5
iqr=q3-q1
l=q1-1.5*iqr
u=q3+1.5*iqr
print(q1,q3,iqr)

for i in x:
    if i<l or i>u:
        ans=ans+str(i)+" "
print("L = ",l,"U = ",u)
if ans!="":
    print(ans)
else:
    print("Not found")