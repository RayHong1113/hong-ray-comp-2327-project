"""Defines the PercentageFeeStrategy class."""

from decimal import Decimal
from fee.fee_strategy import FeeStrategy

__author__ = "Ray Hong"
__version__ = "1.0.0"


class PercentageFeeStrategy(FeeStrategy):
    """Represents a FeeStrategy where fees are a percentage of the
    transaction amount.
    """

    def __init__(self, percentage: Decimal):
        """Initializes a new PercentageFeeStrategy instance.

        Args:
            percentage (Decimal): Represents the percentage of the
                transaction amount.

        Raises:
            ValueError: Raised when the value of the argument
                representing the percentage is not between 0 and 1
                (inclusive).
        """

        if percentage < 0 or percentage > 1:
            raise ValueError("percentage must be a value between 0 and 1 (inclusive).")
        else:
            self.__percentage = percentage

    def get_fee(self, transaction_amount: Decimal) -> Decimal:
        """Returns the fees to be charged for completing a transaction.

        Args:
            transaction_amount (Decimal): Represents the amount of the
                transaction.

        Returns:
            Decimal: The percentage fee rounded to two decimal places.
        """

        return round(transaction_amount * self.__percentage, 2)
