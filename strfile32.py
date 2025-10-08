def no_lowercase(t): # return True if no lowercase, otherwise return False
    alphabet="abcdefghijklmnopqrstuvwxyz"
    suml=0
    for i in t:
        if i in alphabet:
            suml+=1
    if suml==0:
        return False
def no_uppercase(t):
    alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    sumu=0
    for i in t:
        if i in alphabet:
            sumu+=1
    if sumu==0:
        return False
def no_number(t):
    number="0123456789"
    sumn=0
    for i in t:
        if i in number:
            sumn+=1
    if sumn==0:
        return False
def no_symbol(t):
    special="!@#$%^&*()_+-=:;.,<>?/"
    sums=0
    for i in t:
        if i in special:
            sums+=1
    if sums==0:
        return False
def character_repetition(t):
    for i in range(0,len(t)-3):
        if t[i]==t[i+1]==t[i+2]==t[i+3]:
            return False
def number_sequence(t):
    x=["0987"]
    number="0123456789"
    for i in range(6):
        x.append(number[i]+number[i+1]+number[i+2]+number[i+3])
    y=["0987"]
    for i in range(6):
        y.append(number[i+3]+number[i+2]+number[i+1]+number[i])
    for i in range(0,len(t)-3):
        if t[i]+t[i+1]+t[i+2]+t[i+3] in x or t[i]+t[i+1]+t[i+2]+t[i+3] in y:
            return False
def letter_sequence(t):
    alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    x=[]
    for i in range(23):
        x.append(alphabet[i]+alphabet[i+1]+alphabet[i+2]+alphabet[i+3])
    y=[]
    for i in range(23):
        y.append(alphabet[i+3]+alphabet[i+2]+alphabet[i+1]+alphabet[i])
    for i in range(0,len(t)-3):
        j=t[i]+t[i+1]+t[i+2]+t[i+3]
        if j.upper() in x or j.upper() in y:
            return False
def keyboard_pattern(t):
    r1,r2,r3=[],[],[]
    r11,r21,r31=[],[],[]
    row1="!@#$%^&*()_+"
    row2="QWERTYUIOP"
    row3="ASDFGHJKL"
    row4="ZXCVBNM"
    for i in range(8):
        r1.append(row1[i]+row1[i+1]+row1[i+2]+row1[i+3])
        r11.append(row1[i+3]+row1[i+2]+row1[i+1]+row1[i])
    for i in range(7):
        r2.append(row2[i]+row2[i+1]+row2[i+2]+row2[i+3])
        r21.append(row2[i+3]+row2[i+2]+row2[i+1]+row2[i])
    for i in range(6):
        r3.append(row3[i]+row3[i+1]+row3[i+2]+row3[i+3])
        r31.append(row3[i+3]+row3[i+2]+row3[i+1]+row3[i])
    for i in range(4):
        r3.append(row4[i]+row4[i+1]+row4[i+2]+row4[i+3])
        r31.append(row4[i+3]+row4[i+2]+row4[i+1]+row4[i])
    for i in range(0,len(t)-3):
        j=t[i]+t[i+1]+t[i+2]+t[i+3]
        if j.upper() in r1 or j.upper() in r11 or j.upper() in r2 or j.upper() in r21 or j.upper() in r3 or j.upper() in r31:
            return False     
passw = input().strip()
errors = []
if len(passw) < 8:
    errors.append("Less than 8 characters")
if no_lowercase(passw)==False: 
    errors.append("No lowercase letters")
if no_uppercase(passw)==False:
    errors.append("No uppercase letters")
if no_number(passw)==False:
    errors.append("No numbers")
if no_symbol(passw)==False:
    errors.append("No symbols")
if character_repetition(passw)==False:
    errors.append("Character repetition")
if number_sequence(passw)==False:
    errors.append("Number sequence")
if letter_sequence(passw)==False:
    errors.append("Letter sequence")
if keyboard_pattern(passw)==False:
    errors.append("Keyboard pattern")

if len(errors) == 0:
    print("OK")
else:
    for i in range(len(errors)):
        print(errors[i])

