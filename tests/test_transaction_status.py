"""
This module is the unittest of TransactionStatus enum.
"""

import unittest
from transaction import TransactionStatus

__author__ = "Ray Hong"
__version__ = "1.0.0"


class TestTransactionStatus(unittest.TestCase):
    """Unit tests for the TransactionStatus enumeration."""

    def test_transaction_status_values(self):
        """Test the values of the TransactionStatus enumeration."""

        self.assertEqual(TransactionStatus.PENDING.value, 1)
        self.assertEqual(TransactionStatus.PROCESSED.value, 2)
        self.assertEqual(TransactionStatus.FAILED.value, 3)
