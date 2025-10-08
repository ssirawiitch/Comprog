import math
w=input()
h=input()

w=float(w)
h=float(h)

mos=((w*h)**(1/2))/60
hay=0.024265*(w**(0.5378))*(h**(0.3964))
boy=0.0333*(w**(0.6157-(0.0188*math.log10(w))))*(h**0.3)

print(mos)
print(hay)
print(boy)