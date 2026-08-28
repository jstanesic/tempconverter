import os

os.environ.setdefault("DB_USER", "tempconverter_user")
os.environ.setdefault("DB_PASS", "TempPass2026!")
os.environ.setdefault("DB_HOST", "tempconverter-mysql")
os.environ.setdefault("DB_NAME", "tempconverter")
os.environ.setdefault("STUDENT", "Paulina Pavicic")
os.environ.setdefault("COLLEGE", "Algebra Bernays University")

from app import celsius_to_fahrenheit


def test_zero_celsius_equals_thirty_two_fahrenheit():
    assert celsius_to_fahrenheit(0) == 32.0


def test_twenty_five_celsius_equals_seventy_seven_fahrenheit():
    assert celsius_to_fahrenheit(25) == 77.0


def test_one_hundred_celsius_equals_two_hundred_twelve_fahrenheit():
    assert celsius_to_fahrenheit(100) == 212.0


def test_negative_forty_has_same_value_in_both_scales():
    assert celsius_to_fahrenheit(-40) == -40.0


def test_decimal_value_is_rounded_to_two_decimal_places():
    assert celsius_to_fahrenheit(36.6) == 97.88
