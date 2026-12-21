from math import e
from matplotlib import pyplot as plt

def plot_function(f, startx, endx, nx,colour):
    deltax = (endx-startx)/(nx-1)
    xlst = [startx + i*deltax for i in range(nx)]
    ylst = [f(x) for x in xlst]
    plt.plot(xlst, ylst, '-+',color=colour)

def f1(x):
    return e**(-x)

def f2(x):
    return x**10

def f3(x):
    return e**(-x) - 1/2

#plot_function(f1,0,5,200,"black")
#plot_function(f2,0,1,2000,"black")
#plt.loglog()

plt.axhline(0)

plot_function(f3,0,1,100,"black")

plt.show()
