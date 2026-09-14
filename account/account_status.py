"""This module defines the AccountStatus enumeration."""

from enum import Enum

class AccountStatus(Enum):
    """Represents the status of a bank account."""
    INACTIVE: int = 0
    ACTIVE: int = 1
    SUSPENDED: int = 2
    CLOSED: int = 3
