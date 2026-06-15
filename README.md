# Double Pendulum Lab (Python Desktop)

Python desktop MVP for double-pendulum visualization.

## Features in this iteration

- Equal-mass, equal-length ideal double pendulum model
- n pendulums in one horizontal row (n configurable, up to 20)
- Initial condition rule:
  - upper arm angle is the same for all pendulums
  - lower arm angle follows arithmetic progression
- Four synchronized views:
  - front view
  - side view
  - top view
  - main 3D view (drag to rotate and zoom)

## Tech stack

- PySide6 (GUI)
- Vispy (GPU rendering)
- NumPy (vectorized physics)

## Install

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python -m src.app.main
```

## Test

```bash
python -m unittest discover -s tests
```

## Notes

- This is the first implementation milestone focused on core simulation loop and multi-view rendering.
- Damping/drag, data export, and advanced chaos analysis are intentionally excluded for MVP scope.
