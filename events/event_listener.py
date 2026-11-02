"""Defines the EventListener interface.

A common interface for all event listeners.
"""

from abc import ABC, abstractmethod

__author__ = "Ray Hong"
__version__ = "1.0.0"


class EventListener(ABC):
    """The EventListener interface represents the common interface 
        for all event listeners. """

    @abstractmethod
    def update(self, sender: object) -> None:
        """The method defines an action (event handler) that 
            can respond to an event.
        
        Args: 
            sender (object): Represents the object that raised the event.
        """

        pass
