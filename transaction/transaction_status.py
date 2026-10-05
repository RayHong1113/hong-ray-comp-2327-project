"""This module defines the TransactionStatus enumeration."""

from enum import Enum

class TransactionStatus(Enum):
    """The TransactionStatus enumeration represents the statuses of a transaction."""

    PENDING = 0
    """Represent status is pending"""

    PROCESSED = 1
    """Represent status is processed"""

    FAILED = 2
    """Represent status is failed"""
