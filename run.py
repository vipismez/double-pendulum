#!/usr/bin/env python
"""Launch script for Double Pendulum Lab."""
import sys
from pathlib import Path

if __name__ == "__main__":
    root = Path(__file__).parent
    sys.path.insert(0, str(root))

    from src.app.main import run

    sys.exit(run())
