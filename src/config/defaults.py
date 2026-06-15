from dataclasses import dataclass


@dataclass
class SimulationConfig:
    n: int = 8
    length: float = 1.0
    mass: float = 1.0
    gravity: float = 9.81
    dt: float = 0.005
    physics_hz: int = 120
    render_hz: int = 60
    theta1_deg: float = 120.0
    theta2_start_deg: float = 120.0
    theta2_step_deg: float = 0.5

    @property
    def physics_substeps_per_render(self) -> int:
        return max(1, self.physics_hz // self.render_hz)
