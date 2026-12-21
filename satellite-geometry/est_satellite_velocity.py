"""
COMPLETE
Estimates ground track velocity of a satellite in a circular orbit

Usage: 
    python est_satellite_velocity.py <orbit_radius_km>

Inputs:
    orbit_radius_km: The radius of the satellite's circular orbit in kilometers

Outputs:
    sat_v_km_p_s: The estimated satellite velocity in kilometers per second

Written by Dylan Everett
Other Contributors: None
Date: 9/28/26
"""
import math
import sys

# Initialize Inputs
orbit_radius_km = float('nan')

if len(sys.argv) == 2:
    orbit_radius_km = float(sys.argv[1])

else:
    print("Error with inputs.")
    print("Usage: python est_satellite_velocity.py <orbit_radius_km>")
    exit()

# Code:
R_E_KM = 6378.137
sat_v_km_p_s = math.sqrt(3.986004415e5 / orbit_radius_km)

print('{:.6f}'.format(sat_v_km_p_s))