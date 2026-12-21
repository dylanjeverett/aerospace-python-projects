"""
COMPLETE
Converts ECEF coordinates to SEZ coordinates

Usage: 
    python ecef_to_sez.py <ecef_o_x_km> <ecef_o_y_km> <ecef_o_z_km> <ecef_x_km> <ecef_y_km> <ecef_z_km>

Inputs:
    ecef_o_x_km: i-component of the SEZ origin in ECEF coordinates
    ecef_o_y_km: j-component of the SEZ origin in ECEF coordinates
    ecef_o_z_km: k-component of the SEZ origin in ECEF coordinates
    ecef_x_km: i-component of the ECEF coordinate in kilometers
    ecef_y_km: j-component of the ECEF coordinate in kilometers
    ecef_z_km: k-component of the ECEF coordinate in kilometers

Outputs:
    s_km: South component in kilometers
    e_km: East component in kilometers
    z_km: Zenith component in kilometers

Written by Dylan Everett
Other Contributors: None
Date: 9/15/26
"""
import math
import sys

# Initialize Inputs
ecef_o_x_km = float('nan') # i-component of the SEZ origin in ECEF coordinates
ecef_o_y_km = float('nan') # j-component of the SEZ origin in ECEF coordinates
ecef_o_z_km = float('nan') # k-component of the SEZ origin in ECEF coordinates
ecef_x_km = float('nan') # i-component of the ECEF coordinate in kilometers
ecef_y_km = float('nan') # j-component of the ECEF coordinate in kilometers
ecef_z_km = float('nan') # k-component of the ECEF coordinate in kilometers

if len(sys.argv) == 7:
    ecef_o_x_km = float(sys.argv[1])
    ecef_o_y_km = float(sys.argv[2])
    ecef_o_z_km = float(sys.argv[3])
    ecef_x_km = float(sys.argv[4])
    ecef_y_km = float(sys.argv[5])
    ecef_z_km = float(sys.argv[6])
else:
    print("Error with inputs.")
    print("Usage: python ecef_to_sez.py <ecef_o_x_km> <ecef_o_y_km> <ecef_o_z_km> <ecef_x_km> <ecef_y_km> <ecef_z_km>")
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
x_o_km = ecef_x_km - ecef_o_x_km
y_o_km = ecef_y_km - ecef_o_y_km
z_o_km = ecef_z_km - ecef_o_z_km
r_o_vec_km = [x_o_km, y_o_km, z_o_km]

# ECEF to LLH Conversion
lon_rad = math.atan2(ecef_o_y_km, ecef_o_x_km)
r_eq = math.sqrt(ecef_o_x_km**2.0 + ecef_o_y_km**2.0)
lat_prev = 0.0
lat_rad = math.asin(ecef_o_z_km / math.sqrt(ecef_o_x_km**2.0 + ecef_o_y_km**2.0 + ecef_o_z_km**2.0))
while abs(lat_rad - lat_prev) > 10.0**-7.0:
    C_E = R_E_KM / math.sqrt(1 -E_E**2.0 * math.sin(lat_rad)**2.0)
    lat_prev = lat_rad
    lat_rad = math.atan((ecef_o_z_km + E_E**2.0 * C_E * math.sin(lat_rad))/ r_eq)
C_E = R_E_KM / math.sqrt(1 -E_E**2.0 * math.sin(lat_rad)**2.0)
lat_deg = lat_rad*180.0/math.pi
lon_deg = lon_rad*180.0/math.pi

# Rotations
theta1 = lon_deg*math.pi/180
theta2 = (90-lat_deg)*math.pi/180
Rz = R_z(theta1)
Ry = R_y(theta2)
sez_vec_km = vector_mult(Ry,vector_mult(Rz,r_o_vec_km))

print('{:.6f}'.format(sez_vec_km[0]))
print('{:.6f}'.format(sez_vec_km[1]))
print('{:.6f}'.format(sez_vec_km[2]))