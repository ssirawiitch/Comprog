times=int(input())
player1win=0
player2win=0
tie=0
i=0
a=0

while True:
    if i==3*times:
        a+=1
        break
    elif times==player1win or times==player2win:
        break
    x=input().split()

    if x[0]=="S":
        if x[1]=="P":
            player1win+=1
        elif x[1]=="R":
            player2win+=1
    elif x[0]=="R":
        if x[1]=="P":
            player2win+=1
        elif x[1]=="S":
            player1win+=1
    elif x[0]=="P":
        if x[1]=="S":
            player2win+=1
        elif x[1]=="R":
            player1win+=1
    i+=1

print(player1win,player2win)

if player1win>player2win and a==0:
    print("Player 1 wins")
elif player2win>player1win and a==0:
    print("Player 2 wins")
elif player1win==player2win and a==0:
    print("Tie")
elif a!=0:
    print("Tie")