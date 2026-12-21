import subprocess
import sys
import math
from datetime import datetime, timedelta

def run_tle_to_eci(tle_path, dt):
    cmd = [
        sys.executable, "tle_ymdhms_to_eci.py",
        tle_path,
        str(dt.year), str(dt.month), str(dt.day),
        str(dt.hour), str(dt.minute), str(dt.second)
    ]
    out = subprocess.check_output(cmd).decode().strip().split()
    return float(out[0]), float(out[1]), float(out[2])

def run_sun_vector(dt):
    cmd = [
        sys.executable, "eci_sun_vector.py",
        str(dt.year), str(dt.month), str(dt.day),
        str(dt.hour), str(dt.minute), str(dt.second)
    ]
    out = subprocess.check_output(cmd).decode().strip().split()
    return float(out[0]), float(out[1]), float(out[2])

def run_fraction_visible(sat, sun):
    cmd = [
        sys.executable, "sun_frac_visible.py",
        str(sat[0]), str(sat[1]), str(sat[2]),
        str(sun[0]), str(sun[1]), str(sun[2])
    ]
    out = subprocess.check_output(cmd).decode().strip()
    return float(out)

def main():
    if len(sys.argv) != 8:
        print("Usage: python seconds_until_penumbra.py <tle.txt> <yr> <mon> <day> <hr> <min> <sec>")
        sys.exit(1)

    tle_path = sys.argv[1]
    yr, mon, day, hr, mn, sec = map(int, sys.argv[2:8])
    t0 = datetime(yr, mon, day, hr, mn, sec)

    # Compute initial fraction
    sat0 = run_tle_to_eci(tle_path, t0)
    sun0 = run_sun_vector(t0)
    f0 = run_fraction_visible(sat0, sun0)

    print(f"Initial fraction visible: {f0:.6f}")

    # If already in penumbra
    if f0 != 0.0 and f0 != 1.0:
        print("Sat already in penumbra at t0.")
        print("Seconds until penumbra: 0")
        return

    # Step forward until penumbra
    dt = t0
    seconds = 0

    while True:
        seconds += 1
        dt = t0 + timedelta(seconds=seconds)

        sat = run_tle_to_eci(tle_path, dt)
        sun = run_sun_vector(dt)
        f = run_fraction_visible(sat, sun)

        if f != 0.0 and f != 1.0:
            print(f"Sat enters penumbra at: {dt.isoformat()} UTC")
            print(f"Seconds after t0: {seconds}")
            break

if __name__ == "__main__":
    main()
