from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QVBoxLayout,
    QWidget,
)

from src.config.defaults import SimulationConfig
from src.render.multi_view_canvas import MultiViewCanvas
from src.sim.simulation_controller import SimulationController
from src.ui.control_panel import ControlPanel


class CanvasWithLabels(QWidget):
    """Vispy 画布容器，带四个视图标签覆盖层。"""

    def __init__(self, canvas: MultiViewCanvas) -> None:
        super().__init__()
        self.canvas = canvas

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)

        canvas_widget = canvas.native_widget()
        layout.addWidget(canvas_widget)

        self.label_front = self._create_label("前视图")
        self.label_side = self._create_label("侧视图")
        self.label_top = self._create_label("俯视图")
        self.label_main = self._create_label("3D主视图")

        self.labels = {
            "front": self.label_front,
            "side": self.label_side,
            "top": self.label_top,
            "main": self.label_main,
        }

        for label in self.labels.values():
            label.setParent(canvas_widget)
            label.show()

        self._position_labels()

    def _create_label(self, text: str) -> QLabel:
        """创建左上角标签。"""
        label = QLabel(text)
        label.setStyleSheet(
            "QLabel { "
            "  color: #a8dadc; "
            "  font-size: 14px; "
            "  font-weight: bold; "
            "  background-color: rgba(16, 20, 29, 200); "
            "  padding: 4px 8px; "
            "  border-radius: 4px; "
            "}"
        )
        label.setFixedSize(label.sizeHint())
        return label

    def _position_labels(self) -> None:
        """根据四视图网格布局定位标签。"""
        canvas_widget = self.canvas.native_widget()
        if not canvas_widget or not canvas_widget.geometry().isValid():
            return

        w = canvas_widget.width()
        h = canvas_widget.height()
        margin = 14

        self.labels["front"].move(margin, margin)
        self.labels["side"].move(w // 2 + margin, margin)
        self.labels["top"].move(margin, h // 2 + margin)
        self.labels["main"].move(w // 2 + margin, h // 2 + margin)

    def resizeEvent(self, event) -> None:
        """重新定位标签在窗口大小改变时。"""
        super().resizeEvent(event)
        self._position_labels()


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("双摆实验室")
        self.resize(1400, 900)

        self.config = SimulationConfig()
        self.controller = SimulationController(self.config)
        self.canvas = MultiViewCanvas()
        self.canvas_container = CanvasWithLabels(self.canvas)
        self.panel = ControlPanel(self.config)

        self._setup_layout()
        self._bind_events()
        self._bootstrap_scene()

    def _setup_layout(self) -> None:
        central = QWidget()
        layout = QHBoxLayout(central)
        layout.setContentsMargins(8, 8, 8, 8)

        layout.addWidget(self.panel)
        layout.addWidget(self.canvas_container, stretch=1)

        self.setCentralWidget(central)

    def _bind_events(self) -> None:
        self.panel.start_clicked.connect(self.controller.start)
        self.panel.pause_clicked.connect(self.controller.pause)
        self.panel.reset_clicked.connect(self._reset_simulation)
        self.controller.frame_ready.connect(self.canvas.update_visuals)

    def _bootstrap_scene(self) -> None:
        anchors, first_bob, second_bob = self.controller.system.joint_positions()
        self.canvas.initialize_visuals(anchors, first_bob, second_bob)

    def _reset_simulation(self, config: SimulationConfig) -> None:
        self.controller.reset(config)
