"""
COMPLETE
Determines Output Shape and Operation Count of a Fully Connected Layer

Usage:
    python calc_ops_fc.py <c_in> <n_wv>

Inputs:
    c_in: input channel count
    n_wv: number of weight vectors

Outputs:
    c_out: output channel count
    h_out: output height count
    w_out: output width count
    adds: number of additions performed
    mults: number of multiplications performed
    divs: number of divisions performed

Written by Dylan Everett
Other Contributors: None
Date: 11/5/26
"""
import math
import sys

# Initialize Inputs
c_in = float("nan")
n_wv = float("nan")


if len(sys.argv) == 3:
    c_in = int(sys.argv[1])
    n_wv = int(sys.argv[2])
else:
    print("Error with inputs.")
    print("Usage: python calc_ops_fc.py <c_in> <n_wv>")
    exit()

# Code:
mults = n_wv * c_in
adds = n_wv * c_in
c_out = n_wv
h_out = 1
w_out = 1
divs = 0

print(int(c_out)) # output channel count
print(int(h_out)) # output height count
print(int(w_out)) # output width count
print(int(adds))  # number of additions performed
print(int(mults))  # number of multiplications performed
print(int(divs))  # number of divisions performed