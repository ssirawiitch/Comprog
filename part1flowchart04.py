x=""
for i in range(3):
    x=x+input().strip()

if len(x)!=9:
    print("ERROR")
else:
    win = "-"
    i = 0
    while i <3:
        if x[3*i+1]==x[3*i+2]:
            win=7
        else:
            if x[i+1]==x[i+4]==x[i+7]:
                win=7
            else:
                i+=1

    if win==7 or i>=3:
        win = "-"
        
