"""
COMPLETE
Determines whether a satellite is in Umbra, Penumbra, or not Occluded
** Assumes that theta_E is much larger than theta_S (valid for orbits close to Earth)

Usage:
    python sun_frac_visible.py <sat_x_eci_km> <sat_y_eci_km> <sat_z_eci_km> <sun_x_eci> <sun_y_eci> <sun_z_eci>

Inputs:
    sat_x_eci: x-component of the satellite vector in ECI reference frame
    sat_y_eci: y-component of the satellite vector in ECI reference frame
    sat_z_eci: z-component of the satellite vector in ECI reference frame
    sun_x_eci: x-component of the sun vector in ECI reference frame
    sun_y_eci: y-component of the sun vector in ECI reference frame
    sun_z_eci: z-component of the sun vector in ECI reference frame

Outputs:
    occlusion_status: String indicating the occlusion status ("Umbra", "Penumbra", or "Not Occluded") ***Commented out
    fraction_sun_visible: Fraction of the Sun's disk visible from the satellite's perspective

Written by Dylan Everett
Other Contributors: None
Date: 9/30/26
"""
import sys
import math

# Initialize Inputs
sat_x_eci = float('nan')
sat_y_eci = float('nan')
sat_z_eci = float('nan')
sun_x_eci = float('nan')
sun_y_eci = float('nan')
sun_z_eci = float('nan')

if len(sys.argv) == 7:
    sat_x_eci = float(sys.argv[1])
    sat_y_eci = float(sys.argv[2])
    sat_z_eci = float(sys.argv[3])
    sun_x_eci = float(sys.argv[4])
    sun_y_eci = float(sys.argv[5])
    sun_z_eci = float(sys.argv[6])
    
else:
    print("Error with inputs.")
    print("Usage: python sun_frac_visible.py <sat_x_eci> <sat_y_eci> <sat_z_eci> <sun_x_eci> <sun_y_eci> <sun_z_eci>")
    exit()

# Constants
R_E_KM = 6378.137 # Mean Equatorial Radius of the Earth in kilometers
R_S_KM = 695700 # Radius of the Sun in kilometers

# Code:
sat_to_earth_vec = [-sat_x_eci, -sat_y_eci, -sat_z_eci]
sat_to_earth_mag = math.sqrt(sat_to_earth_vec[0]**2 + sat_to_earth_vec[1]**2 + sat_to_earth_vec[2]**2)
theta_E = math.asin(R_E_KM / sat_to_earth_mag)

sat_to_sun_vec = [sun_x_eci - sat_x_eci, sun_y_eci - sat_y_eci, sun_z_eci - sat_z_eci]
sat_to_sun_mag = math.sqrt(sat_to_sun_vec[0]**2 + sat_to_sun_vec[1]**2 + sat_to_sun_vec[2]**2)
theta_S = math.asin(R_S_KM / sat_to_sun_mag)

theta = math.acos((sat_to_earth_vec[0] * sat_to_sun_vec[0] + sat_to_earth_vec[1] * sat_to_sun_vec[1] + sat_to_earth_vec[2] * sat_to_sun_vec[2]) / (sat_to_earth_mag * sat_to_sun_mag))
# Occlusion Status Logic:
if theta_E + theta_S <= theta:
    occlusion_status = "No Occlusion"
    fraction_sun_visible = 1.0
elif theta_E - theta_S > theta:
    occlusion_status = "Umbra (Full Occlusion)"
    fraction_sun_visible = 0.0
else:
    occlusion_status = "Penumbra (Partial Occlusion)"
    aO = (theta_S**2 * math.acos((theta**2 + theta_S**2 - theta_E**2) / (2*theta*theta_S)) +
      theta_E**2 * math.acos((theta**2 + theta_E**2 - theta_S**2) / (2*theta*theta_E)) -
      0.5 * math.sqrt((-theta + theta_S + theta_E) * (theta + theta_S - theta_E) * (theta - theta_S + theta_E) * (theta + theta_S + theta_E))
    )
    aS = math.pi * theta_S**2
    fraction_sun_visible = (aS - aO)/aS

# print(occlusion_status)
print('{:.6f}'.format(fraction_sun_visible))
