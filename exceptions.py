"""
Exceptions Module
Custom exceptions for the hospital system.
"""


class DoctorNotFoundError(Exception):
    """Raised when a doctor ID does not exist."""
    pass


class PatientNotFoundError(Exception):
    """Raised when a patient ID does not exist."""
    pass


class AppointmentNotFoundError(Exception):
    """Raised when an appointment ID does not exist."""
    pass


class DoctorFullError(Exception):
    """Raised when a doctor already has the maximum appointments for a day."""
    pass


class InvalidDateError(Exception):
    """Raised when the date format is wrong or the date is in the past."""
    pass