"""The transaction module defines Transaction class in the within the transaction package."""

from decimal import Decimal
from abc import ABC, abstractmethod
from account.bank_account import BankAccount
from .transaction_status import TransactionStatus

class Transaction(ABC):
    """Represents a bank account transaction."""

    def __init__(self,
        transaction_id: str,
        amount: Decimal,
        status: TransactionStatus,
        account: BankAccount
    ):
        """A Transaction is initialized with a status of "pending".
        
                Args:
                    transaction_id(str): Represents the unique identity of the transaction.
                    amount(Decimal): Represents the amount of the transaction.
                    status(TransactionStatus): Represents the status of the transaction.
                    account(BankAccount): Represents the source account for the transaction.
        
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
        self.__status = status
        self.__account = account

        self.__status = TransactionStatus.PENDING

    @property
    def transaction_id(self) -> str:
        """Returns the transaction_id string of the Transaction."""

        return self.__transaction_id

    @property
    def amount(self) -> Decimal:
        """Returns the amount of the Transaction."""

        return self.__amount

    @property
    def status(self) -> TransactionStatus:
        """Returns the status of the Transaction."""

        return self.__status

    @status.setter
    def status(self, status: TransactionStatus):
        """Sets the status of the Transaction."""

        self.__status = status

    @property
    def account(self) -> BankAccount:
        """Returns the account of the Transaction."""

        return self.__account

    @property
    @abstractmethod
    def fees(self) -> Decimal:
        """Returns the fees to debit from the Transaction"""

        pass

    @abstractmethod
    def process(self) -> None:
        """The method processes the transaction. When a 
        transaction is processed"""

        pass

    def __str__(self) -> str:
        """Returns a string representation of the BankTransferTransaction object."""

        return f"""ID: {self.transaction_id}
STATUS: {self.status.name}
AMOUNT: ${self.amount:,.2f}
SOURCE ACCT: {self.account.account_id}"""
