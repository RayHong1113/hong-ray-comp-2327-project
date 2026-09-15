"""This module defines the Client class. It represents a client with an ID, name, 
and email address."""

from email_validator import validate_email, EmailNotValidError

__author__ = "Ray Hong"
__version__ = "1.0.0"


class Client:
    """Represents a client with an ID, name, and email address."""
    def __init__(self,
        client_id: int,
        name: str,
        email_address: str
    ):
        self.__client_id = client_id
        self.__name = name
        self.__email_address = email_address

    @property
    def client_id(self) -> int:
        """Returns the id of the client."""
        return self.__client_id

    @property
    def name(self) -> str:
        """Returns the name of the client."""
        return self.__name

    @property
    def email_address(self) -> str:
        """Returns the email address of the client."""
        return self.__email_address

    @email_address.setter
    def email_address(self, email_address: str) -> None:
        try:
            validated_email = validate_email(email_address, check_deliverability=False)
            print(f"Normalized email: {validated_email.normalized}")
        except EmailNotValidError as exception:
            print(f"Error: {exception}")
        self.__email_address = email_address
