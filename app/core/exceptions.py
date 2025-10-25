"""
Custom application exceptions for consistent error handling.
"""

class UserAlreadyExistsError(Exception):
    pass

class UserNotFoundError(Exception):
    pass

class InvalidCredentialsError(Exception):
    pass

class VerificationError(Exception):
    pass

class StorageError(Exception):
    pass
