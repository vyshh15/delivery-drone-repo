import time


def arm_and_takeoff(vehicle, altitude):
    """Arm the vehicle and take off to the specified altitude.

    If `dronekit`'s `VehicleMode` is unavailable (import error), this function
    will print a warning and return False so the calling code can continue in
    stub mode.
    """
    try:
        from dronekit import VehicleMode
    except Exception as e:
        print(f"Warning: dronekit.VehicleMode unavailable ({e}); skipping takeoff.")
        return False

    while not vehicle.is_armable:
        time.sleep(1)

    vehicle.mode = VehicleMode("GUIDED")
    while vehicle.mode.name != "GUIDED":
        time.sleep(1)

    vehicle.armed = True
    while not vehicle.armed:
        time.sleep(1)

    vehicle.simple_takeoff(altitude)

    while True:
        if vehicle.location.global_relative_frame.alt >= altitude * 0.95:
            break
        time.sleep(1)

    return True
