"""
COMPLETE
Estimates Ground Sample Distance for nadir pointing simplified camera model

Usage:
    python est_gsd.py <px_sensor_size_um> <focal_length_cm> <altitude_km>

Inputs:
    px_sensor_size_um: Pixel size of the sensor in micrometers
    focal_length_cm: Focal length of the camera in centimeters
    altitude_km: Altitude of the camera in kilometers

Outputs:
    gsd_m_p_px: Ground Sample Distance in meters per pixel

Written by Dylan Everett
Other Contributors: None
Date: 10/21/26
"""
import sys
import math

# Initialize Inputs
px_sensor_size_um = float('nan') # Pixel size of the sensor in micrometers
focal_length_cm = float('nan') # Focal length of the camera in centimeters
altitude_km = float('nan') # Altitude of the camera in kilometers

if len(sys.argv) == 4:
    px_sensor_size_um = float(sys.argv[1])
    focal_length_cm = float(sys.argv[2])
    altitude_km = float(sys.argv[3])
else:
    print("Error with inputs.")
    print("Usage: python est_gsd.py <px_sensor_size_um> <focal_length_cm> <altitude_km>")
    exit()

# Code
gsd_m_p_px =  (px_sensor_size_um * 1e-6) / (focal_length_cm * 1e-2) * (altitude_km * 1000)

print('{:.3f}'.format(gsd_m_p_px))