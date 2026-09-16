"""
This module is the unittest of client.
"""

import unittest
from account.client import Client

class TestClient(unittest.TestCase):
    """Unit tests for the Client class."""

    def setUp(self):
        """Set up test fixtures."""
        self.valid_client_id = 1
        self.valid_name = "Ray Hong"
        self.valid_email_address = "rayhong@gmail.com"

    def test_client_id_less_than_zero(self):
        """Test that a ValueError is raised when client_id is less than zero."""
        #Arrange
        invalid_client_id = -100000000000
        expected_message = "client_id must be a value greater than zero."

        #Act & Assert
        with self.assertRaises(ValueError) as context:
            Client(invalid_client_id, self.valid_name, self.valid_email_address)

        self.assertEqual(str(context.exception), expected_message)

    def test_client_id_is_zero(self):
        """Test that a ValueError is raised when client_id is zero."""
        #Arrange
        invalid_client_id = 0
        expected_message = "client_id must be a value greater than zero."

        #Act & Assert
        with self.assertRaises(ValueError) as context:
            Client(invalid_client_id, self.valid_name, self.valid_email_address)

        self.assertEqual(str(context.exception), expected_message)

    def test_name_is_empty_string(self):
        """Test that a ValueError is raised when name is an empty string."""
        #Arrange
        invalid_name = ""
        expected_message = "name must be a non-empty string."

        #Act & Assert
        with self.assertRaises(ValueError) as context:
            Client(1, invalid_name, self.valid_email_address)

        self.assertEqual(str(context.exception), expected_message)

    def test_email_address_is_invalid(self):
        """Test that a ValueError is raised when email_address is invalid."""
        #Arrange
        invalid_email_address = "invalid_email"
        expected_message = "email_address must be a valid email address."

        #Act & Assert
        with self.assertRaises(ValueError) as context:
            Client(1, self.valid_name, invalid_email_address)

        self.assertEqual(str(context.exception), expected_message)

    def test_initialize_new_instance(self):
        """Test that initializing a Client with valid parameters does not raise an exception."""

        #Act
        client_1 = Client(self.valid_client_id, self.valid_name, self.valid_email_address)

        #Assert
        self.assertEqual(client_1.client_id, client_1._Client__client_id)
        self.assertEqual(client_1.name, client_1._Client__name)
        self.assertEqual(client_1.email_address, client_1._Client__email_address)

    def test_return_client_id(self):
        """Test that the client_id property returns the correct value."""
        #Act
        client_1 = Client(self.valid_client_id, self.valid_name, self.valid_email_address)

        #Assert
        self.assertEqual(client_1._Client__client_id, self.valid_client_id)

    def test_return_name(self):
        """Test that the name property returns the correct value."""
        #Act
        client_1 = Client(self.valid_client_id, self.valid_name, self.valid_email_address)

        #Assert
        self.assertEqual(client_1._Client__name, self.valid_name)

    def test_return_email_address(self):
        """Test that the email_address property returns the correct value."""
        #Act
        client_1 = Client(self.valid_client_id, self.valid_name, self.valid_email_address)

        #Assert
        self.assertEqual(client_1._Client__email_address, self.valid_email_address)

    def test_set_invalid_email_address(self):
        """Test that setting the email_address property to an invalid value raises a ValueError."""
        #Arrange
        invalid_email_address = "dhsajdoajs.isjaidaji"
        expected_message = "email_address must be a valid email address."

        #Act
        client_1 = Client(self.valid_client_id, self.valid_name, self.valid_email_address)

        #Assert
        with self.assertRaises(ValueError) as context:
            client_1.email_address = invalid_email_address

        self.assertEqual(str(context.exception), expected_message)

    def test_set_valid_email_address(self):
        """Test that the email_address property can be set to a new valid value."""
        #Arrange
        new_email_address = "1352122425@qq.com"
        #Act
        client_1 = Client(self.valid_client_id, self.valid_name, self.valid_email_address)
        client_1.email_address = new_email_address
        #Assert
        self.assertEqual(client_1._Client__email_address, new_email_address)

    def test_str_method(self):
        """Test that the __str__ method returns the correct 
        string representation of the Client object."""
        #Arrange
        client_1 = Client(self.valid_client_id, self.valid_name, self.valid_email_address)
        expected_str = f"{self.valid_name} [{self.valid_client_id}] - {self.valid_email_address}"

        #Act
        actual_str = str(client_1)

        #Assert
        self.assertEqual(actual_str, expected_str)
