"""
This module is the unittest of CreditCardTransaction class.
"""

import unittest
from decimal import Decimal
from transaction import CreditCardTransaction, TransactionStatus
from account import AccountStatus, BankAccount, Client
from fee.percentage_fee_strategy import PercentageFeeStrategy

__author__ = "Ray Hong"
__version__ = "1.0.0"


class TestCreditCardTransaction(unittest.TestCase):
    """Unit tests for the CreditCardTransaction class."""

    def setUp(self):
        """Set up test fixtures for CreditCardTransaction class"""

        self.client_0 = Client(1, "Ray Hong", "rayhong1113@gmail.com")
        self.client_1 = Client(2, "Jensen Huang", "jensenhuang@nvidia.com")
        self.client_2 = Client(3, "Sam Altman", "samaltmang@openai.com")

        self.active_account_0 = BankAccount(135212, 8, self.client_0, AccountStatus.ACTIVE)
        self.active_account_1 = BankAccount(10000, 20400000000, self.client_1,
                                    AccountStatus.ACTIVE)
        self.suspended_account_2 = BankAccount(10001, 3300000000, self.client_0,
                                    AccountStatus.SUSPENDED)

        self.valid_transaction_id = "10001"
        self.valid_amount = Decimal("5")
        self.valid_account = self.active_account_0
        self.valid_authorization_code = "c13d9c63-d8c3-4876-a00c-81ab7c3ff1fc"

    def test_transaction_id_blank_string(self):
        """Unit test the transaction_id is blank string"""

        # Arrange
        invalid_transaction_id = ""
        expected_message = "transaction_id cannot be blank."

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            CreditCardTransaction(invalid_transaction_id, Decimal("1000000"),
                self.active_account_0, self.valid_authorization_code)

        self.assertEqual(expected_message, str(context.exception))

    def test_amount_is_less_than_zero(self):
        """Test amount is less than 0"""

        # Arrange
        invalid_amount = Decimal("-9")
        expected_message = "amount must be greater than zero."

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            CreditCardTransaction("10100", invalid_amount,
                self.active_account_0, self.valid_authorization_code)

        self.assertEqual(expected_message, str(context.exception))

    def test_amount_is_zero(self):
        """Unit test amount is less than 0"""

        # Arrange
        invalid_amount = Decimal("0")
        expected_message = "amount must be greater than zero."

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            CreditCardTransaction("10100", invalid_amount,
                self.active_account_0, self.valid_authorization_code)

        self.assertEqual(expected_message, str(context.exception))

    def test_initialize_new_instance(self):
        """Unit test initialize new instance."""

        # Arrange & Act
        test_object = CreditCardTransaction(self.valid_transaction_id, self.valid_amount,
            self.valid_account, self.valid_authorization_code)

        # Assert
        self.assertEqual(self.valid_transaction_id,
            test_object._Transaction__transaction_id)
        self.assertEqual(self.valid_amount,
            test_object._Transaction__amount)
        self.assertEqual(self.valid_account,
            test_object._Transaction__account)
        self.assertEqual(self.valid_authorization_code,
            test_object._CreditCardTransaction__authorization_code)

    def test_return_transaction_fee(self):
        """Unit test for returning 2% of the transaction amount."""

        # Arrange
        transfer_fee = Decimal("10")
        expected_result = transfer_fee * Decimal("0.02")
        strategy = PercentageFeeStrategy(Decimal(0.02))

        # Act
        test_transaction = CreditCardTransaction(self.valid_transaction_id, transfer_fee,
            self.valid_account, self.valid_authorization_code)

        test_transaction.set_fee_strategy(strategy)

        # Assert
        self.assertEqual(expected_result, test_transaction.fees)

    def test_account_is_not_active(self):
        """Unit test for target account that is not active."""

        # Arrange
        suspended_account = self.suspended_account_2
        expected_result = TransactionStatus.FAILED

        # Act
        test_transaction = CreditCardTransaction(self.valid_transaction_id, self.valid_amount,
            suspended_account, self.valid_authorization_code)

        test_transaction.process()

        # Assert
        self.assertEqual(expected_result, test_transaction.status)

    def test_the_sum_of_amount_and_fee_is_greater_than_the_balance(self):
        """Unit test for the sum of amount and fee is greater than the balance."""

        # Arrange
        transfer_amount = self.valid_account.balance + Decimal("10000")
        expected_result = TransactionStatus.FAILED

        # Act
        test_transaction = CreditCardTransaction(self.valid_transaction_id, transfer_amount,
            self.valid_account, self.valid_authorization_code)

        test_transaction.process()

        # Assert
        self.assertEqual(expected_result, test_transaction.status)

    def test_authorization_code_is_a_blank_string(self):
        """Unit test for the sum of amount and fee is greater than the balance."""

        # Arrange
        invalid_authorization_code = ""
        expected_result = TransactionStatus.FAILED

        # Act
        test_transaction = CreditCardTransaction(self.valid_transaction_id, self.valid_amount,
            self.valid_account, invalid_authorization_code)

        test_transaction.process()

        actual_result = test_transaction.status

        # Assert
        self.assertEqual(expected_result, actual_result)

    def test_transaction_is_processed(self):
        """Unit test for the transaction is processed."""

        # Arrange
        expected_result = TransactionStatus.PROCESSED
        test_transaction = CreditCardTransaction(self.valid_transaction_id, self.valid_amount,
            self.valid_account, self.valid_authorization_code)

        # Act
        test_transaction.process()

        # Assert
        self.assertEqual(expected_result, test_transaction.status)

    def test_str_method(self):
        """Test that the __str__ method returns the correct 
        string representation of the TestCreditCardTransaction object."""

        # Arrange
        test_transaction = CreditCardTransaction(self.valid_transaction_id, self.valid_amount,
            self.valid_account, self.valid_authorization_code)

        expected_str = (
            f"ID: {self.valid_transaction_id}\n"
            f"STATUS: {test_transaction.status.name}\n"
            f"AMOUNT: ${self.valid_amount:,.2f}\n"
            f"SOURCE ACCT: {self.valid_account.account_id}\n"
            f"AUTH CODE: {test_transaction._CreditCardTransaction__authorization_code}"
        )

        # Act
        actual_result = str(test_transaction)

        # Assert
        self.assertEqual(expected_str, actual_result)
