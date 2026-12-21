from matplotlib import pyplot as plt
#from math import

def d(k): #number of divisors of k AKA numdiv
    numdiv = 0
    for i in range(1,k):
        if k%i == 0:
            numdiv += i
    return numdiv



plt.xlabel("n")
plt.ylabel("divisors of n")

alst = []
for n in range(250):
    alst.append(d(n))
    plt.plot(alst, "+")
    plt.pause(0.01)

#REDO THIS ONE