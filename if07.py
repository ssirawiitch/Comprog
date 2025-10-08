number=int(input())

if number <1000 :
    print(number)

elif number < 10000 :
    number =number/1000
    print(str(round(number,1))+"K")

elif number <= 100000 :
    number=number/1000
    print(str(round(number))+"K")

elif number < 1000000 :
    number=number/1000
    print(str(round(number))+"K")

elif number <= 1000000000 :
    number=number/1000000
    print(str(round(number))+"M")

elif number <= 10000000000 :
    number=number/1000000000
    print(str(round(number,1))+"B")

else :
    number=number/1000000000
    print(str(round(number))+"B")


#round(number,2)  เลข2 หมายถึงตำแหน่งทศนิยมด้านหลัง ถ้าไม่ใส่แปลว่าไม่เอาทศนิยม