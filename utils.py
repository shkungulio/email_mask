import re

def mask_email(email):
    """
    Masks an email address by replacing the characters before the "@" symbol with asterisks, except for the first and last character.

    Args:
        email (str): The email address to be masked.

    Returns:
        str: The masked email address.
    """
    # Split the email into local part and domain
    local_part, domain = email.split('@')
    
    # If the local part is less than or equal to 2 characters, return it as is
    if len(local_part) <= 2:
        return email
    
    # Mask the local part except for the first and last character
    masked_local_part = local_part[0] + '*' * (len(local_part) - 2) + local_part[-1]
    
    # Combine the masked local part with the domain
    masked_email = masked_local_part + '@' + domain
    
    return masked_email