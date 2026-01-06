"""Connect to Cube Orange with safe, lazy imports.

This module avoids importing `dronekit` at module import time because some
`dronekit` releases are incompatible with newer Python versions. The
`connect_vehicle` function will attempt to import `dronekit` when called and
fall back to a stub connection if the import fails.
"""

def connect_vehicle(connection_str=None, **connect_kwargs):
    """Attempt to connect to the vehicle using `dronekit.connect`.

    If `dronekit` is unavailable or raises an error, return `None` and print
    a warning so the rest of the program can run in stub mode.
    """
    try:
        from dronekit import connect
    except Exception as e:
        print(f"Warning: dronekit import failed ({e}); using stub connection.")
        return None

    try:
        if connection_str:
            vehicle = connect(connection_str, **connect_kwargs)
        else:
            # Default placeholder; replace with a real connection string if needed
            vehicle = connect('/dev/ttyACM0', baud=115200, wait_ready=True)
        return vehicle
    except Exception as e:
        print(f"Failed to connect to vehicle: {e}")
        return None
