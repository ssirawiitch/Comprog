import math

x=(math.pi-(10*9*8*7*6*5*4*3*2)/(8**8)+(math.log(9.7,math.e))**(7/(71**(1/2))-math.sin(math.radians(40))))/(1.2**(2.3**(1/3)))

print(round(x,6))

m=1
while x<=10 and x>=1:
    m*=x
    x+=1

print(m)
