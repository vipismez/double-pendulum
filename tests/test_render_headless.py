import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import numpy as np

from src.config.defaults import SimulationConfig
from src.render.multi_view_canvas import MultiViewCanvas


def test_render_canvas_no_display() -> None:
    """Verify MultiViewCanvas can be built without GUI display."""
    config = SimulationConfig(n=3)
    canvas = MultiViewCanvas()

    anchors = np.zeros((3, 3), dtype=np.float64)
    anchors[:, 0] = np.array([-1.6, 0.0, 1.6])

    first_bob = anchors + np.array([0.5, -1.0, 0.0])
    second_bob = first_bob + np.array([0.3, -0.8, 0.0])

    try:
        canvas.initialize_visuals(anchors, first_bob, second_bob)
        print("✓ Canvas initialization passed")
    except Exception as e:
        print(f"✗ Canvas initialization failed: {e}")
        raise

    try:
        canvas.update_visuals(anchors + 0.1, first_bob + 0.05, second_bob + 0.02)
        print("✓ Canvas update passed")
    except Exception as e:
        print(f"✗ Canvas update failed: {e}")
        raise


if __name__ == "__main__":
    test_render_canvas_no_display()
    print("\n✅ All render layer tests passed!")
