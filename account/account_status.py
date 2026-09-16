"""This module defines the AccountStatus enumeration."""

from enum import Enum

__author__ = "Ray Hong"
__version__ = "1.0.0"


class AccountStatus(Enum):
    """Represents the status of a bank account."""

    INACTIVE: int = 0
    """Inactive Status"""

    ACTIVE: int = 1
    """Active Status"""

    SUSPENDED: int = 2
    """Suspended Status"""

    CLOSED: int = 3
    """Closed Status"""
