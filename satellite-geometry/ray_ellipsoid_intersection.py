"""
COMPLETE
Ray-Ellipsoid Intersection

Usage:
    python ray_ellipsoid_intersection.py <d_l_x> <d_l_y> <d_l_z> <c_l_x> <c_l_y> <c_l_z>

Inputs:
    d_l_x: x-component of the direction vector of the ray in km
    d_l_y: y-component of the direction vector of the ray in km
    d_l_z: z-component of the direction vector of the ray in km
    c_l_x: x-component of the camera position vector in km
    c_l_y: y-component of the camera position vector in km
    c_l_z: z-component of the camera position vector in km

Outputs:
    l_d_x: x-component of the intersection point vector in km
    l_d_y: y-component of the intersection point vector in km
    l_d_z: z-component of the intersection point vector in km

Written by Dylan Everett
Other Contributors: None
Date: 10/21/26
"""
import sys
import math

# Initialize Inputs
d_l_x = float('nan') # x-component of the direction vector of the ray in km
d_l_y = float('nan') # y-component of the direction vector of the ray in km
d_l_z = float('nan') # z-component of the direction vector of the ray in km
c_l_x = float('nan') # x-component of the camera position vector in km
c_l_y = float('nan') # y-component of the camera position vector in km
c_l_z = float('nan') # z-component of the camera position vector in km

if len(sys.argv) == 7:
    d_l_x = float(sys.argv[1])
    d_l_y = float(sys.argv[2])
    d_l_z = float(sys.argv[3])
    c_l_x = float(sys.argv[4])
    c_l_y = float(sys.argv[5])
    c_l_z = float(sys.argv[6])
else:
    print("Error with inputs.")
    print("Usage: python ray_ellipsoid_intersection.py <d_l_x> <d_l_y> <d_l_z> <c_l_x> <c_l_y> <c_l_z>")
    exit()

# Constants
R_E_KM = 6378.137 # Earth radius in km
E_E = 0.081819221456 # Eccentricity of the Earth

# Functions
def mag(v):
    return math.sqrt(v[0]**2.0 + v[1]**2.0 + v[2]**2.0)
def smul(s,v):
    return [s*v[0], s*v[1], s*v[2]]
def add(v1,v2):
    return [v1[0]+v2[0], v1[1]+v2[1], v1[2]+v2[2]]
def sub(v1,v2):
    return [v1[0]-v2[0], v1[1]-v2[1], v1[2]-v2[2]]
def dot(v1,v2):
    return v1[0]*v2[0] + v1[1]*v2[1] + v1[2]*v2[2]

# Code:
d_l = [d_l_x, d_l_y, d_l_z]
c_l = [c_l_x, c_l_y, c_l_z]
d_l = smul(1.0/mag(d_l), d_l)
d_l_x, d_l_y, d_l_z = d_l

a = d_l_x**2.0 + d_l_y**2.0 + (d_l_z**2.0/(1-E_E**2.0))
b = 2 * (d_l_x*c_l_x + d_l_y*c_l_y + (d_l_z*c_l_z/(1-E_E**2.0)))
c = c_l_x**2.0 + c_l_y**2.0 + (c_l_z**2.0/(1-E_E**2.0)) - R_E_KM**2.0
discr = b*b - 4.0*a*c

if discr >= 0.0:
    d1 = (-b-math.sqrt(discr))/(2.0*a)
    d2 = (-b+math.sqrt(discr))/(2.0*a)
    if d1 >= 0.0:
        d = d1
    elif d2 >= 0.0:
        d = d2
    else:
        print("No intersection found.")
        exit()
l_d = add(smul(d,d_l),c_l)

print('{:.6f}'.format(l_d[0]))
print('{:.6f}'.format(l_d[1]))
print('{:.6f}'.format(l_d[2]))