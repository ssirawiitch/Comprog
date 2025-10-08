def is_odd(n):
    if n%2==0:
        return False
    else:
        return True
 
def has_odds(x):
    p=False
    for i in x:
        if is_odd(i)==True:
            p=True
    return p
 
def all_odds(x):
    p=True
    for i in x:
        if is_odd(i)==False:
            p=False
    return p
 
def no_odds(x):
    p=True
    for i in x:
        if is_odd(i)==True:
            p=False
    return p

def get_odds(x):
    ans=[]
    for i in x:
        if is_odd(i)==True:
            ans.append(i)
    return ans
 
def zip_odds(a, b):
    x=get_odds(a)
    y=get_odds(b)
    ans=[]
    if len(x)>len(y):
        j=0
        if len(y)==0:
            for i in range(len(x)):
                ans.append(x[i])
        else:
            for i in range(len(y)):
                ans.append(x[i])
                ans.append(y[i])
                j+=1
                if j==len(y):
                    for i in range(len(x)-len(y)):
                        ans.append(x[len(y)+i])
    elif len(y)>len(x):
        j=0
        if len(x)==0:
            for i in range(len(y)):
                ans.append(y[i])
        else:
            for i in range(len(x)):
                ans.append(x[i])
                ans.append(y[i])
                j+=1
                if j==len(x):
                    for i in range(len(y)-len(x)):
                        ans.append(y[len(x)+i])
    else:
        for i in range(len(x)):
            ans.append(x[i])
            ans.append(y[i])
    return ans
 
exec(input().strip())