"""Test cases for validation system."""

import pytest
from datetime import datetime
from app.domain.validators.field_validators import (
    EmailValidator,
    PhoneValidator,
    DateValidator,
    NameValidator,
    DepartmentValidator,
    RoleValidator,
)


@pytest.mark.parametrize(
    "email,is_valid",
    [
        ("test@example.com", True),
        ("invalid-email", False),
        ("test@.com", False),
        ("", False),
        (None, False),
    ],
)
def test_email_validator(email, is_valid):
    """Test email validation."""
    validator = EmailValidator()
    result, _ = validator.validate(email)
    assert result == is_valid


@pytest.mark.parametrize(
    "phone,is_valid",
    [
        ("+1234567890", True),
        ("123-456-7890", True),
        ("abc", False),
        ("", False),
        (None, True),  # Optional field
    ],
)
def test_phone_validator(phone, is_valid):
    """Test phone validation."""
    validator = PhoneValidator()
    result, _ = validator.validate(phone)
    assert result == is_valid


def test_date_validator():
    """Test date validation."""
    validator = DateValidator()
    now = datetime.now()
    future = datetime(2026, 1, 1)

    assert validator.validate(now)[0] == True
    assert validator.validate(future)[0] == False
    assert validator.validate(None)[0] == False


@pytest.mark.parametrize(
    "name,is_valid",
    [
        ("João Silva", True),
        ("A", False),  # Too short
        ("123", False),  # Numbers not allowed
        ("", False),
        (None, False),
    ],
)
def test_name_validator(name, is_valid):
    """Test name validation."""
    validator = NameValidator()
    result, _ = validator.validate(name)
    assert result == is_valid


@pytest.mark.parametrize(
    "department,is_valid",
    [
        ("TI", True),
        ("RH", True),
        ("A", False),  # Too short
        ("", False),
        (None, True),  # Optional field
    ],
)
def test_department_validator(department, is_valid):
    """Test department validation."""
    validator = DepartmentValidator()
    result, _ = validator.validate(department)
    assert result == is_valid
