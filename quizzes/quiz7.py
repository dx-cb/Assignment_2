from math import e
def nfish(gen,d):
    M = [2.0]
    for i in range(gen):
        nextM = M[i]*e**(0.15*(1-(M[i]/550))+d[i])  
        M.append(nextM)
    return M

print(nfish(4,[3.0,2.0,1.0,2.0,2.5]))