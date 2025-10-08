import numpy as np
def toCelsius( f ): 
    return (f-32)/9*5
 
def BMI( wh ):
    w=wh[:,0]
    h=wh[:,1]
    return w/(h/100)**2
 
def distanceTo( p, Points ):
    Points-=p
    x=Points[:,0]
    y=Points[:,1]
    return (x**2+y**2)**0.5

exec(input().strip())