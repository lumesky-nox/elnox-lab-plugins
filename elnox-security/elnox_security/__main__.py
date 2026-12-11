"""Run the standalone security CLI without importing Elnox."""
from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
