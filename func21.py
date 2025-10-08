def marking(answer, solution):
    score = 0
    for i in range(len(answer)):
        if answer[i] == solution[i]:
            score += 1
    return score

def grading(score):
    g = [[80,"A"], [70,"B"], [60,"C"], [50,"D"]]
    for a,b in g:
        if score >= a:
            return b
    return "F"
answer=input()
n=int(input())
a=[]
for i in range(n):
    x=input().split()
    solution=x[1]
    o=marking(answer,solution)/len(answer)*100
    a.append([o,x[0],grading(o)])
a.sort(reverse=True)
#[[100, '4444', 'A'], [80, '5555', 'A'], [80, '2222', 'A'], [60, '3333', 'C'], [20, '0011', 'F']]
for i in range(len(a)):
    print(a[i][1]+" ",str(float(a[i][0]))+" "+a[i][2])