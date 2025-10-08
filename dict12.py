x=int(input())
dic={}
for i in range(x):
    name=input().split()
    dic[name[0]]=name[1]
    dic[name[1]]=name[0]

y=int(input())
for j in range(y):
    j=input()
    if j in dic.keys():
        print(dic[j])
    else:
        print("Not found")