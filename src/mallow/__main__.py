"""Entry point: ``python -m mallow``."""

import logging
import sys

from mallow.config import AppConfig
from mallow.ui.application import MallowApplication


def main() -> None:
    """
    Configure logging, run the application and exit with
    its cool and totally not failing exit code.
    """
    logging.basicConfig(level=logging.INFO)
    application = MallowApplication(AppConfig())
    sys.exit(application.run())


if __name__ == "__main__":
    main()
