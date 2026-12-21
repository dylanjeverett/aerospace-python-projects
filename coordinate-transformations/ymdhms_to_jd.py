"""
COMPLETE
Converts Gregorian Date to Julian Date

Usage: 
    python ymdhms_to_jd.py <yr> <mon> <day> <hr> <min> <sec>

Inputs:
    yr: Year in the Gregorian calendar
    mon: Month in the Gregorian calendar
    day: Day in the Gregorian calendar
    hr: Hour in the Gregorian calendar (UTC)
    min: Minute in the Gregorian calendar (UTC)
    sec: Second in the Gregorian calendar (UTC)

Outputs:
    JD: The corresponding Julian date
    JD2000: The corresponding Julian date at J2000 **Commented out**
    
Written by Dylan Everett
Other Contributors: None
Date: 9/16/26
"""
import math
import sys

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
    print("Usage: python ymdhms_to_jd.py <yr> <mon> <day> <hr> <min> <sec>")
    exit()

# Code:
JD = (day - 32075 + int(1461 * (yr + 4800 + int((mon-14)/12))/4) 
      + int(367*(mon - 2 - int((mon - 14)/12)*12)/12) - 
      int(3 * int(((yr + 4900 + int((mon - 14)/12))/100))/4))
JD_midnight = JD - 0.5
D_frac = (sec + 60 * (min + 60 * hr)) / 86400
JD_frac = JD_midnight + D_frac
JD2000 = JD_frac - 2451545.0

print('{:.15f}'.format(JD_frac))
# print('{:.15f}'.format(JD2000))