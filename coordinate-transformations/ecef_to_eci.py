"""
COMPLETE
Converts ECEF coordinates to ECI coordinates

Usage: 
    python ecef_to_eci.py <yr> <mon> <day> <hr> <min> <sec> <ecef_x_km> <ecef_y_km> <ecef_z_km>

Inputs:
    UT1 Time:
        <yr> <mon> <day> <hr> <min> <sec>
    ecef_x_km: x-component of the ECEF coordinate in kilometers
    ecef_y_km: y-component of the ECEF coordinate in kilometers
    ecef_z_km: z-component of the ECEF coordinate in kilometers

Outputs:
    eci_i_km: i-component of the ECI coordinate in kilometers
    eci_j_km: j-component of the ECI coordinate in kilometers
    eci_k_km: k-component of the ECI coordinate in kilometers

Written by Dylan Everett
Other Contributors: None
Date: 9/24/26
"""
import math
import sys

# Initialize Inputs
yr = float('nan')
mon = float('nan')
day = float('nan')
hr = float('nan')
min = float('nan')
sec = float('nan')
ecef_x_km = float('nan')
ecef_y_km = float('nan')
ecef_z_km = float('nan')

if len(sys.argv) == 10:
    yr = int(sys.argv[1])
    mon = int(sys.argv[2])
    day = int(sys.argv[3])
    hr = int(sys.argv[4])
    min = int(sys.argv[5])
    sec = float(sys.argv[6])
    ecef_x_km = float(sys.argv[7])
    ecef_y_km = float(sys.argv[8])
    ecef_z_km = float(sys.argv[9])
else:
    print("Error with inputs.")
    print("Usage: python ecef_to_eci.py <yr> <mon> <day> <hr> <min> <sec> <ecef_x_km> <ecef_y_km> <ecef_z_km>")
    exit()

# Constants
R_E_KM = 6378.137 # Mean Equatorial Radius of the Earth in kilometers
E_E = 0.081819221456 # Eccentricity of the Earth
w = 7.2921158553e-5 # Earth's angular velocity in radians per second

# Functions
def vector_mult(M, v):
    return [M[0][0]*v[0] + M[0][1]*v[1] + M[0][2]*v[2],
            M[1][0]*v[0] + M[1][1]*v[1] + M[1][2]*v[2],
            M[2][0]*v[0] + M[2][1]*v[1] + M[2][2]*v[2]]
def R_z(theta_rad):
    c = math.cos(theta_rad)
    s = math.sin(theta_rad)
    return [[ c, s, 0.0],
            [-s, c, 0.0],
            [0.0, 0.0, 1.0]]

# Code
JD = (day - 32075 + int(1461 * (yr + 4800 + int((mon-14)/12))/4) 
      + int(367*(mon - 2 - int((mon - 14)/12)*12)/12) - 
      int(3 * int(((yr + 4900 + int((mon - 14)/12))/100))/4))
JD_midnight = JD - 0.5
D_frac = (sec + 60 * (min + 60 * hr)) / 86400
JD_frac = JD_midnight + D_frac

T_UT1 = (JD_frac - 2451545.0) / 36525.0
theta_sec_gmst = (67310.54841 + (876600 * 60 *60 + 8640184.812866)*T_UT1
                    + 0.093104 * (T_UT1**2) + (-6.2*10**-6) * T_UT1**3)
theta_sec_gmst = theta_sec_gmst % 86400
#theta_rad_gmst = round(w * theta_sec_gmst, 6)
theta_rad_gmst = w * theta_sec_gmst

Rz = R_z(-theta_rad_gmst)
ECEF_vec = [ecef_x_km, ecef_y_km, ecef_z_km]
ECI_vec = vector_mult(Rz, ECEF_vec)
eci_i_km, eci_j_km, eci_k_km = ECI_vec

print('{:.6f}'.format(eci_i_km))
print('{:.6f}'.format(eci_j_km))
print('{:.6f}'.format(eci_k_km))