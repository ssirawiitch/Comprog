def make_int_list(x):
    y=[]
    for e in x.split():
        y.append(int(e))
    return y
#ผิดตรงสมมติเป็นเลข2หลักจะทำไม่ได้***

def is_odd(e):
    a=False
    if e%2!=0:
        a=True
    return a

def odd_list(alist):
    p=[]
    for i in range(len(alist)):
        if alist[i]%2 !=0:
            p.append(alist[i])
    return p

def sum_square(alist):
    sum=0
    for i in range(len(alist)):
        sum+=(alist[i]**2)
    return sum

exec(input().strip())