"""This module includes a program to demonstrate your understanding of
the Design Patterns used in this project.
"""

from decimal import Decimal
from account.account_status import AccountStatus
from account.client import Client
from account.bank_account import BankAccount
from events.logging_listener import LoggingListener
from fee.base_percentage_fee_strategy import BasePercentageFeeStrategy
from fee.percentage_fee_strategy import PercentageFeeStrategy
from transaction.credit_card_transaction import CreditCardTransaction

__author__ = "Ray Hong"
__version__ = "1.0.0"


def main() -> None:
    """The program's main entry point."""

    # 1. Create a transaction instance.
    client_instance = Client(1, "Ray Hong", "rayhong1113@gmail.com")
    transaction_instance = CreditCardTransaction("10001",
                            Decimal("1000"),
                            BankAccount(
                            135212, Decimal("100000"), client_instance, AccountStatus.ACTIVE
                            ),
                            "c13d9c63-d8c3-4876-a00c-81ab7c3ff1fc")

    # 2. Print the transaction fee
    print(f"Transaction Fee: {transaction_instance.fees}")

    # 3. Create a new instance of a fee strategy, the transaction fee
    #    is determined by base or percentage, depending which is higher.
    #    The base fee is $1.26 and the percentage of the transaction
    #    amount is .07%.
    fee_strategy = BasePercentageFeeStrategy(base_fee=Decimal("1.26"),
                                            percentage=Decimal(".0007"))


    # 4. Update the transaction instance such that it will use the fee
    #    strategy to calculate the fees.
    transaction_instance.set_fee_strategy(fee_strategy)

    # 5. Print the transaction fees. Formatting is not required.
    print(f"Transaction Fee: {transaction_instance.fees}")

    # 6. Update the transaction instance such that the fee strategy will
    #    determine the fee based only on percentage of the transaction
    #    amount. The fee is .35% of the transaction amount.
    fee_strategy_2 = PercentageFeeStrategy(percentage=Decimal("0.0035"))
    transaction_instance.set_fee_strategy(fee_strategy_2)

    # 7. Print the transaction fees. Formatting is not required.
    print(f"Transaction Fee: {transaction_instance.fees}")

    # 8. Create a logging listener instance.
    transaction_listener_1 = LoggingListener()

    # 9. Using the listener, subscribe to the event.
    transaction_instance.on_processed.add_listener(transaction_listener_1)

    # 10. Invoke the method to raise the event.
    transaction_instance.process()

if __name__ == "__main__":
    main()
