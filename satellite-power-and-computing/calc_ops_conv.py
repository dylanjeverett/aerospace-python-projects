"""
COMPLETE
Determines Output Shape and Operation Count of a Convolution Layer

Usage:
    python calc_ops_conv.py <c_in> <h_in> <w_in> <n_filt> <h_filt> <w_filt> <s> <p>

Inputs:
    c_in: input channel count
    h_in: input height count
    w_in: input width count
    n_filt: number of filters in the convolution layer
    h_filt: filter height count
    w_filt: filter width count
    s: stride of convolution filters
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
n_filt = float("nan")
h_filt = float("nan")
w_filt = float("nan")
s = float("nan")
p = float("nan")

if len(sys.argv) == 9:
    c_in = int(sys.argv[1])
    h_in = int(sys.argv[2])
    w_in = int(sys.argv[3])
    n_filt = int(sys.argv[4])
    h_filt = int(sys.argv[5])
    w_filt = int(sys.argv[6])
    s = int(sys.argv[7])
    p = int(sys.argv[8])
else:
    print("Error with inputs.")
    print("Usage: python calc_ops_conv.py <c_in> <h_in> <w_in> <n_filt> <h_filt> <w_filt> <s> <p>")
    exit()

# Code:
h_out = math.floor((h_in + 2 * p - h_filt) / s) + 1
w_out = math.floor((w_in + 2 * p - w_filt) / s) + 1
mults = n_filt * h_out * w_out * c_in * h_filt * w_filt
adds = n_filt * h_out * w_out * c_in * h_filt * w_filt
c_out = n_filt
divs = 0

print(int(c_out)) # output channel count
print(int(h_out)) # output height count
print(int(w_out)) # output width count
print(int(adds))  # number of additions performed
print(int(mults))  # number of multiplications performed
print(int(divs))  # number of divisions performed