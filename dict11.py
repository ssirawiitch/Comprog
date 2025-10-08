def reverse(d):
    r={}
    for i in d:
        v=d[i]
        r[v]=i
    return r

def keys(d, v):
    ans=[]
    for i in d:
        if d[i]==v:
            ans.append(i)
    return ans

exec(input().strip())