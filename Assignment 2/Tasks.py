from matplotlib import pyplot as plt
from math import sqrt, cos, sin, pi,tan,atan,atan2

#helper functions

def y_linear(x,m,c): #to output y of the line y=mx+c
    return m*x+c

def size(vector): #to output the magnitude of a 2d vector where it is in the form vector = [x,y]
    return sqrt(vector[0]**2 + vector[1]**2)

def crossproduct(v1,v2): #cross product of 2d vectors
    a=v1[0]
    b=v1[1]
    c=v2[0]
    d=v2[1]
    return a*d-c*b #returns v1 x v2

def R(unit_u,unit_v,P): # caluated the crossproduct for which we need to equal 0 for a value of phi
    unit_u_plus_v = [unit_u[0]+unit_v[0],unit_u[1]+unit_v[1]]
    return crossproduct(unit_u_plus_v,P)

def bisect(a,b,xy,c):
    eps = 1e-11
    ga = g(a,xy,c)
    while abs(a-b) > eps:
        m = (a+b)/2
        gm = g(m,xy,c)
        if ga*gm <= 0:
            b = m
        else:
            a=m
            ga=gm
    return m

def ellipsebisect(r,s,xy,c,n,m,a,b):
    eps = 1e-11
    er = e(r,xy,c,n,m,a,b) #er is the e function but starting by inputting r
    while abs(r-s) > eps:
        mid = (r+s)/2
        em = e(mid,xy,c,n,m,a,b)
        if er*em <= 0:
            s = mid
        else:
            r = mid
            er=em
    return mid


def findfirstinterval(xy,c): #find an a and b where g(a) and g(b) has different signs where phi ranges from 0 to pi, returns [a,b]
    times = 2000
    a = -pi-2*pi/times
    b = -pi
    for i in range(times): # to find a and b when f(a) is neg and f(b) is pos
        a += 2*pi/times
        b += 2*pi/times
        if g(a,xy,c)*g(b,xy,c) <= 0: #we want this pair of a and b
            return [a,b] 

  


def findeveryinterval(xy,c):
    ablst = []
    times = 2000
    a = -pi-2*pi/times
    b = -pi
    for i in range(times): # to find a and b when f(a) is neg and f(b) is pos
        a += 2*pi/times
        b += 2*pi/times
        if g(a,xy,c)*g(b,xy,c) <= 0:
            ablst.append([a,b])
    return ablst

def g(phi,xy,c): #how far the bounce is from hitting c kinda so we want to output 0
    A = xy
    P = [cos(phi),sin(phi)]
    B = [0,c]

    u = [P[0]-A[0],P[1]-A[1]]
    unit_u = [(P[0]-A[0])/size(u),(P[1]-A[1])/size(u)]
    v = [P[0]-B[0],P[1]-B[1]]
    unit_v = [(P[0]-B[0])/size(v),(P[1]-B[1])/size(v)]
    return R(unit_u,unit_v,P)

def ellipse(x,y,a,b,n,m): #returns the output of the lhs of the ellipse equation
    return ((x-n)/a)**2 + ((y-m)/b)**2

def normalvector(t,a,b): #the normal vector at P
    return [b*cos(t),a*sin(t)]

def e(t,xy,c,n,m,a,b): #checks the equation to see if the bounce is correct kinda - outputs 0 if correct
    A = xy #starting point
    P = [n + a*cos(t),m + b*sin(t)] #point on the ellipse
    B = [0,c] #end point

    u = [P[0]-A[0],P[1]-A[1]]
    unit_u = [(P[0]-A[0])/size(u),(P[1]-A[1])/size(u)]
    v = [P[0]-B[0],P[1]-B[1]]
    unit_v = [(P[0]-B[0])/size(v),(P[1]-B[1])/size(v)]
    return R(unit_u,unit_v,normalvector(t,a,b))

def ellipsefindfirstinterval(xy,c,n,m,a,b):
    times = 2000
    r = -pi-2*pi/times
    s = -pi
    for i in range(times): # to find a and b when f(a) is neg and f(b) is pos
        r += 2*pi/times
        s += 2*pi/times
        if e(r,xy,c,n,m,a,b)*e(s,xy,c,n,m,a,b) <= 0: #we want this pair of a and b
            return [r,s]   



#start of the tasks




def draw_line(m,c,x0,ell): #task 1
    #find (x,y) which is the end point 
    x = x0 + ell/(sqrt(1+m**2)) #since horizontally the point shifts by x-x0 so vertically shifts by m(x-x0) since y is a line
    y = m*x+c #since y is a line with that equation
    plt.plot([x0,x],[m*x0+c,y]) #first coord is (x0,y0) where y0 is just using equation of the line y and subbing in x= x0

