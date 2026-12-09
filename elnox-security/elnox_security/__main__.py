"""Run the standalone security CLI without importing the elnox host."""
from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
