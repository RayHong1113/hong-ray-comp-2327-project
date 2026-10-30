"""This module is the unittest of BasePercentageFee."""

import unittest
from decimal import Decimal
from fee.base_percentage_fee_strategy import BasePercentageFeeStrategy

__author__ = "Ray Hong"
__version__ = "1.0.0"


class TestBasePercentageFeeStrategy(unittest.TestCase):
    """Unit tests for the BasePercentageFeeStrategy class."""

    def setUp(self):
        """Set up test fixtures for BasePercentageFeeStrategy class"""

        self.test_strategy = BasePercentageFeeStrategy(Decimal(1), Decimal(0.007))

    def test_base_fee_is_less_than_zero(self):
        """Test the base fee is less than zero"""

        # Arrange
        expect_result = "base_fee must be greater than or equal to zero."

        # Act
        with self.assertRaises(ValueError) as context:
            BasePercentageFeeStrategy(Decimal(-20), Decimal(0.007))

        # Assert
        self.assertEqual(expect_result, str(context.exception))

    def test_percentage_fee_out_of_range(self):
        """Test the percentage is not between 0 and 1 (inclusive)"""

        # Arrange
        expect_result = "percentage must be a value between 0 and 1 (inclusive)."

        # Act
        with self.assertRaises(ValueError) as context:
            BasePercentageFeeStrategy(Decimal("5"), Decimal("20"))

        # Assert
        self.assertEqual(expect_result, str(context.exception))

    def test_return_base_fee(self):
        """Test get_fee returns only base fee when transaction 
            percentage fee is zero or minimal.
        """

        # Arrange
        expected_result = Decimal("1")

        # Act
        actual_result = self.test_strategy.get_fee(Decimal("10"))

        # Assert
        self.assertEqual(expected_result, actual_result)

    def test_return_percentage_fee(self):
        """Test get_fee accurately computes the expected 
            percentage-based fee for a standard transaction.
        """

        # Arrange
        transaction_amount = Decimal("10000")
        expected_result = transaction_amount * Decimal("0.007")

        # Act
        actual_result = self.test_strategy.get_fee(transaction_amount)

        # Assert
        self.assertEqual(expected_result, actual_result)

    def test_initialize_new_instance(self):
        """Unit test initialize new instance."""

        # Arrange & Act
        valid_base_fee = Decimal("1")
        valid_percentage = Decimal("0.007")
        test_object = BasePercentageFeeStrategy(valid_base_fee, valid_percentage)

        # Assert
        self.assertEqual(valid_base_fee, test_object._BasePercentageFeeStrategy__base_fee)
        self.assertEqual(valid_percentage, test_object._BasePercentageFeeStrategy__percentage)
