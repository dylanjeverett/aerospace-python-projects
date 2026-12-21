"""
COMPLETE
Finds the sun vector in ECI reference frame at given Julian Date

Usage: 
    python eci_sun_vector.py <yr> <mon> <day> <hr> <min> <sec>

Inputs:
    yr: Year in the Gregorian calendar
    mon: Month in the Gregorian calendar
    day: Day in the Gregorian calendar
    hr: Hour in the Gregorian calendar (UTC)
    min: Minute in the Gregorian calendar (UTC)
    sec: Second in the Gregorian calendar (UTC)

Outputs:
    sun_x_eci_km: x-component of the sun vector in ECI reference frame (kilometers)
    sun_y_eci_km: y-component of the sun vector in ECI reference frame (kilometers)
    sun_z_eci_km: z-component of the sun vector in ECI reference frame (kilometers)

Written by Dylan Everett
Other Contributors: None
Date: 9/30/26
"""
import sys
import math

# Initialize Inputs
yr = float('nan') # Year in the Gregorian calendar
mon = float('nan') # Month in the Gregorian calendar
day = float('nan') # Day in the Gregorian calendar
hr = float('nan') # Hour in the Gregorian calendar
min = float('nan') # Minute in the Gregorian calendar
sec = float('nan') # Second in the Gregorian calendar

if len(sys.argv) == 7:
    yr = int(sys.argv[1])
    mon = int(sys.argv[2])
    day = int(sys.argv[3])
    hr = int(sys.argv[4])
    min = int(sys.argv[5])
    sec = float(sys.argv[6])
else:
    print("Error with inputs.")
    print("Usage: python eci_sun_vector.py <yr> <mon> <day> <hr> <min> <sec>")
    exit()

# Code:
JD = (day - 32075 + int(1461 * (yr + 4800 + int((mon-14)/12))/4) 
      + int(367*(mon - 2 - int((mon - 14)/12)*12)/12) - 
      int(3 * int(((yr + 4900 + int((mon - 14)/12))/100))/4))
JD_midnight = JD - 0.5
D_frac = (sec + 60 * (min + 60 * hr)) / 86400
JD_frac = JD_midnight + D_frac
J2000 = JD_frac - 2451545.0

g = 357.528 + 0.9856003 * J2000
g = math.fmod(g, 360)
if g < 0:
    g += 360
R = 1.00014 - 0.01671 * math.cos(math.radians(g)) - 0.00014 * math.cos(2 * math.radians(g))
L = 280.460 + 0.9856474 * J2000
L = math.fmod(L, 360)
if L < 0:
    L += 360
lam = L + 1.915 * math.sin(math.radians(g)) + 0.020 * math.sin(2 * math.radians(g))
eta = 23.439 - 0.0000004 * J2000

AU = 149597870.700
sun_x_eci_km = R * AU * math.cos(math.radians(lam))
sun_y_eci_km = R * AU * math.cos(math.radians(eta)) * math.sin(math.radians(lam))
sun_z_eci_km = R * AU * math.sin(math.radians(eta)) * math.sin(math.radians(lam))

print('{:.6f}'.format(sun_x_eci_km))
print('{:.6f}'.format(sun_y_eci_km))
print('{:.6f}'.format(sun_z_eci_km))