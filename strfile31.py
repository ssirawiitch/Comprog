DNA=input().strip()
cmd=input().strip()

func=True
o=["A","a","T","t","C","c","G","g"]
for i in DNA:
    if i not in o:
        print("Invalid DNA")
        func=False

y=""
if cmd=="R" and func==True:
    for i in DNA:
        if i=="A"or i=="a":
            y+="T"
        elif i=="T"or i=="t":
            y+="A"
        elif i=="C"or i=="c":
            y+="G"
        elif i=="G"or i=="g":
            y+="C"
    #reverse string python โดยการใช้ [::-1]
    print(y[::-1])

if cmd=="F" and func==True:
    suma,sumt,sumc,sumg=0,0,0,0
    for i in DNA:
        if i=="A"or i=="a":
            suma+=1
        elif i=="T"or i=="t":
            sumt+=1
        elif i=="C"or i=="c":
            sumc+=1
        elif i=="G"or i=="g":
            sumg+=1
    print("A"+"="+str(suma)+","+" "+"T"+"="+str(sumt)+","+" "+"G"+"="+str(sumg)+","+" "+"C"+"="+str(sumc)+" ")

if cmd=="D" and func==True:
    DNA=DNA.upper()
    sum=0
    z=input().strip()
    z=z.upper()  #upper เปลี่ยนเป็นตัวใหญ่ lower เปลี่ยนเป็นตัวเล็ก
    for i in range(0,len(DNA)):
        if DNA[i:i+2]==z:
            sum+=1
    print(sum)