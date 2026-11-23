"""Defines the ClientServicesWindow class.

Note:
    An additional private attribute (__current_client), not shown in
    the class diagram, was added to ClientServicesWindow for code
    simplicity and to easily reference and update the active client's
    account data when a table row is double-clicked.
"""

from decimal import Decimal
from PySide6.QtCore import Slot, Qt
from PySide6.QtWidgets import QTableWidgetItem
from account import AccountStatus, BankAccount, Client
from ui.about_dialog import AboutDialog
from .base.main_window import MainWindow
from .client_transaction_dialog import ClientTransactionDialog

__author__ = "Ray Hong"
__version__ = "1.0.0"


class ClientServicesWindow(MainWindow):
    """Represents a main window for looking up BankAccounts.

    Attributes:
        __clients (list): Contains all clients and their accounts
            in the system.
        __current_client (list | None): Stores the currently found
            client data from the most recent search so that
            double-clicked account rows can be accessed and updated.
    """

    def __init__(self):
        """Initializes a new instance of the ClientServicesWindow class."""

        super().__init__()

        self.setWindowTitle("Yarrow-Mullein Bank :: Client Services")

        # Initialize private attributes
        self._name_label.clear()
        self._email_label.clear()
        self._search_error_label.clear()
        self._search_error_label.setVisible(False)
        self._account_table.setRowCount(0)
        self._client_number_line_edit.clear()
        self._client_number_line_edit.setFocus()
        self._search_button.setEnabled(True)

        # Connect signals to slots
        self._client_number_line_edit.textChanged.connect(self.__client_number_changed)
        self._search_button.clicked.connect(self.__search_button_clicked)
        self._account_table.cellDoubleClicked.connect(self.__account_row_double_clicked)
        self._exit_action.triggered.connect(self.__exit_action_triggered)
        self._clear_action.triggered.connect(self.__clear_action_triggered)
        self._about_action.triggered.connect(self.__about_action_triggered)

        # Load client data into the private attribute
        self.__clients = self.__load_client_data()
        self.__current_client = None

    def __load_client_data(self) -> list:
        """The load_client_data() method returns a list containing all clients 
            and their accounts in the "system".

            Returns:
                list: A list of clients and their accounts.
        """
        return [
                # Client 1: Only 1 account 
                # (ACTIVE)
                ["1001", "Ray", "Hong", "rayhong1113@gmail.com", [
                    ["2001", "1001", "30000.00", "1"]
                ]],
                # Client 2: Multiple accounts 
                # (ACTIVE + another status)
                ["1002", "Jensen", "Huang", "jensenhuang@nvidia.com", [
                    ["2002", "1002", "135679599855.50", "1"],
                    ["2003", "1002", "0.00", "2"]
                ]],
                # Client 3: Multiple accounts 
                # (covering remaining statuses)
                ["1003", "Elon", "Musk", "elonmusk@tesla.com", [
                    ["2004", "1003", "811715345391.21", "1"],
                    ["2005", "1003", "50.00", "3"]
                ]],
                # Client 4: Multiple accounts 
                # (ACTIVE + remaining status)
                ["1004", "Warren", "Buffet", "buffet1014@berkshire.com", [
                    ["2006", "1004", "156616156158.75", "1"],
                    ["2007", "1004", "100.00", "0"]
                ]]
            ]

    @Slot()
    def __client_number_changed(self) -> None:
        """Handles the client number line edit text changed event."""

        self._name_label.clear()
        self._email_label.clear()
        self._search_error_label.clear()
        self._search_error_label.setVisible(False)
        self._account_table.setRowCount(0)
        self._client_number_line_edit.setFocus()
        self._search_button.setEnabled(True)

    @Slot()
    def __search_button_clicked(self) -> None:
        """Handles the search button clicked event."""

        # Initialize variables to track if a client is found 
        # and store the found client data
        found = False
        found_client = ""

        # Reset the UI elements before searching
        self._client_number_line_edit.setFocus()
        self._client_number_line_edit.selectAll()
        entered_client = self._client_number_line_edit.text().strip()

        # Search for the client in the list of clients
        for client in self.__clients:
            if client[0] == entered_client:
                found = True
                found_client = client

        if found is False:
            self._search_error_label.setText("Client not found")
            self._search_error_label.setVisible(True)
        else:

            self.__current_client = found_client

            self._search_button.setEnabled(False)

            self._name_label.setText(found_client[1] + " " + found_client[2])
            self._email_label.setText(found_client[3])

            for data in found_client[4]:

                row = self._account_table.rowCount()
                self._account_table.insertRow(row)

                account_number_item = QTableWidgetItem(data[0])
                account_number_item.setTextAlignment(
                    Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
                )

                balance = Decimal(data[2])
                balance_item = QTableWidgetItem(f"${balance:,.2f}")
                balance_item.setTextAlignment(
                    Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
                )

                status_item = QTableWidgetItem(AccountStatus(int(data[3])).name)
                status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)


                self._account_table.setItem(row, 0, account_number_item)
                self._account_table.setItem(row, 1, balance_item)
                self._account_table.setItem(row, 2, status_item)

    @Slot(int, int)
    def __account_row_double_clicked(self, row: int, column: int) -> None:
        """Handles the account table row double clicked event.
        
            Args:
                row (int): The index of the double-clicked row.
                column (int): The index of the double-clicked column.
        """

        # Check if the account status is ACTIVE before proceeding
        status_text = self._account_table.item(row, 2).text()
        if status_text != AccountStatus.ACTIVE.name:
            return

        # Retrieve the account data for the double-clicked row 
        # and create a Client and BankAccount instance
        account_data = self.__current_client[4][row]

        client = Client(
            int(self.__current_client[0]),
            f"{self.__current_client[1]} {self.__current_client[2]}",
            self.__current_client[3]
        )

        account = BankAccount(
            int(account_data[0]),
            Decimal(account_data[2]),
            client,
            AccountStatus(int(account_data[3]))
        )

        dialog = ClientTransactionDialog(account)
        status = dialog.exec()

        # If the transaction was successful (status 0), update the 
        # account data and the table display
        if status == 0:
            account_data[2] = f"{account.balance:.2f}"
            updated_balance = f"${account.balance:,.2f}"
            self._account_table.item(row, 1).setText(updated_balance)

    @Slot()
    def __exit_action_triggered(self) -> None:
        """Handles the exit menu action triggered event."""

        self.close()


    @Slot()
    def __clear_action_triggered(self) -> None:
        """Handles the clear menu action triggered event."""

        self._client_number_line_edit.clear()
        self._name_label.clear()
        self._email_label.clear()
        self._search_error_label.clear()
        self._search_error_label.setVisible(False)
        self._account_table.setRowCount(0)
        self._client_number_line_edit.setFocus()
        self._search_button.setEnabled(True)

    @Slot()
    def __about_action_triggered(self) -> None:
        """Handles the about menu action triggered event."""

        dialog = AboutDialog()
        dialog.exec()
