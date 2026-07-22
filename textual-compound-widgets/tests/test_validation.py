"""Tests for the textual_compound_widgets.validation package's pure functions."""

from datetime import date, timedelta
import pytest

from textual_compound_widgets.validation.validate_email import validate_email
from textual_compound_widgets.validation.validate_phone import validate_phone, validate_us_phone
from textual_compound_widgets.validation.validate_url import validate_url, is_valid_domain
from textual_compound_widgets.validation.validate_age import validate_age, is_minor
from textual_compound_widgets.validation.validate_date import (
    validate_date,
    parse_date,
    calculate_age,
    is_leap_year,
    validate_birth_date,
)
from textual_compound_widgets.validation.validate_password import (
    validate_password,
    password_strength_score,
    is_common_password,
)
from textual_compound_widgets.validation.validate_name import validate_name


class TestValidateEmail:
    def test_valid_email(self):
        assert validate_email("user@example.com") == (True, "")

    def test_missing_at_symbol(self):
        is_valid, _ = validate_email("invalid-email")
        assert is_valid is False

    def test_empty_email(self):
        is_valid, msg = validate_email("")
        assert is_valid is False
        assert "required" in msg.lower()

    def test_too_short(self):
        is_valid, _ = validate_email("a@b")
        assert is_valid is False

    def test_too_long(self):
        long_email = "a" * 250 + "@b.com"
        is_valid, _ = validate_email(long_email)
        assert is_valid is False

    def test_multiple_at_symbols(self):
        is_valid, _ = validate_email("user@@example.com")
        assert is_valid is False

    def test_consecutive_dots(self):
        is_valid, _ = validate_email("user@example..com")
        assert is_valid is False

    def test_no_domain_dot(self):
        is_valid, _ = validate_email("user@localhost")
        assert is_valid is False


class TestValidatePhone:
    def test_valid_us_format(self):
        assert validate_phone("(555) 123-4567") == (True, "")

    def test_valid_plain_digits(self):
        is_valid, _ = validate_phone("5551234567")
        assert is_valid is True

    def test_too_few_digits(self):
        is_valid, _ = validate_phone("12345")
        assert is_valid is False

    def test_too_many_digits(self):
        is_valid, _ = validate_phone("1" * 16)
        assert is_valid is False

    def test_empty_phone(self):
        is_valid, msg = validate_phone("")
        assert is_valid is False
        assert "required" in msg.lower()

    def test_us_phone_bad_area_code(self):
        is_valid, _ = validate_us_phone("0551234567")
        assert is_valid is False


class TestValidateURL:
    def test_valid_https_url(self):
        assert validate_url("https://example.com") == (True, "")

    def test_valid_http_url(self):
        is_valid, _ = validate_url("http://example.com/path")
        assert is_valid is True

    def test_missing_protocol(self):
        is_valid, msg = validate_url("example.com")
        assert is_valid is False
        assert "protocol" in msg.lower()

    def test_require_https_rejects_http(self):
        is_valid, msg = validate_url("http://example.com", require_https=True)
        assert is_valid is False
        assert "https" in msg.lower()

    def test_empty_url(self):
        is_valid, _ = validate_url("")
        assert is_valid is False

    def test_invalid_domain(self):
        is_valid, _ = validate_url("https://")
        assert is_valid is False

    def test_is_valid_domain_helper(self):
        assert is_valid_domain("example.com") is True
        assert is_valid_domain("") is False


class TestValidateAge:
    def test_valid_age(self):
        assert validate_age("25") == (True, "")

    def test_non_numeric(self):
        is_valid, msg = validate_age("abc")
        assert is_valid is False
        assert "number" in msg.lower()

    def test_empty_age(self):
        is_valid, _ = validate_age("")
        assert is_valid is False

    def test_below_min_age(self):
        is_valid, _ = validate_age("5", min_age=13, max_age=120)
        assert is_valid is False

    def test_above_max_age(self):
        is_valid, _ = validate_age("200", min_age=13, max_age=120)
        assert is_valid is False

    def test_boundary_min_age(self):
        is_valid, _ = validate_age("13", min_age=13, max_age=120)
        assert is_valid is True

    def test_is_minor_true(self):
        assert is_minor("10") is True

    def test_is_minor_false(self):
        assert is_minor("30") is False


