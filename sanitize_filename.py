"""
Helper functions for generating safe file names from arbitrary text input.

This script removes or replaces invalid characters and keeps the name short enough
to be safely used in file systems or URLs. It is intentionally written in a clear,
readable way for small projects or quick utilities.
"""

import re

def sanitize_filename(name: str, max_length: int = 100) -> str:
    """
    Returns a "safe" file name:
    - Replaces spaces with dashes
    - Removes disallowed characters (keeps only letters, digits, dash, underscore, dot)
    - Trims leading/trailing dots or dashes
    - Shortens to `max_length` if too long
    """
    if not isinstance(name, str):
        raise TypeError("Expected a string for 'name'")

    # Remove extra spaces
    s = name.strip()

    # Replace spaces with a single dash
    s = re.sub(r'\s+', '-', s)

    # Keep only allowed characters
    s = re.sub(r'[^A-Za-z0-9\-\_\.]', '', s)

    # Remove leading/trailing dots or dashes
    s = s.strip('-.')
    
    # Limit the length
    if len(s) > max_length:
        s = s[:max_length].rstrip('-.')
    
    # Default fallback
    if not s:
        s = 'file'

    return s


if __name__ == "__main__":
    examples = [
        "  My résumé (final).pdf  ",
        "project:alpha/v2!!",
        "    ",
    ]
    for e in examples:
        print(f"Original: {e!r} -> Sanitized: {sanitize_filename(e)}")
