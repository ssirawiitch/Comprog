anm={}
while True:
    x=input()
    if x=="q":
        break
    name,t=[e.strip() for e in x.split(", ")]
    if t not in anm:
        anm[t]=[name]
    else:
        anm[t].append(name)
for i in anm:
    print(i+": "+", ".join(anm[i]))