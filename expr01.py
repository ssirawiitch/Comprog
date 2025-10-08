n=int(input())

import math
#y=((2*math.pi)**(1/2))*(n**(n+(1/2)))*(math.e**(-n+(1/(12*n+1))))
#z=((2*math.pi)**(1/2))*(n**(n+(1/2)))*(math.e**(-n+(1/(12*n))))

y=((2*math.pi)**(1/2))*(n**(n+(1/2)))*(math.e**(-n+(1/(12*n+1))))
z=((2*math.pi)**(1/2))*(n**(n+(1/2)))*(math.e**(-n+(1/(12*n))))

print(y)
print(z)