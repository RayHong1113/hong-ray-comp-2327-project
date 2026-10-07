"""
This module is the unittest of account_status.
"""

import unittest
from account.account_status import AccountStatus

__author__ = "Ray Hong"
__version__ = "1.0.0"


class TestAccountStatus(unittest.TestCase):
    """Unit tests for the AccountStatus enumeration."""

    def test_account_status_values(self):
        """Test the values of the AccountStatus enumeration."""

        self.assertEqual(AccountStatus.INACTIVE.value, 0)
        self.assertEqual(AccountStatus.ACTIVE.value, 1)
        self.assertEqual(AccountStatus.SUSPENDED.value, 2)
        self.assertEqual(AccountStatus.CLOSED.value, 3)


if __name__ == "__main__":
    unittest.main()
