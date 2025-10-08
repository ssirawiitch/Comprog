x=input().split()   #เป็น list
y=input().split()
A=x[2]
B=y[2]

month=["January","February","March","April","May","June","July","August","September","October","November","December"]
#เปลี่ยนเดือนเป็นตัวเลขก่อน
for i in range(len(month)):
    if x[1]==month[i]:
        x[1] = i+1
        break

for i in range(len(month)):
    if y[1]==month[i]:
        y[1] = i+1
        break
 
if int(x[3])>int(y[3]) :
    print(y[0])

elif int(x[3])<int(y[3]):
    print(x[0])

else :
    #กรณีที่ปีเท่ากันแล้ว
    #เวลาเรียงค่า string มันจะเรียงจากตัวหน้าเสมอ เรียงว่าตัวไหนมีค่ามากกว่า โดยตัว A จะมีค่าน้อยที่สุด
    if x[1]<y[1]:
        print(x[0])
    
    elif x[1]>y[1]:
        print(y[0])
    
    else:
        #กรณีเดือนเท่ากันแล้ว
        #ใช้ index in string
        if int(A[:-1])>int(B[:-1]):
            print(y[0])
        
        elif int(A[:-1])<int(B[:-1]):
            print(x[0])

        else:
            print(x[0]+" "+y[0])
