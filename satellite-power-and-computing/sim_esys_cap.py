"""
COMPLETE
Simulates a small-satellite energy system that harvests 
solar energy and buffers the energy in a capacitor.

Usage:
    python sim_esys_cap.py <sa_m2> <eff> <vmp> <c_f> <esr_ohm> <q0_c> <p_on_w> <vhi> <vlo> <dt_s> <dur_s> </log_dir>

Inputs:
    sa_m2: Active solar cell surface area (m^2)
    eff: Solar cell efficiency (0-1)
    vmp: Solar array maximum power voltage (V)
    c_f: Energy buffer capacitence (F)
    esr_ohm: Equivalent series resistance of the capacitor (Ω)
    q0_c: Initial charge on the capacitor (C)
    p_on_w: Power consumption when on (W)
    vhi: High voltage threshold (V)
    vlo: Low voltage threshold (V)
    dt_s: Time step for simulation (s)
    dur_s: Total simulation duration (s)
    log_dir: Directory to write log files

Outputs:


Written by Dylan Everett
Other Contributors: None
Date: 10/7/26
"""
import sys
import math
import os
import csv

# Initialize Inputs
sa_m2 = float('nan') # Active solar cell surface area (m^2)
eff = float('nan') # Solar cell efficiency (0-1)   
vmp = float('nan') # Solar array maximum power voltage (V)
c_f = float('nan') # Energy buffer capacitence (F)
esr_ohm = float('nan') # Equivalent series resistance of the capacitor (Ω)
q0_c = float('nan') # Initial charge on the capacitor (C)
p_on_w = float('nan') # Power consumption when on (W)
vhi = float('nan') # High voltage threshold (V)
vlo = float('nan') # Low voltage threshold (V)
dt_s = float('nan') # Time step for simulation (s)
dur_s = float('nan') # Total simulation duration (s)
log_dir = "" # Directory to write log files

if len(sys.argv) == 13:
    sa_m2 = float(sys.argv[1])
    eff = float(sys.argv[2])
    vmp = float(sys.argv[3])
    c_f = float(sys.argv[4])
    esr_ohm = float(sys.argv[5])
    q0_c = float(sys.argv[6])
    p_on_w = float(sys.argv[7])
    vhi = float(sys.argv[8])
    vlo = float(sys.argv[9])
    dt_s = float(sys.argv[10])
    dur_s = float(sys.argv[11])
    log_dir = sys.argv[12]
else:
    print("Error with inputs.")
    print("Usage: python sim_esys_cap.py <sa_m2> <eff> <vmp> <c_f> <esr_ohm> <q0_c> <p_on_w> <vhi> <vlo> <dt_s> <dur_s> </log_dir>")
    exit()

# Constants
IRR_W_M2 = 1366.1 # Incident irradiance in LEO (W/m^2)

# Functions
def calc_solar_current(irr_w_m2, sa_m2, eff, vmp):
    return (irr_w_m2 * sa_m2 * eff) / vmp
def calc_node_discr(q_c, c_f, i_a, esr_ohm, power_w):
    return (q_c / c_f + i_a * esr_ohm)**2 - 4 * power_w * esr_ohm
def calc_node_voltage(disc, q_c, c_f, i_a, esr_ohm):
    return (q_c / c_f + i_a * esr_ohm + math.sqrt(disc)) / 2

# Simulation
t_s = 0.0
imp_a = calc_solar_current(IRR_W_M2, sa_m2, eff, vmp)
i1_a = imp_a
qt_c = q0_c
p_mode_w = 0.0
node_discr = calc_node_discr(qt_c, c_f, i1_a, esr_ohm, p_mode_w)
if node_discr < 0.0:
    p_mode_w = 0.0
    node_discr = calc_node_discr(qt_c, c_f, i1_a, esr_ohm, p_mode_w)
node_v = calc_node_voltage(node_discr, qt_c, c_f, i1_a, esr_ohm)
if vmp <= node_v and i1_a > 0.0:
    i1_a = 0.0
if node_v <= vlo and p_mode_w != 0.0:
    p_mode_w = 0.0

log_node_v = [[t_s, node_v]]
log_buff_v = [[t_s, qt_c/c_f]]
log_states = [[t_s, 'OFF']]

while log_node_v[-1][0] < dur_s:
    t_s += dt_s
    i3_a = p_mode_w / node_v
    qt_c += (i1_a - i3_a) * dt_s
    if qt_c < 0.0:
        qt_c = 0.0
    i1_a = calc_solar_current(IRR_W_M2, sa_m2, eff, vmp)
    if p_mode_w == 0.0 and node_v >= vhi:
        p_mode_w = p_on_w
        log_states.append([t_s, 'VHI'])
    node_discr = calc_node_discr(qt_c, c_f, i1_a, esr_ohm, p_mode_w)
    if node_discr < 0.0:
        p_mode_w = 0.0
        node_discr = calc_node_discr(qt_c, c_f, i1_a, esr_ohm, p_mode_w)
        log_states.append([t_s, 'power too high'])
    node_v = calc_node_voltage(node_discr, qt_c, c_f, i1_a, esr_ohm)
    if vmp <= node_v and i1_a > 0.0:
        i1_a = 0.0
        log_states.append([t_s, 'node voltage too high'])
    if node_v <= vlo and p_mode_w != 0.0:
        p_mode_w = 0.0
        log_states.append([t_s, 'VLO'])

    log_node_v.append([t_s, node_v])
    log_buff_v.append([t_s, qt_c/c_f])

os.makedirs(log_dir, exist_ok=True)

with open(os.path.join(log_dir, "log-node-v.csv"), "w", newline="") as ofile:
    csvwriter = csv.writer(ofile)
    csvwriter.writerow(["t_s", "Node Voltage (V)"])
    for e in log_node_v:
        csvwriter.writerow(['{:.9f}'.format(e[0]), '{:.9f}'.format(e[1])])

with open(os.path.join(log_dir, "log-buff-v.csv"), "w", newline="") as ofile:
    csvwriter = csv.writer(ofile)
    csvwriter.writerow(["t_s", "Buffer Voltage (V)"])
    for e in log_buff_v:
        csvwriter.writerow(['{:.9f}'.format(e[0]), '{:.9f}'.format(e[1])])

with open(os.path.join(log_dir, "log-states.csv"), "w", newline="") as ofile:
    csvwriter = csv.writer(ofile)
    csvwriter.writerow(["t_s", "State"])
    for e in log_states:
        csvwriter.writerow(['{:.9f}'.format(e[0]), e[1]])
