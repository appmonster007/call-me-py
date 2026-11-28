"""``python -m beacon``: run the command-line front end."""
from __future__ import annotations

import sys

from .cli import main

sys.exit(main())
