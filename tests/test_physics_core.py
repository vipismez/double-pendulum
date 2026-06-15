import unittest

import numpy as np

from src.physics.double_pendulum import DoublePendulumPhysics


class TestPhysicsCore(unittest.TestCase):
    def test_rk4_shape_and_finite(self) -> None:
        physics = DoublePendulumPhysics(length=1.0, gravity=9.81)
        state = np.array([[1.2, 1.1, 0.0, 0.0], [0.9, 0.6, 0.2, -0.1]], dtype=np.float64)

        next_state = physics.rk4_step(state, dt=0.005)

        self.assertEqual(next_state.shape, state.shape)
        self.assertTrue(np.isfinite(next_state).all())


if __name__ == "__main__":
    unittest.main()
