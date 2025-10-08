x=input().split()
d=[]
for e in x :
    d.append(int(e))
d.sort()
unique = [d[0]]
for i in range(1,len(d)):
    if d[i] != d[i-1] :
        unique.append(d[i])

print(len(unique))
print(unique[:10])