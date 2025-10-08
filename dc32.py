def first_fit(L, e):
    cmd=True
    for i in L:
        if sum(i)+e<=100 and cmd==True:
            i.append(e)
            cmd=False
    if len(L)==0 and cmd==True:
        L.append([e])
        cmd==False
    elif cmd==True:
        L.append([e])

    return L

def best_fit(L, e):
    if len(L)==0:
        L.append([e])
        return
    q=[]
    for x in L:
        if 100-sum(x)-e>=0:
            q.append(100-sum(x)-e)
        else:
            q.append(100)
    m=min(q)
    if m==100:
        L.append([e])
    else:
        L[q.index(m)].append(e)
    return L

def partition_FF(D):
    L=[]
    for e in D:
        first_fit(L,e)
    return L

def partition_BF(D):
    L=[[D[0]]]
    for e in D[1:]:
        best_fit(L,e)
    return L

exec(input().strip())