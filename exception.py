# custom exceptions for the application

class HospitalError(Exception):
    """Base class for hospital-related exceptions."""
    pass

class PatientNotFoundError(HospitalError):
    """Exception raised when a patient is not found in the database."""
    pass

class InvalidInputError(HospitalError):
    """Exception raised for invalid input data."""
    pass

# Used for database connection errors
# class DatabaseConnectionError(HospitalError):
#     """Exception raised when there is a database connection error."""
#     pass

class DoctorNotFoundError(HospitalError):
    """Exception raised when a doctor is not found in the database."""
    pass

class AppointmentNotFoundError(HospitalError):
    """Exception raised when an appointment is not found in the database."""
    pass
