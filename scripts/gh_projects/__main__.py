"""Ponto de entrada para execução via python -m scripts.gh_projects."""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
