"""
COMPLETE
Converts ECEF coordinates to LLH coordinates

Usage: 
    python ecef_to_llh.py <ecef_x_km> <ecef_y_km> <ecef_z_km>

Inputs:
    ecef_x_km: i-component of the Cartesian coordinate in kilometers
    ecef_y_km: j-component of the Cartesian coordinate in kilometers
    ecef_z_km: k-component of the Cartesian coordinate in kilometers

Outputs:
    lat_deg: Latitude in degrees (-90 to 90)
    lon_deg: Longitude in degrees (-180 to 180)
    hae_km: Height above ellipsoid in kilometers

Written by Dylan Everett
Other Contributors: None
Date: 9/2/26
"""
import math
import sys

# Initialize Inputs
ecef_x_km = float('nan') # i-component of the Cartesian coordinate in kilometers
ecef_y_km = float('nan') # j-component of the Cartesian coordinate in kilometers
ecef_z_km = float('nan') # k-component of the Cartesian coordinate in kilometers

if len(sys.argv) == 4:
    ecef_x_km = float(sys.argv[1])
    ecef_y_km = float(sys.argv[2])
    ecef_z_km = float(sys.argv[3])
else:
    print("Error with inputs.")
    print("Usage: python ecef_to_llh.py <ecef_x_km> <ecef_y_km> <ecef_z_km>")
    exit()

# Constants
R_E_KM = 6378.137 # Mean Equatorial Radius of the Earth in kilometers
E_E = 0.081819221456 # Eccentricity of the Earth

# Code:
lon_rad = math.atan2(ecef_y_km, ecef_x_km)

r_eq = math.sqrt(ecef_x_km**2.0 + ecef_y_km**2.0)
lat_prev = 0.0
lat_rad = math.asin(ecef_z_km / math.sqrt(ecef_x_km**2.0 + ecef_y_km**2.0 + ecef_z_km**2.0))
while abs(lat_rad - lat_prev) > 10.0**-7.0:
    C_E = R_E_KM / math.sqrt(1 -E_E**2.0 * math.sin(lat_rad)**2.0)
    lat_prev = lat_rad
    lat_rad = math.atan((ecef_z_km + E_E**2.0 * C_E * math.sin(lat_rad))/ r_eq)

C_E = R_E_KM / math.sqrt(1 -E_E**2.0 * math.sin(lat_rad)**2.0)
S_E = (1.0-E_E**2.0)*C_E

lat_deg = lat_rad*180.0/math.pi
lon_deg = lon_rad*180.0/math.pi
if abs(lat_deg) < 89.0:
    hae_km = r_eq / math.cos(lat_rad) - C_E
else:
    hae_km = ecef_z_km / math.sin(lat_rad) - S_E

print('{:.6f}'.format(lat_deg))
print('{:.6f}'.format(lon_deg))
print('{:.6f}'.format(hae_km))
