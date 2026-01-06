# Delivery Drone

Minimal scaffold for a delivery drone mission controller.

Files
- `delivery_drone/main.py` — mission controller (stubbed behavior)
- `delivery_drone/connect_cube.py` — vehicle connection helper (lazy imports)
- `delivery_drone/takeoff.py` — arm and takeoff helper
- `delivery_drone/goto_target.py` — navigation helper
- `delivery_drone/payload_drop.py` — payload release
- `delivery_drone/receive_target.py` — read target coordinates
- `delivery_drone/mission_state.py` — mission state enum
- `requirements.txt` — runtime dependencies

Quick run (stub mode):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip setuptools wheel
pip install -r delivery_drone/requirements.txt
python delivery_drone/main.py
```

Note: `dronekit` is incompatible with Python 3.13 in many cases. For
full autopilot integration, create the virtualenv with Python 3.9 (via
`pyenv` or `conda`) before installing requirements.
