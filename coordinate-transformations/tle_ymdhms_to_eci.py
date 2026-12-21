"""
COMPLETE
SGP4 Propogator

Usage:
    p3-env/Scripts/activate (If p3-env is not already activated)
    python tle_ymdhms_to_eci.py </path/to/tle.txt> <yr> <mon> <day> <hr> <min> <sec>

Inputs:
    tle.txt: Path to the text file containing the satellite TLE
    yr: Year in the Gregorian calendar
    mon: Month in the Gregorian calendar
    day: Day in the Gregorian calendar
    hr: Hour in the Gregorian calendar (UTC)
    min: Minute in the Gregorian calendar (UTC)
    sec: Second in the Gregorian calendar (UTC)

Outputs:
    eci_i_km: i-component of the ECI coordinate in kilometers
    eci_j_km: j-component of the ECI coordinate in kilometers
    eci_k_km: k-component of the ECI coordinate in kilometers
    
Written by Dylan Everett
Other Contributors: None
Date: 9/29/26
"""
import sys
from sgp4.api import Satrec # sgp4
from sgp4.api import jday # JD

# Initialize Inputs
tle_i = None
yr = float('nan') # Year in the Gregorian calendar
mon = float('nan') # Month in the Gregorian calendar
day = float('nan') # Day in the Gregorian calendar
hr = float('nan') # Hour in the Gregorian calendar
min = float('nan') # Minute in the Gregorian calendar
sec = float('nan') # Second in the Gregorian calendar

if len(sys.argv) == 8:
    tle_i = sys.argv[1]
    yr = int(sys.argv[2])
    mon = int(sys.argv[3])
    day = int(sys.argv[4])
    hr = int(sys.argv[5])
    min = int(sys.argv[6])
    sec = float(sys.argv[7])
else:
    print("Error with inputs.")
    print("Usage: python tle_ymdhms_to_eci.py </path/to/tle.txt> <yr> <mon> <day> <hr> <min> <sec>")
    exit()

# Code:
tle = None
with open(tle_i, 'r') as ifile:
    tle = [l.strip() for l in ifile]

sat = Satrec.twoline2rv(tle[1], tle[2])

jd, fr = jday(yr, mon, day, hr, min, sec)
e, r, v = sat.sgp4(jd, fr)

eci_i_km = r[0]
eci_j_km = r[1]
eci_k_km = r[2]

print('{:.6f}'.format(eci_i_km))
print('{:.6f}'.format(eci_j_km))
print('{:.6f}'.format(eci_k_km))