"""This module is the unittest of PercentageFee."""

import unittest
from decimal import Decimal
from fee.percentage_fee_strategy import PercentageFeeStrategy

__author__ = "Ray Hong"
__version__ = "1.0.0"


class TestPercentageFeeStrategy(unittest.TestCase):
    """Unit tests for the PercentageFeeStrategy class."""

    def setUp(self):
        """Set up test fixtures for BasePercentageFeeStrategy class"""

        self.test_strategy = PercentageFeeStrategy(Decimal(0.02))

    def test_percentage_fee_out_of_range(self):
        """Test the percentage is not between 0 and 1 (inclusive)"""

        # Arrange
        expect_result = "percentage must be a value between 0 and 1 (inclusive)."

        # Act
        with self.assertRaises(ValueError) as context:
            PercentageFeeStrategy(Decimal("20"))

        # Assert
        self.assertEqual(expect_result, str(context.exception))

    def test_return_fee(self):
        """Test get_fee returns expected amount.
        """

        # Arrange
        transaction_amount = Decimal("10000")
        expected_result = transaction_amount * Decimal("0.02")

        # Act
        actual_result = self.test_strategy.get_fee(transaction_amount)

        # Assert
        self.assertEqual(expected_result, actual_result)

    def test_initialize_new_instance(self):
        """Unit test initialize new instance."""

        # Arrange & Act
        valid_percentage = Decimal("0.02")
        test_object = PercentageFeeStrategy(valid_percentage)

        # Assert
        self.assertEqual(valid_percentage, test_object._PercentageFeeStrategy__percentage)
