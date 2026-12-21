"""
COMPLETE
Calculates the normalized vector of a 3D vector.

Usage:
    python normalize.py <x> <y> <z>
    
Inputs:
    x: i-component of the vector
    y: j-component of the vector
    z: k-component of the vector
    
Outputs:
    mag: Magnitude of the vector
    norm_x: i-component of the normalized vector
    norm_y: j-component of the normalized vector
    norm_z: k-component of the normalized vector
    
Written by Dylan Everett
Other Contributors: None
Date: 12/4/26
"""
import math
import sys

# Initialize Inputs
x = float('nan') # i-component of the vector
y = float('nan') # j-component of the vector
z = float('nan') # k-component of the vector

if len(sys.argv) == 4:
    x = float(sys.argv[1])
    y = float(sys.argv[2])
    z = float(sys.argv[3])
else:
    print("Error with inputs.")
    print("Usage: python normalize.py <x> <y> <z>")
    exit()

# Functions
def mag(x,y,z):
    return math.sqrt(x**2.0 + y**2.0 + z**2.0)

# Code
mag = mag(x, y, z)
norm_x = x/mag
norm_y = y/mag
norm_z = z/mag

print('{:.6f}'.format(mag))
print('{:.6f}'.format(norm_x))
print('{:.6f}'.format(norm_y))
print('{:.6f}'.format(norm_z))