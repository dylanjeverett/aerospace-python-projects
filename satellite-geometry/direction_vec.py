"""
COMPLETE
Finds the direction vector, unit direction vector, and straight line distance
between two points in cartesian coordinates, from point 1 to point 2

Usage:
    python direction_vec.py <x1> <y1> <z1> <x2> <y2> <z2>

Inputs:
    x1: x-coordinate of the first point
    y1: y-coordinate of the first point
    z1: z-coordinate of the first point
    x2: x-coordinate of the second point
    y2: y-coordinate of the second point
    z2: z-coordinate of the second point

Outputs:
    dx: x-component of the direction vector from point 1 to point 2
    dy: y-component of the direction vector from point 1 to point 2
    dz: z-component of the direction vector from point 1 to point 2
    ux: x-component of the unit direction vector from point 1 to point 2
    uy: y-component of the unit direction vector from point 1 to point 2
    uz: z-component of the unit direction vector from point 1 to point 2
    distance: straight line distance between the two points

Written by Dylan Everett
Other Contributors: None
Date: 12/13/26
"""

import math
import sys

# Initialize Inputs
x1 = float('nan') # x-coordinate of the first point
y1 = float('nan') # y-coordinate of the first point
z1 = float('nan') # z-coordinate of the first point
x2 = float('nan') # x-coordinate of the second point
y2 = float('nan') # y-coordinate of the second point
z2 = float('nan') # z-coordinate of the second point

if len(sys.argv) == 7:
    x1 = float(sys.argv[1])
    y1 = float(sys.argv[2])
    z1 = float(sys.argv[3])
    x2 = float(sys.argv[4])
    y2 = float(sys.argv[5])
    z2 = float(sys.argv[6])
else:
    print("Error with inputs.")
    print("Usage: python direction_vec.py <x1> <y1> <z1> <x2> <y2> <z2>")
    exit()

# Code
dx = x2 - x1
dy = y2 - y1
dz = z2 - z1

distance = math.hypot(dx, dy, dz)

ux = dx / distance
uy = dy / distance
uz = dz / distance

print("Direction Vector:")
print('[{:.6f}, {:.6f}, {:.6f}]'.format(dx, dy, dz))

print("\nUnit Direction Vector:")
print('[{:.6f}, {:.6f}, {:.6f}]'.format(ux, uy, uz))

print("\nDistance:")
print('{:.6f}'.format(distance))