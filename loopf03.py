def grade_mcq(sol, ans):
    x=sol
    y=ans
    if len(x)!=len(y):
        return -1
    else :
        i=1
        sum=0
        while i<= len(sol) :
            if sol[i-1]==ans[i-1] :
                sum+=1
            else :
                sum+=0
            i+=1
    return sum

exec(input())