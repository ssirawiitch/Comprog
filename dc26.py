s={}
uids=[]
for i in range(int(input())):
    x=input()
    f=x.find(":")
    s[x[:f]]=set(x[f+1:].split(","))  #set cant add list
    uids.append(x[:f])
q=str(input())
found=False
for e in uids:
    if e!=q and len(s[q] & s[e])>0:
        print(e)
        found=True
    
if not found:
    print("Not Found")