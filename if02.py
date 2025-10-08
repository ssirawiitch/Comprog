x = input().split()
y = input().split()

id1=x[0]
GPAX1=x[1]
compprog1=x[2]
CAL11=x[3]
CAL21=x[4]

id2=y[0]
GPAX2=y[1]
compprog2=y[2]
CAL12=y[3]
CAL22=y[4]

p1 = True
p2 = True


if((compprog1 != "A" or (CAL11 >= "D" or CAL21 >= "D"))):
    p1 = False

if(compprog2 != "A" or (CAL12 >= "D" or CAL22 >= "D")):
    p2 = False

if(p1 and p2):

    if float(x[1])>float(y[1]) :
        p2 = False     #gpax

    elif float(y[1])>float(x[1]) :
        p1 = False

    else :
        if x[3]<y[3] :
            p2 = False     #cal1

        elif y[3]<x[3] :
            p1 = False

        else :
            if x[4]<y[4] :          #กลับเครื่องหมายเพราะ d>c>b>a
                p2 = False    #cal2

            elif y[4]<x[4] :
                p1 = False
if(p1 and p2):
    print("Both")
elif(p1):
    print(id1)
elif(p2):
    print(id2)
else:
    print("None")