from __future__ import annotations

import numpy as np


class DoublePendulumPhysics:
    """Vectorized ideal double-pendulum dynamics with equal masses and lengths."""

    def __init__(self, length: float, gravity: float) -> None:
        self.length = length
        self.gravity = gravity

    def derivatives(self, state: np.ndarray) -> np.ndarray:
        theta1 = state[:, 0]
        theta2 = state[:, 1]
        omega1 = state[:, 2]
        omega2 = state[:, 3]

        delta = theta1 - theta2
        sin_delta = np.sin(delta)
        cos_delta = np.cos(delta)

        denominator = 2.0 - cos_delta * cos_delta
        denominator = np.where(np.abs(denominator) < 1e-9, 1e-9, denominator)

        g_over_l = self.gravity / self.length

        alpha1 = (
            -g_over_l * (2.0 * np.sin(theta1) - np.sin(theta2) * cos_delta)
            - sin_delta * (omega2 * omega2 + omega1 * omega1 * cos_delta)
        ) / denominator

        alpha2 = (
            2.0
            * sin_delta
            * (
                omega1 * omega1
                + g_over_l * np.cos(theta1)
                + omega2 * omega2 * cos_delta
            )
        ) / denominator

        return np.column_stack((omega1, omega2, alpha1, alpha2))

    def rk4_step(self, state: np.ndarray, dt: float) -> np.ndarray:
        k1 = self.derivatives(state)
        k2 = self.derivatives(state + 0.5 * dt * k1)
        k3 = self.derivatives(state + 0.5 * dt * k2)
        k4 = self.derivatives(state + dt * k3)

        next_state = state + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        next_state[:, :2] = (next_state[:, :2] + np.pi) % (2.0 * np.pi) - np.pi
        return next_state
