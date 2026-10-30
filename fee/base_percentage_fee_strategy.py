"""Defines the BasePercentageFeeStrategy class."""

from decimal import Decimal
from fee.fee_strategy import FeeStrategy

__author__ = "Ray Hong"
__version__ = "1.0.0"


class BasePercentageFeeStrategy(FeeStrategy):
    """Represents a FeeStrategy where fees are a base fee or a
    percentage of the transaction amount.
    """

    def __init__(self, base_fee: Decimal, percentage: Decimal):
        """Initializes a new BasePercentageFeeStrategy instance.

        Args:
            base_fee (Decimal): Represents the base fee to be charged.
            percentage (Decimal): Represents the percentage of the
                transaction amount.

        Raises:
            ValueError: Raised when the value of the argument
                representing the base fee is not greater than or equal
                to zero.
            ValueError: Raised when the value of the argument
                representing the percentage is not between 0 and 1
                (inclusive).
        """

        if base_fee < 0:
            raise ValueError("base_fee must be greater than or equal to zero.")
        if percentage < 0 or percentage > 1:
            raise ValueError("percentage must be a value between 0 and 1 (inclusive).")

        self.__base_fee = base_fee
        self.__percentage = percentage

    def get_fee(self, transaction_amount: Decimal) -> Decimal:
        """Returns the fees to be charged for completing a transaction.

        Args:
            transaction_amount (Decimal): Represents the amount of the
                transaction.

        Returns:
            Decimal: The calculated transaction fee rounded to two
                decimal places.
        """

        percentage_fee = transaction_amount * self.__percentage

        if percentage_fee > self.__base_fee:
            fee = percentage_fee
        else:
            fee = self.__base_fee

        return round(fee, 2)
