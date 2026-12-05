"""The transaction module defines Transaction class within the transaction package."""

from decimal import Decimal
from abc import ABC, abstractmethod
from account.bank_account import BankAccount
from events.event import Event
from fee import FeeStrategy
from .transaction_status import TransactionStatus

__author__ = "Ray Hong"
__version__ = "1.0.0"


class Transaction(ABC):
    """Represents a bank account transaction"""

    def __init__(self,
        transaction_id: str,
        amount: Decimal,
        account: BankAccount,
    ):
        """A Transaction is initialized with a status of "pending" and 
            fee_strategy of "None".
        
        Args:
            transaction_id (str): Represents the unique identity of the transaction.
            amount (Decimal): Represents the amount of the transaction.
            account (BankAccount): Represents the source account for the transaction.

        Raises:
            ValueError: Raised when value of the argument representing the 
                transaction id is a blank string
            ValueError: Raised when value of the argument representing the 
                amount is less than or equal to zero
        """

        # Check whether transaction id meets the requirement
        if not transaction_id.strip():
            raise ValueError("transaction_id cannot be blank.")
        # Check whether amount meets the requirement
        if amount <= 0:
            raise ValueError("amount must be greater than zero.")

        self.__transaction_id = transaction_id
        self.__amount = amount
        self.__account = account
        self.__fee_strategy = None

        self.__status = TransactionStatus.PENDING

        # Initialize the processed event
        self.__processed_event = Event()

    @property
    def transaction_id(self) -> str:
        """Returns the transaction_id string of the Transaction."""

        return self.__transaction_id

    @property
    def amount(self) -> Decimal:
        """Returns the Decimal amount of the Transaction."""

        return self.__amount

    @property
    def status(self) -> TransactionStatus:
        """Returns the status enum of the Transaction."""

        return self.__status

    @status.setter
    def status(self, status: TransactionStatus) -> None:
        """Sets the status of the Transaction."""

        self.__status = status

    @property
    def account(self) -> BankAccount:
        """Returns the account of the Transaction."""

        return self.__account

    @property
    def fees(self) -> Decimal:
        """Returns the Decimal fees to debit from the Transaction"""

        if self.__fee_strategy is None:
            return Decimal("0.0")
        else:
            return self.__fee_strategy.get_fee(self.__amount)

    @property
    def on_processed(self) -> Event:
        """This property returns the reference to the processed Event."""

        return self.__processed_event

    @abstractmethod
    def process(self) -> None:
        """The method processes the transaction. When a 
            transaction is processed"""

        pass

    def set_fee_strategy(self, strategy: FeeStrategy) -> None:
        """The method sets the fee_strategy of its object.
        
        Args:
            strategy (FeeStrategy): Represents the FeeStrategy
                of the transaction.
        """

        self.__fee_strategy = strategy

    def __str__(self) -> str:
        """Returns a string representation of the Transaction."""

        return (f"ID: {self.transaction_id}\n"
                f"STATUS: {self.status.name}\n"
                f"AMOUNT: ${self.amount:,.2f}\n"
                f"SOURCE ACCT: {self.account.account_id}"
        )
