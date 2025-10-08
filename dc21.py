def factor(N):
    ans=[]
    i=2
    count=0
    while i <= N:
        while N%i == 0:
            N=N//i
            count+=1
        if count!=0:
            ans.append([i,count])
        count=0
        i+=1
    return ans

exec(input().strip())