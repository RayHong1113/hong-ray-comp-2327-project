"""
This module is the unittest of LoggingListener class.
"""

from decimal import Decimal
import io
import unittest
from unittest.mock import patch
import transaction
from events.logging_listener import LoggingListener
from account import Client, BankAccount, AccountStatus

__author__ = "Ray Hong"
__version__ = "1.0.0"


class TestLoggingListener(unittest.TestCase):
    """Unit test for the LoggingListener class."""

    def setUp(self):
        """Set up test fixtures."""

        # Create a LoggingListener instance for testing
        self.listener = LoggingListener()

        # Create sample client, account, and transaction for testing
        self.client = Client(1, "Ray Hong", "rayhong1113@gmail.com")
        self.account = BankAccount(
            135212, Decimal("1000"), self.client, AccountStatus.ACTIVE
        )
        self.transaction = transaction.CreditCardTransaction(
            "10001",
            Decimal("100"),
            self.account,
            "c13d9c63-d8c3-4876-a00c-81ab7c3ff1fc"
        )

    def test_update_sender_not_transaction_raises_type_error(self):
        """Test that update raises TypeError when sender is not a
        Transaction.
        """

        # Arrange
        invalid_sender = "I am a string, not a Transaction."
        expected_message = "sender must be a Transaction type."

        # Act
        with self.assertRaises(TypeError) as context:
            self.listener.update(invalid_sender)

        # Assert
        self.assertEqual(str(context.exception), expected_message)

    def test_update_sender_transaction_prints_expected_output(self):
        """Test that update prints the expected output when sender is a
        Transaction.
        """

        # Arrange
        expected_output = (
            f"TRANSACTION PROCESSED\n"
            f"{'=' * 80}\n"
            f"{self.transaction}\n"
            f"{'-' * 80}\n"
        )

        # Act
        with patch("sys.stdout", new=io.StringIO()) as fake_out:
            self.listener.update(self.transaction)
            actual_output = fake_out.getvalue()

        # Assert
        self.assertEqual(expected_output, actual_output)
