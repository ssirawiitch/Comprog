x=int(input())
item={}
sale={}
for i in range(x):
    product=input().split()
    product[1]=int(product[1])
    item[product[0]]=product[1]
y=int(input())
for j in range(y):
    a=input().split()
    a[1]=int(a[1])
    if a[0] in sale:
        sale[a[0]]+=a[1]
    else:
        sale[a[0]]=a[1]

ans=[]
name=[]
price=[]
paid=0
for k in sale:
    if k in item:
        paid=paid+sale[k]*item[k]
        name.append(k)
        price.append(sale[k]*item[k])

if len(name)==0:
    print("No ice cream sales")
else:
    print("Total ice cream sales: ",float(paid))
    m=max(price)
    for i in range(len(price)):
        if price[i]==m:
            ans.append(name[i])
    ans.sort()
    print("Top sales: "+", ".join(ans))