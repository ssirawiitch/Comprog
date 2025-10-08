cid={}
f=open(input().strip())
for line in f:
    id,course=[e.strip() for e in line.split(",")]
    cid[id]=course
f.close()

teacher={}
f=open(input().strip())
for line in f:
    tid,name=[e.strip() for e in line.split(",")]
    teacher[tid]=name
f.close()

a=open(input().strip())
for line in a:
    c,e=[e.strip() for e in line.strip().split(",")]
    if c not in cid or e not in teacher:
        print("record error")
    if c in cid and e in teacher:
        print(cid[c]+","+teacher[e])
a.close()