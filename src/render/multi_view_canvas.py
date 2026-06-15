from __future__ import annotations

import numpy as np
from vispy import scene
from vispy.color import Color


class MultiViewCanvas:
    def __init__(self) -> None:
        self.canvas = scene.SceneCanvas(keys="interactive", bgcolor="#10141d", show=False)
        self.grid = self.canvas.central_widget.add_grid(margin=6)

        self.view_front = self.grid.add_view(row=0, col=0, border_color="#2e3a4d")
        self.view_side = self.grid.add_view(row=0, col=1, border_color="#2e3a4d")
        self.view_top = self.grid.add_view(row=1, col=0, border_color="#2e3a4d")
        self.view_main = self.grid.add_view(row=1, col=1, border_color="#4b5f82")

        self._build_scene(self.view_front.scene)
        self._build_scene(self.view_side.scene)
        self._build_scene(self.view_top.scene)
        self._build_scene(self.view_main.scene)

        self._add_labels()
        self._configure_cameras()

    def native_widget(self):
        self.canvas.create_native()
        return self.canvas.native

    def _build_scene(self, parent) -> None:
        scene.visuals.XYZAxis(parent=parent)

    def _add_labels(self) -> None:
        """标签由主窗口在 Qt 层面添加。"""
        pass

    def _configure_cameras(self) -> None:
        # 前视图：从正前方看（沿 -Z 轴），观察 X-Y 平面中摆的运动
        self.view_front.camera = scene.cameras.TurntableCamera(
            fov=0.0,
            azimuth=0.0,
            elevation=0.0,
            distance=10.0,
            up="+y",
        )
        self.view_front.camera.interactive = False

        # 侧视图：从侧边看（沿 -X 轴），观察 Z-Y 平面中摆的垂直运动和一字排开
        self.view_side.camera = scene.cameras.TurntableCamera(
            fov=0.0,
            azimuth=90.0,
            elevation=0.0,
            distance=10.0,
            up="+y",
        )
        self.view_side.camera.interactive = False

        # 俯视图：从上往下看（沿 -Y 轴），观察 X-Z 平面中摆的一字排开分布
        self.view_top.camera = scene.cameras.TurntableCamera(
            fov=0.0,
            azimuth=0.0,
            elevation=90.0,
            distance=10.0,
            up="+z",
        )
        self.view_top.camera.interactive = False

        self.view_main.camera = scene.cameras.TurntableCamera(
            fov=45.0,
            azimuth=35.0,
            elevation=20.0,
            distance=10.0,
            up="+y",
        )

    def initialize_visuals(self, anchors: np.ndarray, first_bob: np.ndarray, second_bob: np.ndarray) -> None:
        self.suspension_lines = []
        self.rods_upper = []
        self.rods_lower = []
        self.bobs_first = []
        self.bobs_second = []
        self.anchor_points = []

        views = [self.view_front, self.view_side, self.view_top, self.view_main]
        for view in views:
            suspension = scene.visuals.Line(
                    pos=self._stack_segments(anchors, first_bob),
                connect="segments",
                color=Color("#999999"),
                width=1.5,
                parent=view.scene,
            )
            rods_upper = scene.visuals.Line(
                pos=self._stack_segments(anchors, first_bob),
                connect="segments",
                color=Color("#7db4ff"),
                width=2.0,
                parent=view.scene,
            )
            rods_lower = scene.visuals.Line(
                pos=self._stack_segments(first_bob, second_bob),
                connect="segments",
                color=Color("#f2b56b"),
                width=2.0,
                parent=view.scene,
            )
            bobs_first = scene.visuals.Markers(parent=view.scene)
            bobs_second = scene.visuals.Markers(parent=view.scene)
            anchors_m = scene.visuals.Markers(parent=view.scene)

            bobs_first.set_data(first_bob, face_color="#6ea8fe", size=8)
            bobs_second.set_data(second_bob, face_color="#ff9f43", size=10)
            anchors_m.set_data(anchors, face_color="#e0e6f0", size=6)

            self.suspension_lines.append(suspension)
            self.rods_upper.append(rods_upper)
            self.rods_lower.append(rods_lower)
            self.bobs_first.append(bobs_first)
            self.bobs_second.append(bobs_second)
            self.anchor_points.append(anchors_m)

        self._auto_scale(anchors, second_bob)

    def update_visuals(self, anchors: np.ndarray, first_bob: np.ndarray, second_bob: np.ndarray) -> None:
        suspension = self._stack_segments(anchors, first_bob)
        upper = self._stack_segments(anchors, first_bob)
        lower = self._stack_segments(first_bob, second_bob)
        for i in range(4):
            self.suspension_lines[i].set_data(pos=suspension)
            self.rods_upper[i].set_data(pos=upper)
            self.rods_lower[i].set_data(pos=lower)
            self.bobs_first[i].set_data(first_bob, face_color="#6ea8fe", size=8)
            self.bobs_second[i].set_data(second_bob, face_color="#ff9f43", size=10)
            self.anchor_points[i].set_data(anchors, face_color="#e0e6f0", size=6)

        self.canvas.update()

    def _stack_segments(self, start_points: np.ndarray, end_points: np.ndarray) -> np.ndarray:
        stacked = np.empty((start_points.shape[0] * 2, 3), dtype=np.float64)
        stacked[0::2] = start_points
        stacked[1::2] = end_points
        return stacked

    def _auto_scale(self, anchors: np.ndarray, second_bob: np.ndarray) -> None:
        x_min = min(np.min(anchors[:, 0]), np.min(second_bob[:, 0])) - 1.0
        x_max = max(np.max(anchors[:, 0]), np.max(second_bob[:, 0])) + 1.0
        y_min = min(np.min(anchors[:, 1]), np.min(second_bob[:, 1])) - 1.0
        y_max = max(np.max(anchors[:, 1]), np.max(second_bob[:, 1])) + 1.0

        center = ((x_min + x_max) / 2.0, (y_min + y_max) / 2.0, 0.0)
        span = max(x_max - x_min, y_max - y_min)

        for view in [self.view_front, self.view_side, self.view_top, self.view_main]:
            view.camera.center = center
            view.camera.scale_factor = max(3.0, span)
