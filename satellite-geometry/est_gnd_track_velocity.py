"""
COMPLETE
Estimates satellite ground track velocity assuming a circular orbit

Usage: 
    python est_gnd_track_velocity.py <orbit_radius_km>

Inputs:
    orbit_radius_km: The radius of the satellite's circular orbit in kilometers

Outputs:
    gnd_v_km_p_s: The estimated ground track velocity of the satellite in kilometers per second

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
    print("Usage: python est_gnd_track_velocity.py <orbit_radius_km>")
    exit()

# Constants
R_E_KM = 6378.137 # Mean Equatorial Radius of the Earth in kilometers

# Code:
gnd_v_km_p_s = R_E_KM / orbit_radius_km * math.sqrt(3.986004415e5 / orbit_radius_km)

print('{:.6f}'.format(gnd_v_km_p_s))