"""This module defines the LoggingListener Class. It represents an 
    EventHandler that is used for logging.
"""

from events.event_listener import EventListener
from transaction.transaction import Transaction

__author__ = "Ray Hong"
__version__ = "1.0.0"


class LoggingListener(EventListener):
    """Represents an event handler that is used for logging."""

    def update(self, sender: object) -> None:
        """The method defines an action that can respond to an event.
        
        Args:
            sender (object): Represents the object that raised the event.
        Raises:
            ValueError: Raised when the sender is not a Transaction type.
        """

        if not isinstance(sender, Transaction):
            raise TypeError("sender must be a Transaction type.")

        print(
            f"TRANSACTION PROCESSED\n"
            f"{'=' * 80}\n"
            f"{sender}\n"
            f"{'-' * 80}"
        )
