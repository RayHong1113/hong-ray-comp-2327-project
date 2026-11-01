"""This module defines the LoggingListener Class. It represents 
    an object's event.
"""

from events.event_listener import EventListener
from transaction.transaction import Transaction

__author__ = "Ray Hong"
__version__ = "1.0.0"


class Event:
    """Represents an event that can be raised by an object."""

    def __init__(self):
        """Initializes a new Event instance."""

        self.__listeners = []

    def add_listener(self, listener: EventListener) -> None:
        """Adds a listener to the event.

            Args:
                listener (EventListener): Represents the listener to be added."""

        self.__listeners.append(listener)

    def remove_listener(self, listener: EventListener) -> None:
        """Removes a listener from the event.

            Args:
                listener (EventListener): Represents the listener to be removed.
        """


        self.__listeners.remove(listener)

    def notify(self, sender: Transaction) -> None:
        """Notifies all registered listeners about the event.

            Args:
                sender (Transaction): Represents the object that raised the event.
        """

        for listener in self.__listeners:
            listener.update(sender)
