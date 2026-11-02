"""Defines the FeeStrategy interface.

A common interface for PercentageFeeStrategy and BasePercentageFeeStrategy.
"""

from abc import ABC, abstractmethod
from decimal import Decimal

__author__ = "Ray Hong"
__version__ = "1.0.0"

class FeeStrategy(ABC):
    """The FeeStrategy interface represents the common interface for all
        fee strategies.
    """

    @abstractmethod
    def get_fee(self, transaction_amount: Decimal) -> Decimal:
        """Returns the fees to be charged for completing a transaction.

        Args:
            transaction_amount (Decimal): Represents the amount of 
                the transaction.

        Returns:
            Decimal: The fees to be charged for completing a transaction.
        """

        pass
