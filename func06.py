def is_prime(n):
 # ทดสอบว่า n เป็นจ านวนเฉพาะหรือไม่
    if n <= 1:
        return False
    for k in range(2,int(n**0.5)+1):
        if n%k == 0:
            return False
    return True

def next_prime(N):
    i=0
    while True:
        if i>N:
            if is_prime(i) ==True:
                return i
                break
            else:
                i+=1
                continue
        else:
            i+=1

def next_twin_prime(N):
    a=next_prime(N)
    while True:
        if next_prime(a)-a==2:
            return a,next_prime(a)
            break
        else:
            a=next_prime(a)

exec(input().strip())