def grid(a,b,npts):
    alst = []
    delta = (b-a)/(npts-1)
    for i in range(npts):
        alst.append(a+delta*i)
    return alst
print(grid(-1,1,5))