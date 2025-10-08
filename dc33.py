def add_poly(p1, p2):
    p=dict([(c,e) for e,c in p2])
    for c,e in p1:
        if e in p:
            p[e]+=c
        else:
           p[e]=c
    return [(p[e],e) for e in sorted(p)[::-1] if p[e] != 0]

def mult_poly(p1, p2):
    p={}
    for c1,e1 in p1:
        for c2,e2 in p2:
            e=e1+e2
            c=c1*c2
            if e in p:
                p[e] +=c
            else:
                p[e]=c
    return [(p[e],e)for e in sorted(p)[::-1] if p[e]!=0]
    # ans={}
    # a=[[c,e] for c,e in p1]
    # b=[[c,e] for c,e in p2]
    # for x,y in a:
    #     for w,z in b:
    #         if (y+z) not in ans:
    #             ans[y+z]=(x*w)
    #         else:
    #             ans[y+z]+=(x*w)
    # return [(value,key) for key,value in ans.items()]

for i in range(3):
    exec(input().strip())