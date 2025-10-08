def row_number(t, e):
    for i in range(len(t)):
        for j in range(len(t[i])):
            if t[i][j]==e:
                return i

def flatten(t):
    ans=[]
    for i in range(len(t)):
        for j in range(len(t[i])):
            if t[i][j] !=0:
                ans.append(t[i][j])
    return ans

def inversions(x):
    count=0 
    for i in range(len(x)):
        for j in range(i+1,len(x)):
            if x[i]>x[j]:
                count+=1
    return count

def solvable(t):
    if len(t)%2==0:
        if inversions(flatten(t))%2==0:
            if row_number(t,0)%2!=0:
                return True
            return False
        else:
            if row_number(t,0)%2==0:
                return True
            return False
    else:
        if inversions(flatten(t))%2==0:
            return True
        return False
 
exec(input().strip()) # do not remove this line