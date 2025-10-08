#function bin(x)  คือการเปลี่ยน x เป็นเลขฐาน2 โดยoutput ที่ออกมาจะขึ้นด้วย 0b
#function int(x,base)  เปลี่ยน x เป็นเลขฐานอะไรก็ได้ข้างหลัง โดยx ที่รับค่าจะต้องเป็น string

x,y=input().split()
x=int(x,2)
y=int(y,2)
x=int(x)
y=int(y)
sum=x+y

a=bin(sum)
print(a[2:])