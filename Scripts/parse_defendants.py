#!/usr/bin/env python3
"""
Parse defendant names from NotebookLM extraction output.
Takes "John Doe; Jane Doe" format and creates structured data.
"""

import re
import json
import csv
from pathlib import Path

def parse_defendant_name(raw_name):
    """
    Parse a single defendant name into components.
    """
    # Clean up the name
    name = raw_name.strip()

    # Handle business entities differently
    entity_indicators = ['llc', 'inc', 'corp', 'corporation', 'company', 'trust', 'lp', 'ltd']
    is_entity = any(indicator in name.lower() for indicator in entity_indicators)

    if is_entity:
        # For entities, use full name as both long and short
        defendant_long = name
        defendant_short = name
        first_name = ""
        last_name = ""  # Entities don't have first/last names
    else:
        # For individuals, parse first/last
        defendant_long = name

        # Split by common patterns
        parts = name.split()
        if len(parts) >= 2:
            # Standard "First Last" format
            first_name = parts[0]
            last_name = " ".join(parts[1:])  # Handle middle names/initials
            defendant_short = f"{first_name} {last_name}"
        else:
            # Single name case
            first_name = name
            last_name = ""
            defendant_short = name

    return {
        'defendant_long': defendant_long,
        'defendant_short': defendant_short,
        'first_name': first_name,
        'last_name': last_name,
        'is_entity': is_entity
    }

def extract_defendants_from_md(md_content):
    """
    Extract defendant names from NotebookLM markdown output.
    """
    # Look for the defendant field
    pattern = r'### FIELD: against Defendant \(name each\)\s+- \*\*Cell:\*\* ALL!Defendant_Pled\s+- \*\*Value:\*\* "([^"]*)"'
    match = re.search(pattern, md_content)

    if not match:
        return []

    # Split by semicolon to get individual defendants
    defendant_list = match.group(1)
    defendants = [d.strip() for d in defendant_list.split(';') if d.strip()]

    parsed_defendants = []
    for defendant in defendants:
        parsed = parse_defendant_name(defendant)
        parsed_defendants.append(parsed)

    return parsed_defendants

def main():
    """
    Example usage.
    """
    # Sample NotebookLM extraction output
    sample_md = '''
### FIELD: COUNTY OF
- **Cell:** ALL!County2
- **Value:** "Los Angeles County"

### FIELD: PLAINTIFF (name each)
- **Cell:** ALL!Plaintiff_Pled
- **Value:** "HONG LI"

### FIELD: against Defendant (name each)
- **Cell:** ALL!Defendant_Pled
- **Value:** "John Doe; Jane Doe"
'''

    defendants = extract_defendants_from_md(sample_md)

    print("Parsed Defendants:")
    for i, defendant in enumerate(defendants, 1):
        print(f"\nDefendant {i}:")
        print(f"  Long name: {defendant['defendant_long']}")
        print(f"  Short name: {defendant['defendant_short']}")
        print(f"  First name: {defendant['first_name']}")
        print(f"  Last name: {defendant['last_name']}")
        print(f"  Is entity: {defendant['is_entity']}")

if __name__ == "__main__":
    main()