# Intermediate Software Development Automated Teller Project

## About the Project

This project will be developed over the course of several assignments. Each assignment will build on the work done in the previous assignment(s). Ultimately, an entire system will be created to manage bank transactions for clients who have one or more bank accounts.

### Assignment-1

This assignment will produce some foundational classes to be used in an overall system. The classes will incorporate the outcomes associated with Module 01. Specifically, these classes will incorporate encapsulation through the use of private attributes and public accessors and mutators. Additionally, these classes will benefit from thorough unit testing, including unit test planning. Keep in mind that the classes developed in this assignment will contribute to upcoming assignments. Choosing appropriate identifiers and having comprehensive documentation will be of great importance as the overall project grows and changes throughout the semester.

### Assignment-2

This assignment will extend the BankAccount class created in your previous assignment. The BankAccount class will be used as a superclass from which more specific subclasses will be derived. Each subclass will inherit attributes and methods from the superclass, and will incorporate functionality specific to the subclass. Polymorphism will be realized by having each subclass provide their own unique implementation to a superclass method. Unit testing in this assignment will be limited to verifying the expected polymorphic behavior.

### Assignment-3

This assignment will address issues associated with the scalability and maintainability of the current service charge calculation functionality. If Yarrow-Mullein Bank decided to add several new account types each with their own formula for calculating service charges, several issues could begin to arise such as bloated subclasses, duplication of functionality, and with each potential change to service charge policy, the need to update every subclass. As such, this current polymorphic solution is not scalable. In this assignment the Strategy Pattern will be applied to simplify and add scalability to the service charge functionality. In addition, the Observer Pattern will be introduced. Using the Observer Pattern a client will be notified whenever a large transaction takes place and/or whenever an account balance drops below a minimum value.

### Assignment-4

In this assignment, I will create a responsive Windows application using PySide6, with a focus on event handling to ensure our application can interact dynamically with user actions. The assignment will use inheritance, to extend provided superclasses with predefined window design, illustrating the power and flexibility of the object-oriented programming paradigm. Additionally, I will effectively manage application data by reading from files and organizing this data into dictionaries, which will serve as the backbone for processing and manipulation within the app. This assignment will bolster my understanding of event-driven programming as well as enhance my skills in data management, providing a holistic approach to developing modern applications with PySide6.

### Assignment-5

In this assignment, The project will be wrapped up by generating html help files for each of the classes based on the docstrings coded throughout the semester. As well, the project will be packaged up into a user-friendly installer such that it may be distributed to users.

## User Stories

1. As a Software Development Manager, I want to develop robust and flexible Bank Account and Client classes, so that they can serve as a solid foundation for the evolving needs of our banking system, ensuring it can handle a variety of banking transactions securely and efficiently as the project scales.
2. As a Bank Operations Manager, I want the banking software to implement distinct service charge calculation methods for Chequing, Investment, and Savings accounts, so that we can ensure fairness, transparency, and customer satisfaction by accurately reflecting the cost of services for each account type.
3. As a Banking Software Supervisor, I want a flexible solution for managing transaction fees, so that we can easily adapt to varying and future transaction fee requirements without extensive modifications to the core banking classes.
4. As a bank teller, I need to be able to look up client information, so that I can access, maintain, and provide service for their accounts.
5. As a software developer, I want to be able to access HTML-style documentation for custom classes, so that I can easily understand the functionality and usage of custom classes within the codebase.
6. As a user, I want to be able to install and run custom software, so that I can do my work without worrying about software dependencies.

## Technology Stack

- Language: Python 3
- GUI Framework: PySide6 (Qt for Python)
- Validation Library: email-validator
- Testing Framework: unittest (Python Standard Library)
- Documentation: Sphinx
- Distribution: PyInstaller and Inno Setup
- Version Control: Git and GitHub

## Installation

Option 1: Using the Windows Installer

1. Locate the installer executable.
2. Run the installer and follow the setup wizard instructions.
3. Launch BankAccount Manager from the shortcut.

Option 2: Running from Source

1. Clone the repository: `git clone https://github.com/RayHong1113/hong-ray-comp-2327-project.git`
2. Navigate to the project directory: `cd hong-ray-comp-2327-project`
3. Create and activate a virtual environment (optional): `python -m venv .venv` and `.venv\Scripts\activate`
4. Install the required dependencies: `pip install PySide6 email-validator`
5. Run the GUI application: `python main.py`
6. Run the unit tests: `python -m unittest discover -s tests`

## Author

Ray Hong - 0435747
