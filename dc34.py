def pattern1(nrows, ncols):
    ans=[]
    for i in range(nrows):
        ans.append([0]*ncols)
    m=1
    for e in range(len(ans)):
        for k in range(len(ans[e])):
            ans[e][k]=m
            m+=1
    return ans
    
def pattern2(nrows, ncols):
    ans=[]
    for i in range(nrows):
        ans.append([0]*ncols)
    o=1
    while o<=nrows*ncols:
        for e in range(len(ans[0])):
            for k in range(len(ans)):
                ans[k][e]=o
                o+=1
    return ans

def pattern3( N ): # N  0
    sum=N*(N+1)//2
    ans=[]
    for i in range(N):
        ans.append([0]*N)
    m=1
    while m<=sum:
        for e in range(len(ans)):
            for k in range(e,len(ans[e])):
                ans[e][k]=m
                m+=1
    return ans

def pattern4( N ): # N  0
    ans=[[0]*N for i in range(N)]
    i=1
    for c in range(N):
        for k in range(c,-1,-1):
            ans[k][c]=i
            i+=1
    return ans

def pattern5( N ): # N  0
    ans=[]
    for i in range(N):
        ans.append([0]*N)
    m=1
    while m<=N:
        for j in range(N):
            ans[j][j]=m
            m+=1
    for e in range(len(ans)):
        p=N
        for k in range(len(ans[e])-1):
            if ans[e][k]!=0 :
                ans[e][k+1]=ans[e][k]+p
                p-=1
    return ans

def pattern6( N ): # N  0
    ans=[[0]*N for i in range(N)]
    m=1
    for d in range(N):
        if d%2==0:
            for r in range(0,N-d):
                c=r+d
                ans[r][c]=m
                m+=1
        else:
            for r in range(N-d-1,-1,-1):
                c=r+d
                ans[r][c]=m
                m+=1
    return ans

exec(input().strip()) 