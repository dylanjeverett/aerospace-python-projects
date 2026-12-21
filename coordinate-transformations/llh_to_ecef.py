"""
COMPLETE
Converts LLH to ECEF coordinates.

Usage: 
    python llh_to_ecef.py <lat_deg> <lon_deg> <hae_km>

Inputs:
    lat_deg: Latitude in degrees (-90 to 90)
    lon_deg: Longitude in degrees (-180 to 180)
    hae_km: Height above ellipsoid in kilometers

Outputs:
    ecef_x_km: i-component of the Cartesian coordinate in kilometers
    ecef_y_km: j-component of the Cartesian coordinate in kilometers
    ecef_z_km: k-component of the Cartesian coordinate in kilometers

Written by Dylan Everett
Other Contributors: None
Date: 8/28/26
"""
import math
import sys

# Initialize Inputs
lat_deg = float('nan') # Latitude in degrees (-90 to 90)
lon_deg = float('nan') # Longitude in degrees (-180 to 180)
hae_km = float('nan') # Height above ellipsoid in kilometers

if len(sys.argv) == 4:
    lat_deg = float(sys.argv[1])
    lon_deg = float(sys.argv[2])
    hae_km = float(sys.argv[3])
else:
    print("Error with inputs.")
    print("Usage: python llh_to_ecef.py <lat_deg> <lon_deg> <hae_km>")
    exit()

# Constants
R_E_KM = 6378.137 # Mean Equatorial Radius of the Earth in kilometers
E_E = 0.081819221456 # Eccentricity of the Earth

# Functions
def calc_denom(ecc,lat_rad):
    return math.sqrt(1.0 - ecc**2.0 * math.sin(lat_rad)**2.0)

# Code:
lat_rad = lat_deg*math.pi/180
lon_rad = lon_deg*math.pi/180
denom = calc_denom(E_E,lat_rad)
C_E = R_E_KM/denom
S_E = (1.0-E_E**2.0)*C_E
ecef_x_km = (C_E+hae_km)*math.cos(lat_rad)*math.cos(lon_rad)
ecef_y_km = (C_E+hae_km)*math.cos(lat_rad)*math.sin(lon_rad)
ecef_z_km = (S_E+hae_km)*math.sin(lat_rad)
r_ecef_km = math.sqrt(ecef_x_km**2.0 + ecef_y_km**2.0 + ecef_z_km**2.0)

print('{:.6f}'.format(ecef_x_km))
print('{:.6f}'.format(ecef_y_km))
print('{:.6f}'.format(ecef_z_km))
# print('{:.6f}'.format(r_ecef_km))
