
"""
Camera Ray Rotation

Usage:
    python ray_frame_shift.py <pixel_size> <focal_length> <d_l_x> <d_l_y> <d_l_z>

Inputs:
    pixel_size: Pixel pitch in meters
    focal_length: Camera focal length in meters
    d_l_x: x-component of the camera optical axis direction vector
    d_l_y: y-component of the camera optical axis direction vector
    d_l_z: z-component of the camera optical axis direction vector

Outputs:
    d_r_x: x-component of the ray direction vector in original Cartesian coordinates
    d_r_y: y-component of the ray direction vector in original Cartesian coordinates
    d_r_z: z-component of the ray direction vector in original Cartesian coordinates

Written by Dylan Everett
Other Contributors: None
Date: 12/14/26
"""
import sys
import math

# Initialize Inputs
pixel_size = float('nan') # Pixel pitch in meters
focal_length = float('nan') # Camera focal length in meters
d_l_x = float('nan') # x-component of the camera optical axis direction vector
d_l_y = float('nan') # y-component of the camera optical axis direction vector
d_l_z = float('nan') # z-component of the camera optical axis direction vector

if len(sys.argv) == 6:
    pixel_size = float(sys.argv[1])
    focal_length = float(sys.argv[2])
    d_l_x = float(sys.argv[3])
    d_l_y = float(sys.argv[4])
    d_l_z = float(sys.argv[5])

else:
    print("Error with inputs.")
    print("Usage: python ray_frame_shift.py <pixel_size> <focal_length> <d_l_x> <d_l_y> <d_l_z>")
    exit()

# Functions
def mag(v):
    return math.sqrt(v[0]**2.0 + v[1]**2.0 + v[2]**2.0)
def smul(s,v):
    return [s*v[0], s*v[1], s*v[2]]
def add(v1,v2):
    return [v1[0]+v2[0], v1[1]+v2[1], v1[2]+v2[2]]
def dot(v1,v2):
    return v1[0]*v2[0] + v1[1]*v2[1] + v1[2]*v2[2]
def cross(v1,v2):
    return [
        v1[1]*v2[2] - v1[2]*v2[1],
        v1[2]*v2[0] - v1[0]*v2[2],
        v1[0]*v2[1] - v1[1]*v2[0]
    ]

# Code:
d_l = [d_l_x, d_l_y, d_l_z]
z_axis = smul(1.0/mag(d_l), d_l)

# Select reference vector
reference = [0.0, 0.0, 1.0]
if abs(dot(reference, z_axis)) > 0.999:
    reference = [0.0, 1.0, 0.0]

# Construct camera coordinate axes in original Cartesian frame
x_axis = cross(reference, z_axis)
x_axis = smul(1.0/mag(x_axis), x_axis)

y_axis = cross(z_axis, x_axis)
d_cam = [pixel_size, 0.0, focal_length]
# y axis: d_cam = [0.0, pixel_size, focal_length]

# Transform pixel ray into original Cartesian coordinates
d_r = add(
    add(
        smul(d_cam[0], x_axis),
        smul(d_cam[1], y_axis)
    ),
    smul(d_cam[2], z_axis)
)

# Normalize output ray
d_r = smul(1.0/mag(d_r), d_r)

# Output
print('{:.12f}'.format(d_r[0]))
print('{:.12f}'.format(d_r[1]))
print('{:.12f}'.format(d_r[2]))
