"""
COMPLETE
Determines Output Shape and Operation Count of an Average Pooling Layer

Usage:
    python calc_ops_apool.py <c_in> <h_in> <w_in> <h_pool> <w_pool> <s> <p>

Inputs:
    c_in: input channel count
    h_in: input height count
    w_in: input width count
    h_pool: average pooling kernel height count
    w_pool: average pooling kernel width count
    s: stride of average pooling kernel
    p: amount of padding on each of the four input map sides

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
h_in = float("nan")
w_in = float("nan")
h_pool = float("nan")
w_pool = float("nan")
s = float("nan")
p = float("nan")

if len(sys.argv) == 8:
    c_in = int(sys.argv[1])
    h_in = int(sys.argv[2])
    w_in = int(sys.argv[3])
    h_pool = int(sys.argv[4])
    w_pool = int(sys.argv[5])
    s = int(sys.argv[6])
    p = int(sys.argv[7])
else:
    print("Error with inputs.")
    print("Usage: python calc_ops_apool.py <c_in> <h_in> <w_in> <h_pool> <w_pool> <s> <p>")
    exit()

# Code:
h_out = math.floor((h_in + 2 * p - h_pool) / s) + 1
w_out = math.floor((w_in + 2 * p - w_pool) / s) + 1
adds = c_in * h_out * w_out * (h_pool * w_pool - 1)
mults = 0
c_out = c_in
divs = c_in * h_out * w_out

print(int(c_out)) # output channel count
print(int(h_out)) # output height count
print(int(w_out)) # output width count
print(int(adds))  # number of additions performed
print(int(mults))  # number of multiplications performed
print(int(divs))  # number of divisions performed