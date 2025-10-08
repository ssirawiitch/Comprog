a=input()[1:-1].split(",")
b=input()[1:-1].split(",")

a[0]=float(a[0])
a[1]=float(a[1])
a[2]=float(a[2])

b[0]=float(b[0])
b[1]=float(b[1])
b[2]=float(b[2])

c=[a[0]+b[0],a[1]+b[1],a[2]+b[2]]
print(a,"+",b,"=",c)