def draw_unit_circle(thecolour): #task 2
    vals_of_theta = [i*2*pi/499 for i in range(500)] #get a list of equally spaced out values of theta between 0and 2pi
    xlst = [cos(theta) for theta in vals_of_theta] #sub into cos and sin since y=sin(theta) and x=cos(theta)
    ylst = [sin(theta) for theta in vals_of_theta]
    plt.plot(xlst,ylst,color=thecolour)
    
def draw_circle(circ, thecolour): #task 3, circ = [[X,Y],r]
    vals_of_theta = [i*2*pi/499 for i in range(500)] #same idea as task 2
    xlst = [circ[0][0] + circ[1]*cos(theta) for theta in vals_of_theta] #sub into r*cos and r*sin then translate by (X,Y) as a column vector
    ylst = [circ[0][1] + circ[1]*sin(theta) for theta in vals_of_theta] #r is circ[1] and X,Y respectively are circ[0][0,1]
    plt.plot(xlst,ylst,color=thecolour)

def show_six_circles_example(): #task 4
    for j in range(6):
        circ = [[cos(j*pi/3),sin(j*pi/3)], 1/2]
        draw_circle(circ,"black")

def draw_ellipse(n,m,a,b): #task 5
    vals_of_theta = [i*2*pi/499 for i in range(500)]
    xlst = [n + a*cos(theta) for theta in vals_of_theta]
    ylst = [m + b*sin(theta) for theta in vals_of_theta] #same idea as task 3 but instead of r being the scalar, a and b seperately scale x and y
    plt.plot(xlst,ylst)

def draw_tangent(circ, xy, d): #task 6

    #define some variable so this function can be understood easier
    x1=xy[0]
    y1=xy[1]
    X=circ[0][0]
    Y=circ[0][1]
    r=circ[1]
    epsilon = 1e-11

    #check if (x,y) lies on circle
    if abs((x1-X)**2 + (y1-Y)**2 - r**2) < epsilon: #(x,y) lies on circle if (X-x)^2 + (Y-y)^2 is approx r^2 since they might be floats
        if abs(y1-Y) < epsilon: #if y1 = Y then you cant divide by Y-y1, it also means the tangent is a vertical line at  
            plt.plot([x1,x1],[y1-d/2,y1+d/2])  #draw vertical line from coord (x1,y1-d/2) to (x1,y1+d/2)   
            return 
        m = (x1-X)/(Y-y1) #gradient of the tangent line
        c = y1-m*x1 #finding the y-int from rearranging y-y1=m(x-x1)
        x0 = x1-d/(2*sqrt(m**2+1)) #from using pythag of a triangle with sides x1-x0, m(x1-x0) and d/2 since its a line from the starting coord to the given point on the circle  
        draw_line(m,c,x0,d)
    else: #(x,y) is not on circle
        return False

def show_tangent_example(): #task 7
    circ1 = [[-1,3],2] #radius 2 and centre (-1,3)
    draw_circle(circ1,"purple")
    draw_tangent(circ1,[0.2,4.6],4)

def xcircles_and_radicalaxis(r, R, c):#task 8
    eps = 1e-11 #epsilon
    draw_circle([[0,0],r],"black")
    draw_circle([[c,0],R],"blue")

    if c == 0: #The circles are concentric  
        return #plot the circles and nothing else

    x = (c**2 + r**2 - R**2)/(2*c) #from subbing in x^2 +y^2 = r^2 into the other circle equation

    if r**2 - eps > x**2 : #this means that r^2 -x^2 >0 so y^2 is equal to something >0 so there are 2 solutions hence 2 different coords
        y1 = sqrt(r**2-x**2)
        y2 = -y1
        plt.plot([x,x],[y1,y2],color="red") #vertical line so same x value
    else:   #this means r^2 - x^2 <= 0 so either the circles dont touch or touch at one point, both of which no radical axis exists
        return  #plot the circles and nothing else
        
