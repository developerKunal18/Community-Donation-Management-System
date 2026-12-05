from datetime import datetime


def validate_text(value, field_name):
    value = value.strip()

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    return value


def validate_date(value):
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return value
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")


def validate_amount(value):
    try:
        amount = float(value)

        if amount <= 0:
            raise ValueError

        return round(amount, 2)

    except ValueError:
        raise ValueError("Enter a valid amount greater than zero.")


def validate_phone(value):
    value = value.strip()

    if not value:
        return ""

    if not value.isdigit() or not 7 <= len(value) <= 15:
        raise ValueError("Enter a valid phone number.")

    return value


def validate_donation_type(value):
    value = value.strip().lower()

    if value not in ("cash", "item"):
        raise ValueError("Donation type must be cash or item.")

    return value


def validate_status(value):
    allowed = ("received", "distributed", "pending")
    value = value.strip().lower()

    if value not in allowed:
        raise ValueError(
            "Status must be Received, Distributed, or Pending."
        )

    return value.capitalize()
