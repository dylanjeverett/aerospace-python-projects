"""
COMPLETE
Converts AER coordinates to SEZ coordinates

Usage: 
    python aer_to_sez.py <az> <el> <r>

Inputs:
    az: azimuth angle in degrees (measured clockwise from North)
    el: elevation angle in degrees
    r: range in kilometers

Outputs:
    s_km: South component in kilometers
    e_km: East component in kilometers
    z_km: Zenith component in kilometers

Written by Dylan Everett
Other Contributors: None
Date: 9/24/26
"""
import math
import sys

# Initialize Inputs
az = float('nan') # azimuth angle in degrees (measured clockwise from North)
el = float('nan') # elevation angle in degrees
r = float('nan') # range in kilometers

if len(sys.argv) == 4:
    az = float(sys.argv[1])
    el = float(sys.argv[2])
    r = float(sys.argv[3])
else:
    print("Error with inputs.")
    print("Usage: python aer_to_sez.py <az> <el> <r>")
    exit()

# Code
s_km = -r * math.cos(math.radians(el)) * math.cos(math.radians(az))
e_km = r * math.cos(math.radians(el)) * math.sin(math.radians(az))
z_km = r * math.sin(math.radians(el))

print('{:.6f}'.format(s_km))
print('{:.6f}'.format(e_km))
print('{:.6f}'.format(z_km))