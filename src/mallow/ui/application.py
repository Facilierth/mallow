import logging
import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QGraphicsView

from mallow.config import AppConfig
from mallow.ui.scene import MallowScene

logger = logging.getLogger(__name__)


class MallowApplication:
    """Owns the application and shows mallow's window."""

    def __init__(self, config: AppConfig) -> None:
        self._config = config
        self._qt_application = QApplication(sys.argv)
        self._qt_application.setApplicationName(config.window.title)

    def run(self) -> int:
        """Show the window and block until it closes.

        Returns:
            The exit code of the Qt event loop.
        """
        scene = MallowScene(self._config)
        view = self._create_view(scene)
        view.show()
        logger.info("Mallow window shown")
        return self._qt_application.exec()

    def _create_view(self, scene: MallowScene) -> QGraphicsView:
        window = self._config.window
        view = QGraphicsView(scene)
        view.setWindowTitle(window.title)
        view.setFixedSize(window.width, window.height)

        view.setWindowFlag(Qt.WindowType.FramelessWindowHint)
        view.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint)
        view.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        view.setStyleSheet("background: transparent;")
        view.setFrameShape(QGraphicsView.Shape.NoFrame)

        scroll_off = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        view.setHorizontalScrollBarPolicy(scroll_off)
        view.setVerticalScrollBarPolicy(scroll_off)
        return view
