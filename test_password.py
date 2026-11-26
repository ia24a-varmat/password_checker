"""Unit Tests für den Passwortprüfer."""

import pytest
from password import check_password


def test_valid_password():
    """Runde 1: Gültiges Passwort."""
    assert check_password("Sommer24!") == []


def test_short_password():
    """Runde 2: Passwort ist zu kurz."""
    assert check_password("Abc12!") == ["mindestens 8 Zeichen"]


def test_exactly_eight_characters():
    """Runde 2: Grenzwert von genau 8 Zeichen."""
    assert check_password("Somme24!") == []


def test_no_digit():
    """Runde 3: Passwort ohne Ziffer."""
    assert check_password("Sommerabc!") == ["mindestens eine Ziffer"]


def test_no_uppercase():
    """Runde 4: Passwort ohne Grossbuchstaben."""
    assert check_password("sommer24!") == [
        "mindestens ein Grossbuchstabe"
    ]


def test_no_special_character():
    """Runde 5: Passwort ohne Sonderzeichen."""
    assert check_password("Sommer24") == [
        "mindestens ein Sonderzeichen"
    ]


def test_all_rules_violated():
    """Runde 6: Alle vier Regeln werden verletzt."""
    assert check_password("abc") == [
        "mindestens 8 Zeichen",
        "mindestens eine Ziffer",
        "mindestens ein Grossbuchstabe",
        "mindestens ein Sonderzeichen"
    ]


def test_empty_password():
    """Runde 6: Leeres Passwort."""
    assert check_password("") == [
        "mindestens 8 Zeichen",
        "mindestens eine Ziffer",
        "mindestens ein Grossbuchstabe",
        "mindestens ein Sonderzeichen"
    ]


@pytest.mark.parametrize("password", [None, 12345678])
def test_invalid_type(password):
    """Runde 7: Passwort ist kein String."""
    with pytest.raises(TypeError):
        check_password(password)