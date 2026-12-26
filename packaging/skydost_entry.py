"""PyInstaller entry point for SkyDost.exe.

Kept outside src/ so the source ZIP install path is unchanged.
Run by the GitHub Actions workflow in .github/workflows/build-windows-exe.yml.
"""
import sys

from skydost.cli import main

if __name__ == "__main__":
    sys.exit(main())
