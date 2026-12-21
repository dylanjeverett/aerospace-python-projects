"""
COMPLETE
Converts SEZ coordinates to ECEF coordinates

Usage: 
    python sez_to_ecef.py <lat_deg> <lon_deg> <hae_km> <s_km> <e_km> <z_km>

Inputs:
    lat_deg: Latitude of SEZ origin in degrees
    lon_deg: Longitude of SEZ origin in degrees
    hae_km: Height above ellipsoid of SEZ origin in kilometers
    s_km: South component in kilometers
    e_km: East component in kilometers
    z_km: Zenith component in kilometers

Outputs:
    ecef_x_km: i-component of the Cartesian coordinate in kilometers
    ecef_y_km: j-component of the Cartesian coordinate in kilometers
    ecef_z_km: k-component of the Cartesian coordinate in kilometers

Written by Dylan Everett
Other Contributors: None
Date: 9/15/26
"""
import math
import sys

# Initialize Inputs
lat_deg = float('nan') # Latitude in degrees (-90 to 90)
lon_deg = float('nan') # Longitude in degrees (-180 to 180)
hae_km = float('nan') # Height above ellipsoid of SEZ origin in kilometers
s_km = float('nan') # South component in kilometers
e_km = float('nan') # East component in kilometers
z_km = float('nan') # Zenith component in kilometers

if len(sys.argv) == 7:
    lat_deg = float(sys.argv[1])
    lon_deg = float(sys.argv[2])
    hae_km = float(sys.argv[3])
    s_km = float(sys.argv[4])
    e_km = float(sys.argv[5])
    z_km = float(sys.argv[6])
else:
    print("Error with inputs.")
    print("Usage: python sez_to_ecef.py <lat_deg> <lon_deg> <hae_km> <s_km> <e_km> <z_km>")
    exit()

# Constants
R_E_KM = 6378.137 # Mean Equatorial Radius of the Earth in kilometers
E_E = 0.081819221456 # Eccentricity of the Earth

# Functions
def calc_denom(ecc,lat_rad):
    return math.sqrt(1.0 - ecc**2.0 * math.sin(lat_rad)**2.0)
def vector_mult(M, v):
    return [M[0][0]*v[0] + M[0][1]*v[1] + M[0][2]*v[2],
            M[1][0]*v[0] + M[1][1]*v[1] + M[1][2]*v[2],
            M[2][0]*v[0] + M[2][1]*v[1] + M[2][2]*v[2]]
def R_y(theta_rad):
    c = math.cos(theta_rad)
    s = math.sin(theta_rad)
    return [[ c, 0.0, -s],
            [0.0, 1.0, 0.0],
            [s, 0.0, c]]
def R_z(theta_rad):
    c = math.cos(theta_rad)
    s = math.sin(theta_rad)
    return [[ c, s, 0.0],
            [-s, c, 0.0],
            [0.0, 0.0, 1.0]]

# Code:
lat_rad = lat_deg*math.pi/180
lon_rad = lon_deg*math.pi/180
denom = calc_denom(E_E,lat_rad)
C_E = R_E_KM/denom
S_E = (1.0-E_E**2.0)*C_E
ri_o = (C_E+hae_km)*math.cos(lat_rad)*math.cos(lon_rad)
rj_o = (C_E+hae_km)*math.cos(lat_rad)*math.sin(lon_rad)
rk_o = (S_E+hae_km)*math.sin(lat_rad)

theta1 = -(90-lat_deg)*math.pi/180
theta2 = -lon_deg*math.pi/180
Ry = R_y(theta1)
Rz = R_z(theta2)
SEZ_vec = [s_km, e_km, z_km]
ECEF_vec = vector_mult(Rz,vector_mult(Ry,SEZ_vec))
ECEF_vec_from_o = [ri_o + ECEF_vec[0], rj_o + ECEF_vec[1], rk_o + ECEF_vec[2]]
ecef_i_km, ecef_j_km, ecef_k_km = ECEF_vec_from_o

print('{:.6f}'.format(ecef_i_km))
print('{:.6f}'.format(ecef_j_km))
print('{:.6f}'.format(ecef_k_km))