"""
This module is the unittest of BankTransferTransaction.
"""

import unittest
from decimal import Decimal
from transaction import BankTransferTransaction, TransactionStatus
from account import AccountStatus, BankAccount, Client
from fee.base_percentage_fee_strategy import BasePercentageFeeStrategy

__author__ = "Ray Hong"
__version__ = "1.0.0"


class TestBankTransferTransaction(unittest.TestCase):
    """Unit tests for the BankTransferTransaction class."""

    def setUp(self):
        """Set up test fixtures for BankTransferTransaction class"""

        self.client_0 = Client(1, "Ray Hong", "rayhong1113@gmail.com")
        self.client_1 = Client(2, "Jensen Huang", "jensenhuang@nvidia.com")
        self.client_2 = Client(3, "Sam Altman", "samaltmang@openai.com")

        self.active_account_0 = BankAccount(135212, 8, self.client_0, AccountStatus.ACTIVE)
        self.active_account_1 = BankAccount(10000, 20400000000, self.client_1,
                                    AccountStatus.ACTIVE)
        self.suspended_account_2 = BankAccount(10001, 3300000000, self.client_0,
                                    AccountStatus.SUSPENDED)

        self.valid_transaction_id = "10001"
        self.valid_amount = Decimal("99999")
        self.valid_source_account = self.active_account_1
        self.valid_target_account = self.active_account_0

    def test_transaction_id_blank_string(self):
        """Unit test the transaction_id is blank string"""

        # Arrange
        invalid_transaction_id = ""
        expected_message = "transaction_id cannot be blank."

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            BankTransferTransaction(invalid_transaction_id, Decimal("1000000"),
                self.active_account_1, self.active_account_0)

        self.assertEqual(expected_message, str(context.exception))

    def test_amount_is_less_than_zero(self):
        """Test amount is less than 0"""

        # Arrange
        invalid_amount = Decimal("-9")
        expected_message = "amount must be greater than zero."

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            BankTransferTransaction("10100", invalid_amount,
                self.active_account_1, self.active_account_0)

        self.assertEqual(expected_message, str(context.exception))

    def test_amount_is_zero(self):
        """Unit test amount is less than 0"""

        # Arrange
        invalid_amount = Decimal("0")
        expected_message = "amount must be greater than zero."

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            BankTransferTransaction("10100", invalid_amount,
                self.active_account_1, self.active_account_0)

        self.assertEqual(expected_message, str(context.exception))

    def test_initialize_new_instance(self):
        """Unit test initialize new instance."""

        # Arrange & Act
        test_object = BankTransferTransaction(self.valid_transaction_id, self.valid_amount,
            self.valid_source_account, self.valid_target_account)

        # Assert
        self.assertEqual(self.valid_transaction_id,
            test_object._Transaction__transaction_id)
        self.assertEqual(self.valid_amount,
            test_object._Transaction__amount)
        self.assertEqual(self.valid_source_account,
            test_object._Transaction__account)
        self.assertEqual(self.valid_target_account,
            test_object._BankTransferTransaction__target_account)

    def test_return_base_fee(self):
        """Unit test for returning base fee(1)."""

        # Arrange a transfer fee than returns base fee
        transfer_fee = Decimal("10")
        expected_result = Decimal("1")
        strategy = BasePercentageFeeStrategy(Decimal(1), Decimal(0.007))

        # Act
        test_transaction = BankTransferTransaction(self.valid_transaction_id, transfer_fee,
            self.valid_source_account, self.valid_target_account)

        test_transaction.set_fee_strategy(strategy)

        # Assert
        self.assertEqual(expected_result, test_transaction.fees)

    def test_returns_percentage_of_the_transaction_amount(self):
        """Unit test for returning .7% of the transaction amount."""

        # Arrange a transfer fee than returns the percentage fee
        transfer_fee = Decimal("1000000")
        expected_result = transfer_fee * Decimal("0.007")
        strategy = BasePercentageFeeStrategy(Decimal(1), Decimal(0.007))

        # Act
        test_transaction = BankTransferTransaction(self.valid_transaction_id, transfer_fee,
            self.valid_source_account, self.valid_target_account)

        test_transaction.set_fee_strategy(strategy)

        # Assert
        self.assertEqual(expected_result, test_transaction.fees)

    def test_source_account_is_not_active(self):
        """Unit test for source account that is not active."""

        # Arrange
        suspended_account = self.suspended_account_2
        expected_result = TransactionStatus.FAILED

        # Act
        test_transaction = BankTransferTransaction(self.valid_transaction_id, self.valid_amount,
            suspended_account, self.valid_target_account)

        test_transaction.process()

        # Assert
        self.assertEqual(expected_result, test_transaction.status)

    def test_target_account_is_not_active(self):
        """Unit test for target account that is not active."""

        # Arrange
        suspended_account = self.suspended_account_2
        expected_result = TransactionStatus.FAILED

        # Act
        test_transaction = BankTransferTransaction(self.valid_transaction_id, self.valid_amount,
            self.valid_source_account, suspended_account)

        test_transaction.process()

        # Assert
        self.assertEqual(expected_result, test_transaction.status)

    def test_the_sum_of_amount_and_fee_is_greater_than_the_balance(self):
        """Unit test for the sum of amount and fee is greater than the balance."""

        # Arrange
        transfer_amount = self.valid_source_account.balance + Decimal("10000")
        expected_result = TransactionStatus.FAILED

        # Act
        test_transaction = BankTransferTransaction(self.valid_transaction_id, transfer_amount,
            self.valid_source_account, self.valid_source_account)

        test_transaction.process()

        # Assert
        self.assertEqual(expected_result, test_transaction.status)

    def test_transaction_is_processed(self):
        """Unit test for the transaction is processed."""

        # Arrange
        expected_result = TransactionStatus.PROCESSED
        test_transaction = BankTransferTransaction(self.valid_transaction_id, self.valid_amount,
            self.valid_source_account, self.valid_source_account)

        # Act
        test_transaction.process()

        # Assert
        self.assertEqual(expected_result, test_transaction.status)

    def test_str_method(self):
        """Test that the __str__ method returns the correct 
        string representation of the TestBankTransferTransaction object."""

        # Arrange
        test_transaction = BankTransferTransaction(self.valid_transaction_id, self.valid_amount,
            self.valid_source_account, self.valid_target_account)

        expected_str = (
            f"ID: {self.valid_transaction_id}\n"
            f"STATUS: {test_transaction.status.name}\n"
            f"AMOUNT: ${self.valid_amount:,.2f}\n"
            f"SOURCE ACCT: {self.valid_source_account.account_id} --> "
            f"TARGET ACCT: {self.valid_target_account.account_id}"
        )

        # Act
        actual_result = str(test_transaction)

        # Assert
        self.assertEqual(expected_str, actual_result)
