day=int(input())
month=int(input())
year=int(input())

mo=[31,28,31,30,31,30,31,31,30,31,30,31]

year-=543
if year %4!=0:
    mo[1]=28

elif year %100 !=0:
    mo[1]=29

elif year %400 ==0:
    mo[1]=29

days=0

for i in range(month-1) :
    day+=mo[i]

days = days+day
print(days)
