import unittest

import numpy as np

from src.config.defaults import SimulationConfig
from src.physics.double_pendulum import DoublePendulumPhysics
from src.physics.system_state import PendulumSystem
from src.sim.simulation_controller import SimulationController


class TestIntegration(unittest.TestCase):
    def test_simulation_controller_init(self) -> None:
        config = SimulationConfig(n=2)
        controller = SimulationController(config)
        self.assertIsNotNone(controller.system)
        self.assertIsNotNone(controller.physics)

    def test_controller_step(self) -> None:
        config = SimulationConfig(n=3, dt=0.005)
        controller = SimulationController(config)
        controller.running = True

        anchors1, bob1_1, bob2_1 = controller.system.joint_positions()
        controller._tick()
        anchors2, bob1_2, bob2_2 = controller.system.joint_positions()

        self.assertFalse(np.array_equal(bob1_1, bob1_2))
        self.assertFalse(np.array_equal(bob2_1, bob2_2))

    def test_system_joint_positions(self) -> None:
        config = SimulationConfig(n=4, length=1.0)
        system = PendulumSystem(config)

        anchors, first_bob, second_bob = system.joint_positions()

        self.assertEqual(anchors.shape, (4, 3))
        self.assertEqual(first_bob.shape, (4, 3))
        self.assertEqual(second_bob.shape, (4, 3))


if __name__ == "__main__":
    unittest.main()
