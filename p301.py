n = int(input())
k = int(input())
cmd=True
if n<0 and k<1:
    print("Invalid n and k")
    cmd=False
elif n<0 :
    print("Invalid n")
    cmd=False
elif k<1:
    print("Invalid k")
    cmd=False

if cmd:
    out = ''
    for i in range(1,k+1):
        if i <=k-1 :
            m=n+1-len(str(i))
        else:
            m=n-len(str(i))
        out += str(i) + '-'*m
    print(out)
# เริ่มหำ Gray codes และแสดงตำมข้อก ำหนด
g=True
ans=["0","1"]
if n==1:
    print(0)
    print(1)
    g=False
i=1
while i<=n and g==True:
    if i==n:
        break
    else:
        reverse_ans=ans[::-1]
        ans.extend(reverse_ans)
        for j in range(len(ans)):
            if j<=len(ans)//2-1:
                ans[j]="0"+str(ans[j])
            else:
                ans[j]="1"+str(ans[j])
        i+=1
x=len(ans)
y=round(x/k)
if g==True and x<=k and cmd==True:
    print(",".join(ans))
elif g==True and cmd==True:
    for i in range(y):
        print(",".join(ans[k*i:i*k+k]))
#print(i*k+k,len(ans))
if i*k+k<len(ans) and g==True and cmd==True:
    print(",".join(ans[i*k+k:]))