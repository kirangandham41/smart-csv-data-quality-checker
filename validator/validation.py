
import re


def validate_csv_records(rows):
    valid_records = []
    invalid_records = []
    seen_records = set()

    for row_number, row in enumerate(rows, start=2):

        errors = []

        name = (row.get('name') or '').strip()
        email = (row.get('email') or '').strip()
        phone = (row.get('phone') or '').strip()

        # Check missing name
        if not name:
            errors.append("Missing name")

        # Check missing email
        if not email:
            errors.append("Missing email")

        # Check email format
        elif not re.match(
            r'^[\w.+-]+@[\w-]+\.[\w.-]+$',
            email
        ):
            errors.append("Invalid email format")

        # Check missing phone
        if not phone:
            errors.append("Missing phone number")

        # Check phone format
        elif not re.fullmatch(r'\+?\d{10,15}', phone):
            errors.append("Invalid phone number")

        # Check duplicate records
        record_key = (
            name.lower(),
            email.lower(),
            phone
        )

        if record_key in seen_records:
            errors.append("Duplicate record")
        else:
            seen_records.add(record_key)

        # Store results
        result = {
            'row_number': row_number,
            'name': name,
            'email': email,
            'phone': phone,
            'errors': errors,
        }

        if errors:
            invalid_records.append(result)
        else:
            valid_records.append(result)

    return valid_records, invalid_records
