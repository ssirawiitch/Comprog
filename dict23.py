times=int(input())
x={}
for i in range(times):
    y=input().split()
    x[y[0]+" "+y[1]]=y[2]   #วิธีเพิ่มค่าใน dict dict[x]=ค่าได้เลย
    x[y[2]]=y[0]+" "+y[1]   #รับค่า2ฝั่ง แบบสลับกัน

result=int(input())
o=[]
for i in range(result):
    want=input()
    o.append(want)
#dict_keys(['Anthony Stark', 'Henry Pym', 'Robert Banner', 'Steven Rogers', 'Natasha Romanoff'])

for i in range(len(o)):
    if o[i] in x.keys() :
        print(o[i]+" "+"-->"+" "+x[o[i]])
    else:
        print(o[i]+" "+"-->"+" "+"Not found")