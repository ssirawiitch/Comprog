number={"A":1,"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"T":10,"J":11,"Q":12,"K":13}
sym={"C":1,"D":2,"H":3,"S":4}
x=input()
ans=""
for i in range(0,len(x)-2,2):
    if number[x[i][0]]>number[x[i+2][0]]:
        ans=ans+"+"+str(number[x[i][0]]-number[x[i+2][0]])
    elif number[x[i][0]]<number[x[i+2][0]]:
        ans+=str(number[x[i][0]]-number[x[i+2][0]])
    else:
        if sym[x[i+1]]>sym[x[i+3]]:
            ans=ans+"+"+str(sym[x[i+1]]-sym[x[i+3]])
        elif sym[x[i+1]]<sym[x[i+3]]:
            ans+=str(sym[x[i+1]]-sym[x[i+3]])
        else:
            ans+="0"
print(ans)