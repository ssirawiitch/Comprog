cmd=input().split()
x=open(cmd[0],"r")
y=open(cmd[1],"r")

def less(sid1,sid2):
    if sid1[-2:] < sid2[-2:]:
        return True
    elif sid1[-2:] > sid2[-2:]:
        return False
    else:
        return sid1<sid2
    
def read_next(f):
    t=f.readline()
    if len(t)==0:
        return ["",""]
    return t.strip().split()

sid1,g1=read_next(x)
sid2,g2=read_next(y)
while sid1 != "" and sid2 != "":
    if less(sid1,sid2):
        print(sid1,g1)
        sid1,g1=read_next(x)
    else:
        print(sid2,g2)
        sid2,g2=read_next(y)

while sid1!="":
    print(sid1,g1)
    sid1,g1=read_next(x)
while sid2!="":
    print(sid2,g2)
    sid2,g2=read_next(y)

x.close()
y.close()