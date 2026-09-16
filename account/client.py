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
        """Initializes a new Client instance

        Args:
            client_id: Represents the unique identity of the client.
            name: Represents the name of the client.
            email_address: Represents the client's email address.

        Raises:
            ValueError: Raised When the value of the argument representing 
                the client id is less than or equal to zero or when  the value 
                of the argument representing the name is an empty string.
            EmailNotValidError: Raised when the email address is invalid.
        """

        # Check whether client_id, name, and email_address meet the requirements
        if client_id <= 0:
            raise ValueError("client_id must be a value greater than zero.")
        if not name.strip():
            raise ValueError("name cannot be an empty string.")
        validated_email = validate_email(email_address, check_deliverability=False)

        self.__client_id = client_id
        self.__name = name
        self.__email_address = validated_email.normalized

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
        """Set the email address.

        Args:
            email_address: The email address.

        Raises:
            EmailNotValidError: Raised when  the email_address property is set 
                and the argument representing email address 
                is not a valid email address.
        """

        validated_email = validate_email(email_address, check_deliverability=False)

        self.__email_address = validated_email.normalized

    def __str__(self) -> str:
        """Returns a string representation of the client."""

        return f"{self.__name} [{self.__client_id}] - {self.__email_address}"
