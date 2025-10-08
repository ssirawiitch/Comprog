def distance1(x1, y1, x2, y2):
    return ((x1-x2)**2+(y1-y2)**2)**0.5

def distance2(p1, p2):
    x1,x2=p1[0],p2[0]
    y1,y2=p1[1],p2[1]
    return ((x1-x2)**2+(y1-y2)**2)**0.5

def distance3(c1, c2):
    x1,x2=c1[0],c2[0]
    y1,y2=c1[1],c2[1]
    b=((x1-x2)**2+(y1-y2)**2)**0.5
    a=True
    if c1[2]+c2[2]<b:
        a=False
    return b,a

def perimeter(points):
    m=len(points)-1
    sum=0
    for i in range(len(points)-1):
        sum+=distance2(points[i],points[i+1])
    return sum+distance2(points[0],points[m])

exec(input().strip())