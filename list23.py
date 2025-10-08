p=[]
n=int(input())
for i in range(n):
    x,y=input().split()
    x=float(x)
    y=float(y)
    d=(x*x+y*y)**0.5
    p.append([d,i+1,x,y])
p.sort()
d,k,x,y=p[2]
print("#"+str(k)+": ("+str(x)+", "+str(y)+")")
