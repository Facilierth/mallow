from PySide6.QtWidgets import QGraphicsScene

from mallow.config import AppConfig
from mallow.ui.body_item import BodyItem


class MallowScene(QGraphicsScene):
    def __init__(self, config: AppConfig) -> None:
        window = config.window
        super().__init__(0, 0, window.width, window.height)

        body_item = BodyItem(config.body)
        body_item.setPos(window.width / 2, window.height / 2)
        self.addItem(body_item)
