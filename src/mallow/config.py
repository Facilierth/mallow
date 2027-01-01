from dataclasses import dataclass


@dataclass(frozen=True)
class WindowConfig:
    """Desktop window settings, sizes in pixels."""

    title: str = "Mallow"
    width: int = 600
    height: int = 600


@dataclass(frozen=True)
class AppConfig:
    """All other settings of the application."""

    window: WindowConfig = WindowConfig()
    body: BodyConfig = BodyConfig()
