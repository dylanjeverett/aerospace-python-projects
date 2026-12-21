"""
COMPLETE
Converts dBM to Watts

Usage:
    python dbm_to_w.py <dbm>

Inputs:
    dbm: Power in dBm

Outputs:
    w: Power in Watts

Written by Dylan Everett
Other Contributors: None
Date: 12/4/26
"""
import sys

# Initialize Inputs
dbm = float('nan') # Power in dBm

if len(sys.argv) == 2:
    dbm = float(sys.argv[1])
else:
    print("Error with inputs.")
    print("Usage: python dbm_to_w.py <dbm>")
    exit()

# Code
w = 10**((dbm - 30)/10)

print('{:.6f}'.format(w))