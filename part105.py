sump=0
sums=0
A=0

for e in range(9):
    x = input().split(" ")
    p=int(x[0])
    s=int(x[1])
    c=int(x[2])
    sums = sums + s
    sump = sump + p

    if x[2]=="1" :
        if s<(p+2):
            A+=s
        elif s>(p+2):
            A=A+p+2
        else:
            A=A+s

A=(A*1.5-sump)*0.8
if A >=0:
    A=int(A)
elif A<0:
    A=A//1
    A=round(A)
B=sums-A

print(sums)
print(A)
print(B)