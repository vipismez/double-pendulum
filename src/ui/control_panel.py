from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QDoubleSpinBox,
    QFormLayout,
    QGroupBox,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from src.config.defaults import SimulationConfig


class ControlPanel(QWidget):
    start_clicked = Signal()
    pause_clicked = Signal()
    reset_clicked = Signal(object)

    def __init__(self, config: SimulationConfig) -> None:
        super().__init__()
        self._config = config
        self.setMinimumWidth(260)
        self._build_ui()

    def _build_ui(self) -> None:
        root = QVBoxLayout(self)

        params_group = QGroupBox("参数设置")
        form = QFormLayout(params_group)

        self.n_box = QSpinBox()
        self.n_box.setRange(1, 20)
        self.n_box.setValue(self._config.n)

        self.theta1_box = QDoubleSpinBox()
        self.theta1_box.setRange(-180.0, 180.0)
        self.theta1_box.setSingleStep(1.0)
        self.theta1_box.setValue(self._config.theta1_deg)

        self.theta2_start_box = QDoubleSpinBox()
        self.theta2_start_box.setRange(-180.0, 180.0)
        self.theta2_start_box.setSingleStep(0.5)
        self.theta2_start_box.setValue(self._config.theta2_start_deg)

        self.theta2_step_box = QDoubleSpinBox()
        self.theta2_step_box.setRange(-30.0, 30.0)
        self.theta2_step_box.setSingleStep(1e-10)
        self.theta2_step_box.setDecimals(10)
        self.theta2_step_box.setValue(self._config.theta2_step_deg)

        self.dt_box = QDoubleSpinBox()
        self.dt_box.setRange(0.001, 0.03)
        self.dt_box.setSingleStep(0.001)
        self.dt_box.setDecimals(3)
        self.dt_box.setValue(self._config.dt)

        form.addRow("摆数 n", self.n_box)
        form.addRow("上摆角度 (度)", self.theta1_box)
        form.addRow("下摆初始角 (度)", self.theta2_start_box)
        form.addRow("下摆步长 (度)", self.theta2_step_box)
        form.addRow("时间步长 dt", self.dt_box)

        root.addWidget(params_group)

        self.start_button = QPushButton("开始")
        self.pause_button = QPushButton("暂停")
        self.reset_button = QPushButton("重置")

        self.start_button.clicked.connect(self.start_clicked.emit)
        self.pause_button.clicked.connect(self.pause_clicked.emit)
        self.reset_button.clicked.connect(self._emit_reset)

        root.addWidget(self.start_button)
        root.addWidget(self.pause_button)
        root.addWidget(self.reset_button)
        root.addStretch(1)

    def _emit_reset(self) -> None:
        new_config = SimulationConfig(
            n=self.n_box.value(),
            length=self._config.length,
            mass=self._config.mass,
            gravity=self._config.gravity,
            dt=self.dt_box.value(),
            physics_hz=self._config.physics_hz,
            render_hz=self._config.render_hz,
            theta1_deg=self.theta1_box.value(),
            theta2_start_deg=self.theta2_start_box.value(),
            theta2_step_deg=self.theta2_step_box.value(),
        )
        self._config = new_config
        self.reset_clicked.emit(new_config)