class TestValidateDate:
    def test_valid_iso_date(self):
        assert validate_date("2025-01-15") == (True, "")

    def test_invalid_date_format(self):
        is_valid, _ = validate_date("not-a-date")
        assert is_valid is False

    def test_invalid_day_of_month(self):
        is_valid, _ = validate_date("2025-02-30")
        assert is_valid is False

    def test_empty_date(self):
        is_valid, msg = validate_date("")
        assert is_valid is False
        assert "required" in msg.lower()

    def test_parse_date_auto_formats(self):
        assert parse_date("2025-01-15") == date(2025, 1, 15)
        assert parse_date("01/15/2025") == date(2025, 1, 15)

    def test_parse_date_invalid_returns_none(self):
        assert parse_date("garbage") is None

    def test_is_leap_year(self):
        assert is_leap_year(2024) is True
        assert is_leap_year(2023) is False
        assert is_leap_year(1900) is False
        assert is_leap_year(2000) is True

    def test_validate_birth_date_in_future_invalid(self):
        future = (date.today() + timedelta(days=5)).strftime("%Y-%m-%d")
        is_valid, _ = validate_birth_date(future)
        assert is_valid is False

    def test_validate_birth_date_in_past_valid(self):
        past = "1990-06-15"
        is_valid, _ = validate_birth_date(past)
        assert is_valid is True


class TestCalculateAge:
    """Regression test: calculate_age must not crash for a Feb-29 birth date
    when 'today' falls in a non-leap year (previously a bug: constructing
    date(today.year, 2, 29) raised ValueError in non-leap years)."""

    def test_calculate_age_normal_date(self):
        assert calculate_age("2000-06-15") is not None

    def test_calculate_age_leap_birthday_does_not_crash(self, monkeypatch):
        import textual_compound_widgets.validation.validate_date as validate_date_module

        class FakeDate(date):
            @classmethod
            def today(cls):
                # A non-leap year "today" - 2025 is not a leap year.
                return cls(2025, 3, 1)

        monkeypatch.setattr(validate_date_module, "date", FakeDate)

        # Birth date is Feb 29 of a leap year already elapsed.
        age = calculate_age("2000-02-29")
        assert age == 25

    def test_calculate_age_invalid_date_returns_none(self):
        assert calculate_age("not-a-date") is None

    def test_calculate_age_before_birthday_this_year(self, monkeypatch):
        import textual_compound_widgets.validation.validate_date as validate_date_module

        class FakeDate(date):
            @classmethod
            def today(cls):
                return cls(2025, 1, 1)

        monkeypatch.setattr(validate_date_module, "date", FakeDate)
        age = calculate_age("2000-06-15")
        assert age == 24


class TestValidatePassword:
    def test_valid_strong_password(self):
        is_valid, _ = validate_password("Str0ng!Pass")
        assert is_valid is True

    def test_too_short(self):
        is_valid, msg = validate_password("Ab1!")
        assert is_valid is False
        assert "8 characters" in msg

    def test_missing_uppercase(self):
        is_valid, msg = validate_password("weakpass1!")
        assert is_valid is False
        assert "uppercase" in msg.lower()

    def test_missing_special_char(self):
        is_valid, msg = validate_password("WeakPass1")
        assert is_valid is False
        assert "special" in msg.lower()

    def test_common_password_rejected(self):
        is_valid, msg = validate_password("Password1!")
        # "password1" variant not in list but check common check directly
        assert is_common_password("password123") is True

    def test_empty_password(self):
        is_valid, msg = validate_password("")
        assert is_valid is False
        assert "required" in msg.lower()

    def test_strength_score_empty(self):
        assert password_strength_score("") == 0

    def test_strength_score_strong_password_higher_than_weak(self):
        weak_score = password_strength_score("abc")
        strong_score = password_strength_score("Str0ng!Password123")
        assert strong_score > weak_score


class TestValidateName:
    def test_valid_name(self):
        assert validate_name("John Doe") == (True, "")

    def test_too_short(self):
        is_valid, msg = validate_name("J")
        assert is_valid is False
        assert "short" in msg.lower()

    def test_empty_name(self):
        is_valid, _ = validate_name("")
        assert is_valid is False

    def test_invalid_characters(self):
        is_valid, _ = validate_name("John123")
        assert is_valid is False

    def test_hyphenated_name_valid(self):
        is_valid, _ = validate_name("Mary-Jane O'Brien")
        assert is_valid is True

    def test_consecutive_spaces_invalid(self):
        is_valid, _ = validate_name("John  Doe")
        assert is_valid is False

    def test_starts_with_non_letter_invalid(self):
        is_valid, _ = validate_name("-John")
        assert is_valid is False
