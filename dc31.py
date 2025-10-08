def gcd(a,b):
    while b != 0:
        a,b = b, a%b
    return a

def is_coprime(a, b, c):
    if gcd(a,b)==1 or gcd(b,c)==1:
        return True
    else:
        return False

def primitive_Pythagorean_triples(max_len):
    triple=[]
    for i in range(1,max_len+1):
        for j in range(1,max_len+1):
            for k in range(1,max_len+1):
                if k**2==j**2+i**2:
                    if k>j and j>i and gcd(i,j)==1 and gcd(j,k) and gcd(i,k):
                        triple.append([k,i,j])
    triple.sort()
    x=[]
    for i in range(len(triple)):
            x.append([triple[i][1],triple[i][2],triple[i][0]])
    
    return x

exec(input().strip())