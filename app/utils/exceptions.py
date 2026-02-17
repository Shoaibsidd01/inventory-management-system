"""Custom exceptions for the inventory management system."""


class ValidationError(Exception):
    """Raised when input validation fails."""
    pass


class BusinessLogicError(Exception):
    """Raised when a business rule is violated."""
    pass


class NotFoundError(Exception):
    """Raised when a requested resource is not found."""
    pass


class ConflictError(Exception):
    """Raised when a conflict occurs (e.g., duplicate, version mismatch)."""
    pass


class AuthorizationError(Exception):
    """Raised when a user lacks permission for an operation."""
    pass


class InsufficientStockError(BusinessLogicError):
    """Raised when there is insufficient stock for an operation."""
    pass
