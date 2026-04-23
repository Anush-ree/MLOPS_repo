"""my_project.

A short description of the project.
"""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("MLOPS_repo")
except PackageNotFoundError:
    __version__ = "0.0.0+unknown"

__author__ = "Amushree"
__email__ = "abachhav@depaul.edu"

__all__ = ["__version__", "__author__", "__email__"]
