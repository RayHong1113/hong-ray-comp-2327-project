"""
This module is the unittest of Event class.
"""

from decimal import Decimal
import io
import unittest
from unittest.mock import patch
from account import AccountStatus, BankAccount, Client
from events.event import Event
from events.logging_listener import LoggingListener
from transaction import CreditCardTransaction

__author__ = "Ray Hong"
__version__ = "1.0.0"


class TestEvent(unittest.TestCase):
    """Unit test for the Event class."""

    def setUp(self):
        """Set up test fixtures for Event class."""

        self.event = Event()
        self.listener = LoggingListener()

        self.client = Client(1, "Ray Hong", "rayhong1113@gmail.com")
        self.account = BankAccount(
            135212, Decimal("1000"), self.client, AccountStatus.ACTIVE
        )
        self.transaction = CreditCardTransaction(
            "10001",
            Decimal("100"),
            self.account,
            "c13d9c63-d8c3-4876-a00c-81ab7c3ff1fc"
        )

    def test_initialize_new_instance(self):
        """Unit test initialize new Event instance with no listeners."""

        # Arrange & Act
        test_event = Event()

        # Assert
        self.assertEqual([], test_event._Event__listeners)

    def test_add_listener(self):
        """Test that add_listener adds a listener to the list."""

        # Arrange & Act
        self.event.add_listener(self.listener)

        # Assert
        self.assertIn(self.listener, self.event._Event__listeners)

    def test_remove_listener(self):
        """Test that remove_listener removes an existing listener."""

        # Arrange
        self.event.add_listener(self.listener)

        # Act
        self.event.remove_listener(self.listener)

        # Assert
        self.assertNotIn(self.listener, self.event._Event__listeners)

    def test_remove_non_existent_listener(self):
        """Test that remove_listener does not raise an exception when
        removing a listener that is not in the list.
        """

        # Arrange & Act
        self.event.remove_listener(self.listener)

        # Assert
        self.assertEqual([], self.event._Event__listeners)

    def test_notify_with_listener(self):
        """Test that notify invokes update on registered listeners."""

        # Arrange
        self.event.add_listener(self.listener)
        expected_output = (
            f"TRANSACTION PROCESSED\n"
            f"{'=' * 80}\n"
            f"{self.transaction}\n"
            f"{'-' * 80}\n"
        )

        # Act
        with patch("sys.stdout", new=io.StringIO()) as fake_out:
            self.event.notify(self.transaction)
            actual_output = fake_out.getvalue()

        # Assert
        self.assertEqual(expected_output, actual_output)

    def test_notify_without_listeners(self):
        """Test that notify performs no action when there are no
        listeners.
        """

        # Arrange & Act
        with patch("sys.stdout", new=io.StringIO()) as fake_out:
            self.event.notify(self.transaction)
            actual_output = fake_out.getvalue()

        # Assert
        self.assertEqual("", actual_output)
