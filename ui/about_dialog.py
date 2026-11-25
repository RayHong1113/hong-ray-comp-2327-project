"""Defines the AboutDialog class."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDialog, QLabel, QPushButton, QVBoxLayout

__author__ = "Ray Hong"
__version__ = "1.0.0"


class AboutDialog(QDialog):
    """Represents the About dialog window for the application."""

    def __init__(self):
        """Initializes a new instance of the AboutDialog class."""

        super().__init__()

        # Set the window title and fixed size
        self.setWindowTitle("Yarrow-Mullein Bank :: About")
        self.setFixedSize(400, 260)

        # Create a vertical layout for the dialog
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(10)

        # Create and configure the labels and button for the dialog
        description_label = QLabel(
            "A desktop banking application for looking up client "
            "information, viewing bank accounts, and processing "
            "deposit and withdrawal transactions."
        )
        description_label.setWordWrap(True)
        description_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        description_label.setStyleSheet("font-size: 12px;")

        title_label = QLabel("Yarrow-Mullein Bank Client Services")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("font-size: 16px; font-weight: bold;")

        version_label = QLabel(f"Version {__version__}")
        version_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        version_label.setStyleSheet(
            "font-size: 11px; font-weight: bold; color: #555555;"
        )

        author_label = QLabel(f"Author: {__author__}")
        author_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        author_label.setStyleSheet("font-size: 11px; color: #444444;")

        email_label = QLabel("Email: ghong44 [at] academic.rrc.ca")
        email_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        email_label.setStyleSheet("font-size: 11px; color: #444444;")

        ok_button = QPushButton("OK")
        ok_button.setFixedWidth(80)
        ok_button.clicked.connect(self.close)

        # Add widgets to the layout
        layout.addWidget(title_label)
        layout.addWidget(description_label)
        layout.addWidget(version_label)
        layout.addWidget(author_label)
        layout.addWidget(email_label)
        layout.addWidget(ok_button, alignment=Qt.AlignmentFlag.AlignCenter)
