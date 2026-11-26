"""Überprüfung von Passwörtern."""


def check_password(password):
    """Prüft ein Passwort und gibt eine Liste mit Fehlermeldungen zurück."""
    if not isinstance(password, str):
        raise TypeError("Passwort muss ein String sein")

    rules = [
        (len(password) >= 8, "mindestens 8 Zeichen"),
        (any(c.isdigit() for c in password), "mindestens eine Ziffer"),
        (any(c.isupper() for c in password), "mindestens ein Grossbuchstabe"),
        (any(c in "!?@#$%&*+-_." for c in password), "mindestens ein Sonderzeichen"),
    ]

    return [message for valid, message in rules if not valid]
