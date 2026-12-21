"""

Calculates maximum acheivable bitrate using Shannon-Hartley theorem

Usage:
    python max_bitrate.py <tx_w> <tx_gain_db> <freq_hz> <dist_km> <rx_gain_db> <n0_j> <bw_hz>

Inputs:
    tx_w: transmitter power (W)
    tx_gain_db: transmitter gain (dBi)
    freq_hz: signal frequency (Hz)
    dist_km: distance (km)
    rx_gain_db: receiver gain (dBi)
    n0_j: noise power spectral density (J or W/Hz))
    bw_hz: bandwidth (Hz)

Outputs:
    r_max: maximum achievable bitrate (bps)

Written by Dylan Everett
Other Contributors: None
Date: 11/18/26
"""
import math
import sys

# Initialize Inputs
tx_w = float("nan")
tx_gain_db = float("nan")
freq_hz = float("nan")
dist_km = float("nan")
rx_gain_db = float("nan")
n0_j = float("nan")
bw_hz = float("nan")

if len(sys.argv) == 8:
    tx_w = float(sys.argv[1])
    tx_gain_db = float(sys.argv[2])
    freq_hz = float(sys.argv[3])
    dist_km = float(sys.argv[4])
    rx_gain_db = float(sys.argv[5])
    n0_j = float(sys.argv[6])
    bw_hz = float(sys.argv[7])
else:
    print("Error with inputs.")
    print("Usage: python max_bitrate.py <tx_w> <tx_gain_db> <freq_hz> <dist_km> <rx_gain_db> <n0_j> <bw_hz>")
    exit()

# Assumptions
l_l_db = -1 # The transmitter to antenna line loss is always -1 dB
l_a_db = 0 # The atmospheric loss is always 0 dB
c_light = 2.99792458e8 # speed of light (m/s)
# The received noise power can be calculated using only the noise spectral density N0 and the bandwidth B

# Code:
dist_m = dist_km * 1000
tx_gain = 10**(tx_gain_db / 10)
rx_gain = 10**(rx_gain_db / 10)
l_l = 10**(l_l_db / 10)
l_a = 10**(l_a_db / 10)
lam = c_light / freq_hz
C = tx_w * l_l * tx_gain * l_a * rx_gain * (lam/(4 * math.pi * dist_m))**2
N = n0_j * bw_hz
r_max = bw_hz * math.log2(1 + C/N)

print(math.floor(r_max))
print(str(math.floor(r_max)/1e6) + " Mbps")