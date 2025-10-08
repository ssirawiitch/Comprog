def peaks(x):
    y=len(x)
    a=[]
    for i in range(1,y-1):
        if x[i]>x[i-1] and x[i]>x[i+1]:
            a.append(i)
    return a

exec(input())