bd, bm, by, d, m, y = [int(e) for e in input().split()]
sumday=0
totalday=0
totalday2=0
have29=False
import math

if y-by==0:
    sumday=0
elif y-by==1:
    sumday=0
else:
    for i in range(by+1,y):
        if (i-543)%4==0:
            if i%100==0:
                if i%400==0:
                    sumday+=366
            else:
                sumday+=366
        else:
            sumday+=365

#เปลี่ยนเป็นจำนวนวันให้หมดก่อนจะได้คิดง่ายๆ   365+365+366

for i in range(bm+1,13):
    if 1==i:
        totalday+=31
    elif 2==i:
        if (by-543)%4==0:
            if by%100==0:
                if by%400==0:
                    totalday+=29
            else:
                totalday+=29
        else:
            totalday+=28
    elif 3==i:
        totalday+=31
    elif 4==i:
        totalday+=30
    elif 5==i:
        totalday+=31
    elif 6==i:
        totalday+=30
    elif 7==i:
        totalday+=31
    elif 8==i:
        totalday+=31
    elif 9==i:
        totalday+=30
    elif 10==i:
        totalday+=31
    elif 11==i:
        totalday+=30
    elif 12==i:
        totalday+=31

for i in range(1,m):
    if 1==i:
        totalday2+=31
    elif 2==i:
        if (y-543)%4==0:
            if y%100==0:
                if y%400==0:
                    totalday2+=29
                else:
                    totalday2+=28
            else:
                totalday2+=29
        else:
            totalday2+=28
    elif 3==i:
        totalday2+=31
    elif 4==i:
        totalday2+=30
    elif 5==i:
        totalday2+=31
    elif 6==i:
        totalday2+=30
    elif 7==i:
        totalday2+=31
    elif 8==i:
        totalday2+=31
    elif 9==i:
        totalday2+=30
    elif 10==i:
        totalday2+=31
    elif 11==i:
        totalday2+=30
    elif 12==i:
        totalday2+=31

for i in range(1,13):
    if bm==i:
        if bm==1 or bm==3 or bm==5 or bm==7 or bm==8 or bm==10 or bm==12:
           totalday+=(31-bd+1)
        elif bm==4 or bm==6 or bm==9 or bm==11:
            totalday+=(30-bd+1)
        elif bm==2:
            if (y-543)%4==0:
                if y%100==0:
                    if y%400==0:
                        totalday2+=(29-bd+1)
                    else:
                        totalday2+=(28-bd+1)
                else:
                    totalday2+=(29-bd+1)
            else:
                totalday2+=(28-bd+1)

    elif m==i:
        totalday2+=(d-1)

sumday2=365*(y-by-1)
day=sumday2+totalday+totalday2

physical=math.sin(2*math.pi*day/23)
emotional=math.sin(2*math.pi*day/28)
intellectual=math.sin(2*math.pi*day/33)
print(day,round(physical,2),round(emotional,2),round(intellectual,2))

