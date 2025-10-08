def read_matrix():
    m = []
    nrows = int(input())
    for k in range(nrows):
        x = input().split()
        r = []
        for e in x:
            r.append( float(e) )
        m.append(r)
    return m

def mult_c(c, A):
    ans=[]
    for i in range(len(A)):
        x=[]
        for j in range(len(A[i])):
            x.append(c*A[i][j])
        ans.append(x)
    return ans

def mult(A, B):
    rA=len(A)
    cA=len(A[0])
    rB=len(B)
    cB=len(B[0])
    C=[[0]*cB for k in range(rA)]  #สร้างmatrix ขึ้นมา
    for i in range(rA):
        for j in range(cB):
            C[i][j]=0
            for k in range(cA):
                C[i][j]+=A[i][k]*B[k][j]
    return C

exec(input().strip())