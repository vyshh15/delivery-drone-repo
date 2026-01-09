import time
from pymavlink import mavutil

# ===========================
# 🔧 CONFIGURATION SECTION
# ===========================

SERVO_CHANNEL = 9          # AUX output on Cube Orange
TOTAL_PARTITIONS = 10     # total slots on plate (360° / 36° = 10)
ACTIVE_SLOTS = 7          # how many actually contain aid packets
START_OFFSET_DEG = 0      # angle of first packet relative to servo 0°

SERVO_MIN_PWM = 1000      # servo 0°
SERVO_MAX_PWM = 2000      # servo 180°

SETTLE_TIME = 2           # seconds for plate to settle after rotation

# ===========================
# ⚙️ Derived values
# ===========================

DEGREE_PER_SLOT = 360 / TOTAL_PARTITIONS
PWM_PER_DEGREE = (SERVO_MAX_PWM - SERVO_MIN_PWM) / 180

current_drop_index = 0


# ===========================
# 🔄 Utility functions
# ===========================

def degree_to_pwm(deg):
    """
    Convert a rotation degree into servo PWM
    """
    return int(SERVO_MIN_PWM + (deg * PWM_PER_DEGREE))


def get_drop_angle(index):
    """
    Calculate the rotation angle for the given packet index
    """
    return START_OFFSET_DEG + (index * DEGREE_PER_SLOT)


# ===========================
# 📦 Drop one packet
# ===========================

def drop_one_packet(vehicle):
    global current_drop_index

    if current_drop_index >= ACTIVE_SLOTS:
        print("All aid packets already delivered")
        return

    angle = get_drop_angle(current_drop_index)
    pwm = degree_to_pwm(angle)

    print(f"Dropping packet {current_drop_index + 1}")
    print(f"Rotating to {angle:.1f}°  →  PWM {pwm}")

    master = None
    try:
        master = getattr(vehicle, "_master", None)
    except Exception:
        master = None

    if master is None:
        # No vehicle connection available; simulate the servo action for local testing
        print("No vehicle connection; simulating servo command")
    else:
        try:
            master.mav.command_long_send(
                getattr(master, "target_system", 0),
                getattr(master, "target_component", 0),
                mavutil.mavlink.MAV_CMD_DO_SET_SERVO,
                0,
                SERVO_CHANNEL,
                pwm,
                0, 0, 0, 0, 0
            )
        except Exception as e:
            print(f"Warning: failed to send servo command: {e}")

    current_drop_index += 1
    time.sleep(SETTLE_TIME)


# ===========================
# 📦 Drop all packets (optional)
# ===========================

def drop_all_packets(vehicle):
    while current_drop_index < ACTIVE_SLOTS:
        drop_one_packet(vehicle)
