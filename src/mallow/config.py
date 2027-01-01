from dataclasses import dataclass


@dataclass(frozen=True)
class WindowConfig:
    """Desktop window settings, sizes in pixels."""

    title: str = "Mallow"
    width: int = 600
    height: int = 600


@dataclass(frozen=True)
class BodyConfig:
    """Appearance of the body."""

    diameter: float = 100.0
    color: str = "#B033C6"


@dataclass(frozen=True)
class AppConfig:
    """All other settings of the application."""

    window: WindowConfig = WindowConfig()
    body: BodyConfig = BodyConfig()
