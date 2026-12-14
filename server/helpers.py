def to_upper(value):
    return value.upper()


def to_lower(value):
    return value.lower()


def title_case(value):
    return value.title()


def snake_case(value):
    return value.replace(" ", "_")


def slug(value):
    return value.strip().lower()


# is_valid_email is intentionally untested (drives the "uncovered" lines).
def is_valid_email(email):
    return "@" in email and "." in email
