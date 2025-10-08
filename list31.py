card = input().split()
x=input()

i=1
while i <= len(x) :
    if x[i-1]=="C":
        n=len(card)
        card=card[n//2:]+card[:n//2]   #ต้องใช้เป็น // เท่านั้นห้ามใช้เป็น / เพราะ/ แล้วจะได้ float not int*


    elif x[i-1]=="S" :
        n=len(card)
        shuffle=['']*n   #*n คือ list ที่มีจำนวนสมาชิก =n
        shuffle[::2]=card[:n//2]
        shuffle[1::2]=card[n//2:]
        card = shuffle
      
    i+=1

print(" ".join(card))