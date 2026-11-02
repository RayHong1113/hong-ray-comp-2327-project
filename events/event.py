"""This module defines the Event Class. It represents 
    an object's event.
"""

from events.event_listener import EventListener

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
                listener (EventListener): Represents the 
                    listener to be added.
        """

        self.__listeners.append(listener)

    def remove_listener(self, listener: EventListener) -> None:
        """Removes a listener from the event.

            Args:
                listener (EventListener): Represents the 
                    listener to be removed.
        """

        if listener in self.__listeners:
            self.__listeners.remove(listener)

    def notify(self, sender: object) -> None:
        """Notifies all registered listeners about the event.

            Args:
                sender (object): Represents the object 
                    that raised the event.
        """

        for listener in self.__listeners:
            listener.update(sender)
