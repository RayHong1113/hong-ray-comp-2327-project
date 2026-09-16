"""
This module is the unittest of bank_account.
"""

import unittest
from account.bank_account import BankAccount
from account.account_status import AccountStatus
from account.client import Client

__author__ = "Ray Hong"
__version__ = "1.0.0"


class TestBankAccountInit(unittest.TestCase):
    """Unit tests for the BankAccount class."""

    def setUp(self):
        """Set up test fixtures."""
        self.owner = Client(1, "Ray Hong", "rayhong1113@gmail.com")

    def test_account_id_less_than_zero(self):
        """Test that initializing a bank account with an ID less than zero raises a ValueError."""
        #Arrange
        invalid_account_id = -1
        expected_message = "account_id must be a value greater than zero."

        #Act & Assert
        with self.assertRaises(ValueError) as context:
            BankAccount(invalid_account_id, 8, self.owner, AccountStatus.ACTIVE)

        self.assertEqual(str(context.exception), expected_message)

    def test_account_id_is_zero(self):
        """Test that initializing a bank account with an ID of zero raises a ValueError."""
        #Arrange
        invalid_account_id = 0
        expected_message = "account_id must be a value greater than zero."

        #Act & Assert
        with self.assertRaises(ValueError) as context:
            BankAccount(invalid_account_id, 8, self.owner, AccountStatus.ACTIVE)

        self.assertEqual(str(context.exception), expected_message)

    def test_initialize_new_instance(self):
        """Test that initializing a bank account with valid parameters 
        does not raise an exception."""
        #Arrange
        valid_account_id = 1
        valid_balance = 100.0
        valid_status = AccountStatus.ACTIVE

        #Act
        bank_account_1 = BankAccount(valid_account_id, valid_balance, self.owner, valid_status)

        #Assert
        self.assertEqual(bank_account_1.account_id, bank_account_1._BankAccount__account_id)
        self.assertEqual(bank_account_1.balance, bank_account_1._BankAccount__balance)
        self.assertEqual(bank_account_1.status, bank_account_1._BankAccount__status)

class TestBankAccountProperties(unittest.TestCase):
    """Unit tests for the properties of the BankAccount class."""

    def setUp(self):
        """Set up test fixtures."""
        self.owner = Client(1, "Ray Hong", "rayhong1113@gmail.com")
        self.bank_account_1 = BankAccount(1, 0, self.owner, AccountStatus.ACTIVE)
        self.expected_account_id = 1
        self.expected_balance = 0
        self.expected_owner = self.owner
        self.expected_status = AccountStatus.ACTIVE

    def test_account_id_property(self):
        """Test the account_id property of the BankAccount class."""
        self.assertEqual(self.bank_account_1.account_id, self.expected_account_id)

    def test_balance_property(self):
        """Test the balance property of the BankAccount class."""
        self.assertEqual(self.bank_account_1.balance, self.expected_balance)

    def test_owner_property(self):
        """Test the owner property of the BankAccount class."""
        self.assertEqual(self.bank_account_1.owner, self.expected_owner)

    def test_status_property(self):
        """Test the status property of the BankAccount class."""
        self.assertEqual(self.bank_account_1.status, self.expected_status)

class TestBankAccountMethods(unittest.TestCase):
    """Unit tests for the methods of the BankAccount class."""

    def setUp(self):
        """Set up test fixtures."""
        self.owner = Client(1, "Ray Hong", "rayhong1113@gmail.com")
        self.bank_account_1 = BankAccount(1, 0.1, self.owner, AccountStatus.ACTIVE)

    def test_update_balance_positive_amount(self):
        """Test the update_balance method of the BankAccount class."""
        #Arrange
        amount = 100.0
        expected_balance = self.bank_account_1.balance + amount

        #Act
        self.bank_account_1.update_balance(amount)

        #Assert
        self.assertEqual(self.bank_account_1.balance, expected_balance)

    def test_update_balance_negative_amount(self):
        """Test the update_balance method of the BankAccount class with a negative amount."""
        #Arrange
        amount = -50.0
        expected_balance = self.bank_account_1.balance + amount

        #Act
        self.bank_account_1.update_balance(amount)

        #Assert
        self.assertEqual(self.bank_account_1.balance, expected_balance)

    def test_deposit_amount_less_than_zero(self):
        """Test that depositing an amount less than zero raises a ValueError."""
        #Arrange
        amount = -100.0
        expected_message = "amount must be a value greater than or equal to zero."

        #Act & Assert
        with self.assertRaises(ValueError) as context:
            self.bank_account_1.deposit(amount)

        self.assertEqual(str(context.exception), expected_message)

    def test_increase_balance_by_amount(self):
        """Test that depositing a valid amount increases the balance."""
        #Arrange
        amount = 100.0
        expected_balance = self.bank_account_1.balance + amount

        #Act
        self.bank_account_1.deposit(amount)

        #Assert
        self.assertEqual(self.bank_account_1.balance, expected_balance)

    def test_withdraw_amount_less_than_zero(self):
        """Test that withdrawing an amount less than zero raises a ValueError."""
        #Arrange
        amount = -100.0
        expected_message = "amount must be a value greater than or equal to zero."

        #Act & Assert
        with self.assertRaises(ValueError) as context:
            self.bank_account_1.withdraw(amount)

        self.assertEqual(str(context.exception), expected_message)

    def test_withdraw_amount_is_zero(self):
        """Test that withdrawing an amount of zero raises a ValueError."""
        #Arrange
        amount = 0.0
        expected_message = "amount must be a value greater than or equal to zero."

        #Act & Assert
        with self.assertRaises(ValueError) as context:
            self.bank_account_1.withdraw(amount)

        self.assertEqual(str(context.exception), expected_message)

    def test_withdraw_amount_exceeds_balance(self):
        """Test that withdrawing an amount that exceeds the balance raises a ValueError."""
        #Arrange
        amount = 100.0
        expected_message = "amount cannot exceed the account balance."

        #Act & Assert
        with self.assertRaises(ValueError) as context:
            self.bank_account_1.withdraw(amount)

        self.assertEqual(str(context.exception), expected_message)

    def test_withdraw_amount_greater_than_balance(self):
        """Test that withdrawing a valid amount greater than the balance raises a ValueError."""
        #Arrange
        withdraw_amount = 100.0
        expected_message = "amount cannot exceed the account balance."

        #Act & Assert
        with self.assertRaises(ValueError) as context:
            self.bank_account_1.withdraw(withdraw_amount)

        self.assertEqual(str(context.exception), expected_message)

    def test_decrease_balance_by_amount(self):
        """Test that withdrawing a valid amount decreases the balance."""
        #Arrange
        withdraw_amount = 0.1
        expected_balance = self.bank_account_1.balance - withdraw_amount

        #Act
        self.bank_account_1.withdraw(withdraw_amount)

        #Assert
        self.assertEqual(self.bank_account_1.balance, expected_balance)

    def test_str_method(self):
        """Test the __str__ method of the BankAccount class."""
        #Arrange
        expected_str = (f"BankAccount Number: {self.bank_account_1.account_id} "
        f"Balance: ${self.bank_account_1.balance:,.2f}")

        #Act
        actual_str = str(self.bank_account_1)

        #Assert
        self.assertEqual(actual_str, expected_str)
