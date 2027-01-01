from PySide6.QtGui import QBrush, QColor
from PySide6.QtWidgets import QGraphicsEllipseItem

from mallow.config import BodyConfig


class BodyItem(QGraphicsEllipseItem):
    def __init__(self, config: BodyConfig) -> None:
        radius = config.diameter / 2
        super().__init__(-radius, -radius, config.diameter, config.diameter)
        self.setBrush(QBrush(QColor(config.color)))
