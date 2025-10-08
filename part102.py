#rle

res=""
a=1
x=input()
if x!= 'str2RLE' and x != 'RLE2str':
    print("Error")

if x=='str2RLE':
    y=input()
    for i in range(len(y)-1):
        if y[i+1]==y[i]:
            a+=1
            res=res+y[i]+" "+str(a)
        else:
            res=res+y[i]+" "+str(a)

elif x=='RLE2str':
    y=input().split(" ")
    pass