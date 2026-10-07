"""This module defines the BankTransferTransaction class."""

from decimal import Decimal
from transaction.transaction import Transaction
from account.bank_account import BankAccount
from account.account_status import AccountStatus
from .transaction_status import TransactionStatus

__author__ = "Ray Hong"
__version__ = "1.0.0"


class BankTransferTransaction(Transaction):
    """Represents a transaction where funds are transferred from a 
    source account to a target account."""

    def __init__(self, transaction_id: str,
                amount: Decimal,
                source_account: BankAccount,
                target_account: BankAccount
    ):
        """Initializes a new BankTransferTransaction instance.
                
            Args:
                transaction_id (str): Represents the unique identity 
                    of the transaction.
                amount (Decimal): Represents the amount of the transaction.
                source_account (BankAccount): Represents the source 
                    account for the transaction.
                target_account (BankAccount): Represents the target account
                    for the transaction.
    
            Raises:
                ValueError: Raised when value of the argument representing the
                    transaction id is a blank string
                ValueError: Raised when value of the argument representing the
                    amount is less than or equal to zero
        """

        super().__init__(transaction_id,
                        amount,
                        source_account
        )

        self.__target_account = target_account

    @property
    def fees(self) -> Decimal:
        """Returns the Decimal fees associated with the BankTransferTransaction."""

        percentage_fee = self.amount * Decimal("0.007")
        base_fee = Decimal("1.00")

        if percentage_fee >= base_fee:
            return percentage_fee
        else:
            return base_fee

    def process(self) -> None:
        """The method processes the transaction."""

        continue_process = True

        if (self.__target_account.status != AccountStatus.ACTIVE
            or self.account.status != AccountStatus.ACTIVE
            or (self.amount + self.fees > self.account.balance)):

            self.status = TransactionStatus.FAILED
            continue_process = False

        if self.status == TransactionStatus.PENDING and continue_process is True:
            self.account.withdraw(self.amount)
            self.account.withdraw(self.fees)
            self.__target_account.deposit(self.amount)
            self.status = TransactionStatus.PROCESSED

    def __str__(self) -> str:
        """Returns a string representation of the BankTransferTransaction 
            object."""

        return f"""ID: {self.transaction_id}
STATUS: {self.status.name}
AMOUNT: ${self.amount:,.2f}
SOURCE ACCT: {self.account.account_id} --> TARGET ACCT: {self.__target_account.account_id}"""
