"""Defines the ClientTransactionDialog class."""

from decimal import Decimal
from PySide6.QtCore import Slot
from PySide6.QtWidgets import QMessageBox
from account.bank_account import BankAccount
from .base.transaction_dialog import TransactionDialog

__author__ = "Ray Hong"
__version__ = "1.0.0"


class ClientTransactionDialog(TransactionDialog):
    """Represents a dialog window for processing transactions 
        on a BankAccount.
    """

    def __init__(self, account: BankAccount):
        """Initializes a new instance of the ClientTransactionDialog class.

        Args:
            account (BankAccount): The BankAccount instance for which the 
                transaction is being processed.
        """
        super().__init__()

        self.__account = account

        self.setWindowTitle("Yarrow-Mullein Bank :: Account Transaction")
        self._account_number_label.setText(str(self.__account.account_id))
        self._current_balance_label.setText(f"${self.__account.balance:,.2f}")
        self._transaction_type_combobox.setCurrentIndex(-1)
        self._transaction_type_combobox.setFocus()
        self._amount_line_edit.clear()
        self._transaction_error_label.clear()

        self._process_transaction_button.clicked.connect(self.__process_button_clicked)

    @Slot()
    def __process_button_clicked(self) -> None:
        """Handles the click event of the process transaction button."""

        has_error = False
        text = self._amount_line_edit.text().strip()

        if self._transaction_type_combobox.currentIndex() == -1:
            self._transaction_error_label.setText(
                "Please choose a transaction type."
            )
            has_error = True
        elif (
            text == ""
            or text.replace(".", "", 1).isdigit() is False
            or Decimal(text) <= 0
        ):
            self._transaction_error_label.setText(
                "Please enter a valid amount."
            )
            has_error = True

        if has_error is False:

            # Clear previous errors and retrieve amount and type
            self._transaction_error_label.clear()
            amount = Decimal(text)
            transaction_type = self._transaction_type_combobox.currentText()

            # Display a confirmation dialog for the transaction
            message_box = QMessageBox(self)
            message_box.setIcon(QMessageBox.Icon.Question)
            message_box.setStandardButtons(
                QMessageBox.StandardButton.Yes
                | QMessageBox.StandardButton.No
                | QMessageBox.StandardButton.Cancel
            )
            message_box.setDefaultButton(QMessageBox.StandardButton.Cancel)
            message_box.setText(
                f"{transaction_type} ${amount:,.2f}\n"
                f"Complete this transaction?"
            )
            message_box.setWindowTitle("Process Transaction")
            result = message_box.exec()

            # Process the transaction if confirmed and handle errors
            if result == QMessageBox.StandardButton.Yes:
                try:
                    if transaction_type == "Deposit":
                        self.__account.deposit(amount)
                    elif transaction_type == "Withdraw":
                        self.__account.withdraw(amount)
                    # Close the dialog with a success status 0.
                    self.done(0)
                except Exception:
                    QMessageBox.critical(
                        self,
                        "Transaction Error!",
                        "An error occurred while processing the transaction."
                    )
                    # Close the dialog with a failure status 1.
                    self.done(1)
            elif result == QMessageBox.StandardButton.No:
                self.done(0)
