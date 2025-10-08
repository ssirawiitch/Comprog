def moss(pattern,text):
    morse = ''
    for e in text :
        j = pattern.find('[' + e + ']')
        j += 3
        k = pattern.find('[',j)
        morse += pattern[j:k] + ' '
    print(morse.strip())

filename = input().strip()
fn = open(filename,"r")
fr=fn.readlines()
code = fr[0][:3] 
pattern = fr[1][:-1]
if code =="T2M" :  #เป็นแบบ แปลงข้อความเป็นรหัสมอส
    x=fr[2:]
    for i in x:
        func=True
        if i==x[-1]:
            text=i
            for j in text:
                if j not in pattern:
                    print("Invalid : "+str(text))
                    func=False
            if func==True:
                moss(pattern,text)
        else:
            text=i[:-1]
            for j in text:
                if j not in pattern:
                    print("Invalid : "+str(text))
                    func=False
            if func==True:
                moss(pattern,text)
#  print('***') # เดี๋ยวค่อยมาแก ้ไขในขั้นตอนถัดไป 
elif code =="M2T" :
    text_ans=[]
    for morsel in fn:
        morse=morsel.strip().split()
        text=""
        check=True
        for e in morsel:
            j=pattern.find("]"+e+"[")
            if j ==-1:
                check=False
            text+=pattern[j-1]
        if check:
            text_ans.append(text)
        else:
            text_ans.append("Invalid :"+morsel.strip())
    for i in text_ans:
        print(i)
        
#  print('***') # เดี๋ยวค่อยมาแก ้ไขในขั้นตอนถัดไป
else :
    print("Invalid code")
fn.close()
