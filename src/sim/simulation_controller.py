from __future__ import annotations

from PySide6.QtCore import QObject, QTimer, Signal

from src.config.defaults import SimulationConfig
from src.physics.double_pendulum import DoublePendulumPhysics
from src.physics.system_state import PendulumSystem


class SimulationController(QObject):
    frame_ready = Signal(object, object, object)

    def __init__(self, config: SimulationConfig) -> None:
        super().__init__()
        self.config = config
        self.system = PendulumSystem(config)
        self.physics = DoublePendulumPhysics(config.length, config.gravity)
        self.running = False

        self.timer = QTimer(self)
        self.timer.setInterval(max(1, int(1000 / config.render_hz)))
        self.timer.timeout.connect(self._tick)

    def start(self) -> None:
        self.running = True
        self.timer.start()

    def pause(self) -> None:
        self.running = False

    def reset(self, config: SimulationConfig) -> None:
        self.config = config
        self.system.reset(config)
        self.physics = DoublePendulumPhysics(config.length, config.gravity)
        self.timer.setInterval(max(1, int(1000 / config.render_hz)))
        anchors, first_bob, second_bob = self.system.joint_positions()
        self.frame_ready.emit(anchors, first_bob, second_bob)

    def _tick(self) -> None:
        if not self.running:
            return

        for _ in range(self.config.physics_substeps_per_render):
            self.system.current.state = self.physics.rk4_step(
                self.system.current.state,
                self.config.dt,
            )

        anchors, first_bob, second_bob = self.system.joint_positions()
        self.frame_ready.emit(anchors, first_bob, second_bob)
