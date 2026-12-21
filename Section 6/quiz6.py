from math import sin, cos, pi
from matplotlib import pyplot as plt

def plot_function(f, startx, endx, nx,colour):
    deltax = (endx-startx)/(nx-1)
    xlst = [startx + i*deltax for i in range(nx)]
    ylst = [f(x) for x in xlst]
    plt.plot(xlst, ylst, '-+',color=colour)

def f1(x):
    return sin(x)*cos(9*x)

plot_function(f1,-pi/2,2*pi,200,"black")

plt.show()