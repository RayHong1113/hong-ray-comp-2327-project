"""This module defines the BankAccount class. It provides methods to deposit 
and withdraw funds, as well as to update the balance."""

from decimal import Decimal
from .client import Client
from .account_status import AccountStatus

__author__ = "Ray Hong"
__version__ = "1.0.0"


class BankAccount:
    """Represents a bank account with an ID, balance, owner, and status."""

    def __init__(self,
        account_id: int,
        balance: Decimal,
        owner: Client,
        status: AccountStatus
    ):
        """Initializes a new BankAccount instance.

        Args:
            account_id: Represents the unique identity of the bank account.
            balance: Represents the balance of the bank account.
            owner: Represents the owner of the bank account.
            status: Represents the status of the bank account.

        Raises:
            ValueError: Raised when value of the argument representing 
                the account id is less than or equal to zero.
        """

        # Check whether account_id meets the requirement
        if account_id <= 0:
            raise ValueError("account_id must be a value greater than zero.")

        self.__account_id = account_id
        self.__balance = balance
        self.__owner = owner
        self.__status = status

    @property
    def account_id(self) -> int:
        """Returns the id of the bank account."""

        return self.__account_id

    @property
    def balance(self) -> Decimal:
        """Returns the balance of the bank account."""

        return self.__balance

    @property
    def owner(self) -> Client:
        """Returns the owner of the bank account."""

        return self.__owner

    @property
    def status(self) -> AccountStatus :
        """Returns the status of the bank account."""

        return self.__status

    def update_balance(self, amount: Decimal) -> None:
        """Updates the balance of the bank account by adding the specified amount."""

        self.__balance += amount

    def deposit(self, amount: Decimal) -> None:
        """Deposits the specified amount into the bank account.

        Args:
            amount: The deposit amount.

        Raises:
            ValueError: Raised when the value of the argument 
                representing the amount is less than zero.
        """

        if amount < 0:
            raise ValueError("amount must be a value greater than or equal to zero.")

        self.update_balance(amount)

    def withdraw(self, amount: Decimal) -> None:
        """Withdraws the specified amount from the bank account.
        
        Args:
            amount: The withdraw amount.

        Raises:
            ValueError: Raised when the specified amount is less than zero
                or when the specified amount is greater than the balance of the account.
        """

        if amount < 0:
            raise ValueError("amount must be a value greater than or equal to zero.")
        if amount > self.__balance:
            raise ValueError("amount cannot exceed the account balance.")

        self.update_balance(-amount)

    def __str__(self) -> str:
        """Returns a string representation of the bank account."""

        return (f"Account Number: {self.__account_id} "
        f"Balance: ${self.__balance:,.2f}")
