from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from src.config.defaults import SimulationConfig


@dataclass
class PendulumState:
    state: np.ndarray
    x_offsets: np.ndarray


class PendulumSystem:
    def __init__(self, config: SimulationConfig) -> None:
        self.config = config
        self._spacing = 1.2 * config.length
        self.current = self._initialize_state()

    def _initialize_state(self) -> PendulumState:
        n = self.config.n
        theta1 = np.deg2rad(np.full(n, self.config.theta1_deg, dtype=np.float64))
        theta2 = np.deg2rad(
            self.config.theta2_start_deg
            + self.config.theta2_step_deg * np.arange(n, dtype=np.float64)
        )
        omega1 = np.zeros(n, dtype=np.float64)
        omega2 = np.zeros(n, dtype=np.float64)
        state = np.column_stack((theta1, theta2, omega1, omega2))

        center = (n - 1) * self._spacing * 0.5
        x_offsets = np.arange(n, dtype=np.float64) * self._spacing - center
        return PendulumState(state=state, x_offsets=x_offsets)

    def reset(self, config: SimulationConfig) -> None:
        self.config = config
        self._spacing = 1.6 * config.length
        self.current = self._initialize_state()

    def joint_positions(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        theta1 = self.current.state[:, 0]
        theta2 = self.current.state[:, 1]
        length = self.config.length

        anchors = np.column_stack(
            (
                self.current.x_offsets,
                np.zeros_like(self.current.x_offsets),
                np.zeros_like(self.current.x_offsets),
            )
        )

        first_bob = np.column_stack(
            (
                self.current.x_offsets + length * np.sin(theta1),
                -length * np.cos(theta1),
                np.zeros_like(self.current.x_offsets),
            )
        )

        second_bob = np.column_stack(
            (
                first_bob[:, 0] + length * np.sin(theta2),
                first_bob[:, 1] - length * np.cos(theta2),
                np.zeros_like(self.current.x_offsets),
            )
        )

        return anchors, first_bob, second_bob
