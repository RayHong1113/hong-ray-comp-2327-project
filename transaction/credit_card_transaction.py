"""This module defines the CreditCardTransaction class."""

from decimal import Decimal
from transaction.transaction import Transaction
from account.bank_account import BankAccount
from account.account_status import AccountStatus
from .transaction_status import TransactionStatus

__author__ = "Ray Hong"
__version__ = "1.0.0"


class CreditCardTransaction(Transaction):
    """Represents an account at a financial institution derived from the
        BankAccount class that is used to process 
        credit card transactions."""

    def __init__(self, transaction_id: str,
                    amount: Decimal,
                    account: BankAccount,
                    authorization_code: str,
        ):
        """Initializes a new CreditCardTransaction instance.
                    
        Args:
            transaction_id (str): Represents the unique identity 
                of the transaction.
            amount (Decimal): Represents the amount of the transaction.
            account (BankAccount): Represents the source account 
                for the transaction.
            authorization_code (str): Represents the authorization code
                issued by the credit card vendor.

        Raises:
            ValueError: Raised when value of the argument representing 
                the transaction id is a blank string
            ValueError: Raised when value of the argument representing
                the amount is less than or equal to zero
        """

        super().__init__(transaction_id,
                    amount,
                    account,
        )

        self.__authorization_code = authorization_code

    @property
    def fees(self) -> Decimal:
        """Returns the Decimal fees associated with the CreditCardTransaction."""

        percentage = Decimal("0.02")

        return self.amount * percentage

    def process(self) -> None:
        """The method processes the transaction."""

        continue_process = True

        if (self.account.status != AccountStatus.ACTIVE
            or not self.__authorization_code.strip()
            or (self.amount + self.fees > self.account.balance)):

            self.status = TransactionStatus.FAILED
            continue_process = False

        if self.status == TransactionStatus.PENDING and continue_process is True:
            self.account.withdraw(self.amount)
            self.account.withdraw(self.fees)
            self.status = TransactionStatus.PROCESSED

    def __str__(self) -> str:
        """Returns a string representation of the 
            CreditCardTransaction object."""

        return f"""ID: {self.transaction_id}
STATUS: {self.status.name}
AMOUNT: ${self.amount:,.2f}
SOURCE ACCT: {self.account.account_id}
AUTH CODE: {self.__authorization_code}"""
