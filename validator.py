import re


def validate_email(email):
    """
    Check the basic format of an email address.
    This does not verify mailbox existence or deliverability.
    """
    email = email.strip()

    if not email:
        return False, "Please enter an email address."

    if " " in email:
        return False, "Email address cannot contain spaces."

    pattern = (
        r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+"
        r"@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$"
    )

    if re.fullmatch(pattern, email):
        return True, "Email format looks valid."

    return False, "Invalid email format. Example: name@example.com"
