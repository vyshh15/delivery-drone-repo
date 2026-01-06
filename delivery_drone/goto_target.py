import time


def fly_to(vehicle, lat, lon):
    """Fly the vehicle to the given latitude/longitude.

    If `dronekit.LocationGlobalRelative` is unavailable, the function will
    print a warning and return False so the caller can continue in stub mode.
    """
    try:
        from dronekit import LocationGlobalRelative
    except Exception as e:
        print(f"Warning: dronekit.LocationGlobalRelative unavailable ({e}); skipping fly_to.")
        return False

    target = LocationGlobalRelative(lat, lon, 10)
    vehicle.simple_goto(target)

    while True:
        dist = vehicle.location.global_frame.lat - lat
        if abs(dist) < 0.00001:
            break
        time.sleep(2)

    return True
