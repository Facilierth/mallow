import logging
import sys

from PySide6.QtWidgets import QApplication

from mallow.config import AppConfig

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
        pass
