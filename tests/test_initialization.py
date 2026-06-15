import unittest

import numpy as np

from src.config.defaults import SimulationConfig
from src.physics.system_state import PendulumSystem


class TestInitialization(unittest.TestCase):
    def test_theta2_arithmetic_progression(self) -> None:
        config = SimulationConfig(n=5, theta1_deg=100.0, theta2_start_deg=10.0, theta2_step_deg=2.0)
        system = PendulumSystem(config)

        theta2 = np.rad2deg(system.current.state[:, 1])
        expected = np.array([10.0, 12.0, 14.0, 16.0, 18.0])
        np.testing.assert_allclose(theta2, expected, atol=1e-8)


if __name__ == "__main__":
    unittest.main()
