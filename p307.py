words={}
for i in range(int(input())):
    name=input().strip()
    ws=input().split()
    words[name]=ws

while True:
    x=input().strip()
    point=[]
    if x=="-1":
        break
    for name in words.keys():
        p=words[name].count(x)/len(words[name])*1/len(set(words[name]))
        point.append((p,name))
    if max(point)[0]==0:
        print("NOT FOUND")
    else:
        print(max(point)[1])