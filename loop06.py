x=int(input())

high = x
base = 2*x-1

i=1
while i <= high:

    if  x==2:

        if i ==1:
            print("."*(high-1)+"*")

        elif i==high :
            print("*"*base)

    else:

        if i ==1:
            print("."*(high-1)+"*")

        elif i==high :
            print("*"*base)

        else:
            print("."*(high-i)+"*"+"."*(2*(i-2)+1)+"*")

    i+=1