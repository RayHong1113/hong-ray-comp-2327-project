from decimal import Decimal
from transaction.transaction import Transaction
from account.bank_account import BankAccount
from account.account_status import AccountStatus
from .transaction_status import TransactionStatus

class BankTransferTransaction(Transaction):
    """Represents a transaction where funds are transferred from a 
    source account to a target account."""

    def __init__(self, transaction_id: str,
                amount:int,
                status: TransactionStatus,
                target_account: BankAccount,
                account: BankAccount
    ):
        """Initializes a new BankTransferTransaction instance.
                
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
        super().__init__(transaction_id,
                        amount,
                        status,
                        target_account
        )

        self.__amount = amount
        self.status = status
        self.__target_account = target_account
        self.__account = account

    @property
    def fees(self) -> Decimal:
        percentage_fee = self.__amount * 0.007
        base_fee = 1

        if percentage_fee >= base_fee:
            return percentage_fee
        else:
            return base_fee

    def process(self) -> None:
        """The method processes the transaction."""

        continue_process = True

        if (self.__target_account != AccountStatus.ACTIVE
            or self.__account != AccountStatus.ACTIVE
            or (self.__amount + self.fees > self.__account.balance)):

            self.status = TransactionStatus.FAILED
            continue_process = False

        if self.status == TransactionStatus.PENDING and continue_process == True:
            self.__account.withdraw(self.amount)
            self.__account.withdraw(self.fees)
            self.__target_account.deposit(self.amount)
            self.status = TransactionStatus.PROCESSED

    def __str__(self):
        return f"""ID: {self.__transaction_id}
STATUS: {self.__status}
AMOUNT: ${self.__amount:,.2f}
SOURCE ACCT: {self.__account.account_id} --> {self.__target_account.account_id}"""
