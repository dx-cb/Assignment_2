from math import sqrt, pi, tan

def y_linear(x,m,c): #to output y of the line y=mx+c
    return m*x+c


def track(n, xy, theta): #task10
    while not(-pi <= theta <= pi): #theta = theta normalised so its -pi <= theta <= pi
        if theta < 0:
            theta += 2*pi
        else:
            theta -= 2*pi
    point_lst = []
    x0=xy[0]
    y0=xy[1]
    m=tan(theta)
    c = y0-m*x0
    xp = (-m*c+sqrt((m*c)**2 - (m**2+1)*(c**2-1)))/(m**2+1) #intersection on the right of the other
    xm = (-m*c-sqrt((m*c)**2 - (m**2+1)*(c**2-1)))/(m**2+1) #left of the other intersection
    if -pi/2 < theta < pi/2: #the direction is pointing to the right, the next x point ,x1, is the xp
        x1 = xp
        y1 = y_linear(x1,m,c) 
    elif pi/2 < theta < pi or -pi < theta < -pi/2: #direction is pointing to the left
        x1 = xm
        y1 = y_linear(x1,m,c)
    elif theta == 0 or theta == pi or theta == -pi:
        y1 = y0
        if theta == 0:
            x1 = sqrt(1-y1**2)
        else:
            x1 = -sqrt(1-y1**2)
    elif theta == pi/2 or theta == -pi/2:
        x1=x0
        if theta == pi/2:
            y1 = sqrt(1-x1**2)
        else:
            y1 = -sqrt(1-x1**2)

    point_lst.append([x1,y1])
    return point_lst