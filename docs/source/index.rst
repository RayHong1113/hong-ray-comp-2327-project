.. BankAccount Manager documentation master file, created by
   sphinx-quickstart on Fri Dec  4 22:48:30 2026.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

BankAccount Manager API Documentation
=====================================

This documentation provides the API reference for all packages and classes
in the Yarrow-Mullein Bank Account Manager application.


.. toctree::
   :maxdepth: 2
   :caption: Contents:

account Package
---------------

AccountStatus
^^^^^^^^^^^^^
.. automodule:: account.account_status

BankAccount
^^^^^^^^^^^
.. automodule:: account.bank_account

Client
^^^^^^
.. automodule:: account.client

events Package
--------------

Event
^^^^^
.. automodule:: events.event

EventListener
^^^^^^^^^^^^^
.. automodule:: events.event_listener

LoggingListener
^^^^^^^^^^^^^^^
.. automodule:: events.logging_listener

fee Package
-----------

BasePercentageFeeStrategy
^^^^^^^^^^^^^^^^^^^^^^^^^
.. automodule:: fee.base_percentage_fee_strategy

FeeStrategy
^^^^^^^^^^^
.. automodule:: fee.fee_strategy

PercentageFeeStrategy
^^^^^^^^^^^^^^^^^^^^^
.. automodule:: fee.percentage_fee_strategy

transaction Package
-------------------

BankTransferTransaction
^^^^^^^^^^^^^^^^^^^^^^^
.. automodule:: transaction.bank_transfer_transaction

CreditCardTransaction
^^^^^^^^^^^^^^^^^^^^^
.. automodule:: transaction.credit_card_transaction

Transaction
^^^^^^^^^^^
.. automodule:: transaction.transaction

TransactionStatus
^^^^^^^^^^^^^^^^^
.. automodule:: transaction.transaction_status

ui Package
----------

AboutDialog
^^^^^^^^^^^
.. automodule:: ui.about_dialog

ClientServicesWindow
^^^^^^^^^^^^^^^^^^^^
.. automodule:: ui.client_services_window

ClientTransactionDialog
^^^^^^^^^^^^^^^^^^^^^^^
.. automodule:: ui.client_transaction_dialog

ui.base Package
---------------

MainWindow
^^^^^^^^^^
.. automodule:: ui.base.main_window

TransactionDialog
^^^^^^^^^^^^^^^^^
.. automodule:: ui.base.transaction_dialog