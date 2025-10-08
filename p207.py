score={"R":1,"Y":2,"G":3,"W":4,"B":5,"P":6,"K":7}
sum1=0
sum2=0
x=[]
while True:
    point=input()
    if point[1]=="K":
        x.append(point)
        break
    x.append(point)
for i in x:
    if i[0]=="1":
        if i[1]=="X":
            sum1+=0
        elif i[1]=="R":
            sum1+=1
            if i[2]=="X":
                sum1+=0
            else:
                sum1+=score[i[2]]
        else:
            sum1+=score[i[1]]
    elif i[0]=="2":
        if i[1]=="X":
            sum2+=0
        elif i[1]=="R":
            sum2+=1
            if i[2]=="X":
                sum2+=0
            else:
                sum2+=score[i[2]]
        else:
            sum2+=score[i[1]]
print(sum1,sum2)
if sum1==sum2:
    print("Tie")
if sum1>sum2:
    print("Player 1 wins")
if sum1<sum2:
    print("Player 2 wins")
