a=input()
b=input()
c=input()

a=float(a)
b=float(b)
c=float(c)

x=((-b)-((b**2-4*a*c)**(1/2)))/(2*a)
y=((-b)+((b**2-4*a*c)**(1/2)))/(2*a)

print(round(x,3),round(y,3))
