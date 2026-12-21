from matplotlib import pyplot as plt
from math import sqrt, cos, sin, pi,tan,atan,atan2



def f(x,x0,y0,c):
    return (1-(x0*cos(x)+y0*sin(x)))/sqrt(1-2*(x0*cos(x)+y0*sin(x))+x0**2+y0**2) - ((1-c*sin(x))/sqrt(c**2 + 1 - 2*c*sin(x)))

def findab(x0,y0,c): # returns a and b as [a,b]
    a = -pi-2*pi/1000
    b = -pi
    for i in range(1000): # to find a and b when f(a) is neg and f(b) is pos
        a += 2*pi/1000
        b += 2*pi/1000
        if f(a,x0,y0,c)*f(b,x0,y0,c) < 0:
            return [a,b]
    return "no range found"
        
x0 =0
y0 = -0.5
c = 0.5

ab = findab(x0,y0,c)
a = ab[0]
b = ab[1]
while abs(b-a) > 1e-11:
    m = (a+b)/2
    if f(m,x0,y0,c) * f(a,x0,y0,c) < 0:
        b = m
    else:
       a = m
print(m)    
print(atan2(sin(m)-y0,cos(m)-x0))
