from math import pi, sin, cos
from matplotlib import pyplot as plt

# The next five lines are the part of the program which does the real
# work. But don't try to understand them for now.
def plot_function(f, startx, endx, nx,colour):
    deltax = (endx-startx)/(nx-1)
    xlst = [startx + i*deltax for i in range(nx)]
    ylst = [f(x) for x in xlst]
    plt.plot(xlst, ylst, '-+',color=colour)

# The next three lines define the Python version of the mathematical
# function for which the plot will be drawn
def f1(x):
    y = sin(x)**2
    return y
def f2(x):
    y = cos(x)
    return y

# The next line actually causes the plot to be drawn
plot_function(f1, 0, 4*pi, 200,"green")
plot_function(f2, 0, 4*pi, 200,"blue")
plt.show()
