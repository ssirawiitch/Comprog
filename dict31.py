def total(pocket):
    p=0
    for i in pocket.keys():
        p+=int(i)*int(pocket[i])
    return p

def take(pocket, money_in):
    for i in money_in.keys():
        if i in pocket.keys():
            pocket[i]+=money_in[i]
        else:
            pocket[i]=money_in[i]
    return pocket

def pay(pocket, amt):
    hundred=amt//100
    fifty=(amt%100)//50
    ten=(amt%50)//10
    one=amt%10
    if total(pocket)<amt:
        return {}
    
    elif (100 in pocket and hundred>pocket[100]) or (50 in pocket and fifty>pocket[50]) or (10 in pocket and ten>pocket[10]) or (1 in pocket and one>pocket[1]):
        return {}
    
    else:
        p={}
        if 100 in pocket:
            p[100]=hundred
            pocket[100]-=hundred
        if 50 in pocket:
            p[50]=fifty
            pocket[50]-=fifty
        if 10 in pocket:
            p[10]=ten
            pocket[10]-=ten
        if 1 in pocket:
            p[1]=one
            pocket[1]-=one
        return p

exec(input().strip())