def gencircles_and_radicalaxis(circ1, circ2): #task9
    draw_circle(circ1,"purple")
    draw_circle(circ2,"purple")

    eps = 1e-11 # epsilon
    X1 = circ1[0][0]
    Y1 = circ1[0][1] # centre of circ1 is (X1,Y1)
    X2 = circ2[0][0] 
    Y2 = circ2[0][1] # centre of circ2 is (X2,Y2)   
    R1 = circ1[1]
    R2 = circ2[1]
    c = sqrt((X2-X1)**2+(Y2-Y1)**2) #distance from their centres
    if c == 0: #The circles are concentric  
        return #plot the circles and nothing else
    x = (R1**2 + c**2 - R2**2)/(2*c) #assuming we shift the plane by column vector -(X1,Y1) and then rotate by t radians clockwise so that both centres are on the x axis and c1 centre is on origin
    if R1**2 - eps <= x**2: #either no contact or contact at one point so no radial axis
        return
    #otherwise they meet at 2 seperate coords so we need to undo the rotation then translation
    cos_t = (X2-X1)/c
    sin_t = (Y2-Y1)/c #from trig with their centres
    #under transformation these are coords of where the circles meet: (x,y) and (x,-y)
    y = sqrt(R1**2 - x**2)
    xlst = [x,x]
    ylst = [y,-y]
    #to undo translation, rotate by t radians and add (X1,Y1) to (x,y) and (x,-y)
    xlst[0] = X1 + x*cos_t-y*sin_t
    ylst[0] = Y1 + x*sin_t + y*cos_t

    xlst[1] = X1 + x*cos_t-(-y)*sin_t
    ylst[1] = Y1 + x*sin_t+(-y)*cos_t
    #now plot the radial axis
    plt.plot(xlst,ylst,color="red")

def track(n, xy, theta): #task10
    if n == 0:
        return []
    
    point_lst = []

    x0=xy[0]
    y0=xy[1]
    
    b = 2*(y0*sin(theta)+x0*cos(theta))
    c = y0**2 + x0**2 -1
    L = (-b + sqrt(b**2 - 4*c))/2 #a is 1
    
    nexty = y0 + L*sin(theta)
    nextx = x0 + L*cos(theta)
    
    point_lst.append([nextx,nexty]) #first coord is found
    
    nextangle = pi - theta + 2*atan2(nexty,nextx) #angle it rebounds at
    
    for i in range(n-1): #might need to change the range input
        #first find L then use that to find the next (x,y) and then use that to find phi and then 
        initialx = nextx
        initialy = nexty
        theta = nextangle
        b = 2*(initialy*sin(theta)+initialx*cos(theta))
        L = -b #since every coord is on the circle now, so c = 0 so L^2 +bL = 0 and L = 0 is the current coord so L = -b
        nexty = initialy + L*sin(theta)
        nextx = initialx + L*cos(theta)
        point_lst.append([nextx,nexty])
        nextangle = pi - theta + 2*atan2(nexty,nextx)
 
    return point_lst

def show_track(n, ab, theta): #task 11
    draw_unit_circle("black")
    xypoints = [ab] + track(n,ab,theta) #in the form [[x0,y0],[x1,y1],[x2,y2]...] size n+1


    for i in range(n): 
        if n > 1:
            fraction = i/(n-1)
        else:
            fraction = 0
        
        plt.plot([xypoints[i][0],xypoints[i+1][0]],[xypoints[i][1],xypoints[i+1][1]],color=((0,fraction,1))) # start of with rgb(0,0,1) which is blue and then at the end the colour changes slowly to (0,1,1) which is cyan to show direction

#challenges

def theta(xy,c): #task 12
    a = findfirstinterval(xy,c)[0]
    b = findfirstinterval(xy,c)[1]
    phi = bisect(a,b,xy,c) #phi is the angle at which the normal makes with the x axis counter clockwise
    theta = atan2(sin(phi) - xy[1], cos(phi) - xy[0])    #what the question actually wants 
    return theta
    

def thetamin(xy,c): #task 13
    #when you scan for [a,b] keep going until you get all of them and then calc the shortest length should be fun, and then return the
    ablst = findeveryinterval(xy,c)
    x0=xy[0]
    y0=xy[1]
    smallestlength = 999999999999
    besttheta = 0
    for ab in ablst:
        a = ab[0]
        b = ab[1]
        phi = bisect(a,b,xy,c) #for this value of phi, total length is |AP| + |PB|
        theta = atan2(sin(phi)-y0, cos(phi)-x0) #what we are trying to actually find out
        AP = size([cos(phi)-x0,sin(phi)-y0]) #|AP|
        PB = size([cos(phi),sin(phi)-c]) #|PB|
        length = AP + PB
        if length < smallestlength:
            smallestlength = length
            besttheta = theta
    return besttheta

def thetaellipse(n,m,a,b,xy,c): #task 14
    x0 = xy[0]
    y0 = xy[1]
    eps = 1e-11
    if a == 0 or b==0 or ellipse(x0,y0,a,b,n,m) >= 1-eps or ellipse(0,c,a,b,n,m) >= 1-eps:
        return False
    r = ellipsefindfirstinterval(xy,c,n,m,a,b)[0]
    s = ellipsefindfirstinterval(xy,c,n,m,a,b)[1]
    t = ellipsebisect(r,s,xy,c,n,m,a,b) #change function
    theta = atan2(m + b*sin(t) - y0, n + a*cos(t) - x0)    #what the question actually wants 
    return theta 

        


