import re

def clean_text(text):
    """
    Clean extracted document text.
    """

    # Remove unwanted control characters
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', text)

    # Replace multiple spaces with a single space
    text = re.sub(r'[ \t]+', ' ', text)

    # Remove excessive empty lines
    text = re.sub(r'\n{3,}', '\n\n', text)

    # Remove leading and trailing spaces
    text = text.strip()

    return text

