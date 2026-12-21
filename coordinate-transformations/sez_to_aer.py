"""
COMPLETE
Converts SEZ coordinates to AER coordinates

Usage: 
    python sez_to_aer.py <s_km> <e_km> <z_km>

Inputs:
    s_km: South component in kilometers
    e_km: East component in kilometers
    z_km: Zenith component in kilometers

Outputs:
    az: azimuth angle in degrees (measured clockwise from North)
    el: elevation angle in degrees
    r: range in kilometers

Written by Dylan Everett
Other Contributors: None
Date: 12/7/26
"""
import math
import sys

# Initialize Inputs
s_km = float('nan') # South component in kilometers
e_km = float('nan') # East component in kilometers
z_km = float('nan') # Zenith component in kilometers

if len(sys.argv) == 4:
    s_km = float(sys.argv[1])
    e_km = float(sys.argv[2])
    z_km = float(sys.argv[3])
else:
    print("Error with inputs.")
    print("Usage: python sez_to_aer.py <s_km> <e_km> <z_km>")
    exit()

# Code
r = math.hypot(s_km, e_km, z_km)
el = math.degrees(math.asin(z_km / r))
az = math.degrees(math.atan2(e_km, -s_km))
az = (az + 360) % 360

print('{:.6f}'.format(az))
print('{:.6f}'.format(el))
print('{:.6f}'.format(r))