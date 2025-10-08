def missing_digits(t):
    number=["0","1","2","3","4","5","6","7","8","9"]
    x=[]
    y=[]
    for i in range(len(t)):
        if t[i] in number:
            x.append(t[i])
    
    for i in range(len(number)):
        if number[i] not in x:
            y.append(int(number[i]))
    return y 

exec(input())