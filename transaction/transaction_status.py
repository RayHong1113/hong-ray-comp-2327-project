"""This module defines the TransactionStatus enumeration."""

from enum import Enum

__author__ = "Ray Hong"
__version__ = "1.0.0"


class TransactionStatus(Enum):
    """The TransactionStatus enumeration represents the 
        statuses of a transaction."""

    PENDING = 1
    """Represent status is pending"""

    PROCESSED = 2
    """Represent status is processed"""

    FAILED = 3
    """Represent status is failed"""
