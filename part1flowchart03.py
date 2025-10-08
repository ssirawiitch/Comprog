import math
x = input().split()
a,b,c,d = int(x[0]), int(x[1]), int(x[2]), int(x[3])

if a==1:
    c=int(x[3])
    d=int(x[2])
    if b==1:
        c=c+d
    else:
        if b==2:
            c=c-d
        else:
            if b !=3:
                c=c+(c**d)
            else:
                c=c/d
    a=(d+(((c/b)**3+d)**0.5))/(2+b*d)

else:
    if a==2:
        if b>3:
            c=((c+d)/d)+((c+d)/d)**d
        else:
            if b>2:
                c=(c+d)/d
                a=math.log(c,10)  #or use math.log10(c)
            else:
                if b>1:
                    c=c+d
                else:
                    pass
            a=math.log(c,10)  #or use math.log10(c)

    else:
        while True:
            if a<=d or a<b:
                break
            elif a>d:
                a=a-2
                if a<b:
                    pass
                else:
                    c=c+a
            else:
                pass
print(a,b,c,d)