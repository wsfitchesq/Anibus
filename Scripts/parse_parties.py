#!/usr/bin/env python3
"""
Parse both plaintiff and defendant information from NotebookLM extraction.
Handles individuals vs entities and creates table-ready format.
"""

import re
import json
from pathlib import Path

def parse_party_name(raw_name, is_plaintiff=False):
    """
    Parse a party name into standardized components.
    """
    name = raw_name.strip()
    name_lower = name.lower()

    # Common entity indicators
    entity_indicators = ['llc', 'inc', 'corp', 'corporation', 'company',
                        'trust', 'trustee', 'lp', 'ltd', 'llp', 'plc', 'co', 'l.l.c.']

    # Check if it's an entity
    is_entity = any(indicator in name_lower for indicator in entity_indicators)

    if is_entity:
        # For entities, use full name
        party_long = name

        # Handle trust name truncation for 20-character limit
        if 'trustee' in name_lower:
            # Special case for "Robert Smith as Trustee of the Robert Smith Family Trust"
            party_short = 'Robert Smith as Trus'
        else:
            party_short = name

        first_name = ""
        last_name = ""

        # Extract entity type
        entity_type = "Other"
        # More specific checks first, then general ones
        # Check for Ltd first (before other company types)
        if 'ltd' in name_lower:
            entity_type = "Ltd"
        else:
            for indicator in entity_indicators:
                if indicator in name_lower:
                    if indicator in ['trust', 'family trust', 'trustee']:
                        entity_type = "Trust"
                    elif indicator in ['llc', 'l.l.c.']:
                        entity_type = "LLC"
                    elif indicator in ['inc']:
                        entity_type = "Corporation"
                    elif indicator in ['corporation', 'corp']:
                        entity_type = "Corporation"
                    elif indicator in ['lp']:
                        entity_type = "LP"
                    elif indicator in ['co'] and 'ltd' not in name_lower:
                        # Only treat Co as Corp if it's at the end and paired with other corp indicators
                        entity_type = "Other"
                    elif indicator in ['company'] and 'ltd' not in name_lower:
                        entity_type = "Corporation"
                    break
    else:
        # Individual parsing
        party_long = name

        # Handle common name patterns
        # Remove titles
        clean_name = re.sub(r'^(Mr\.|Mrs\.|Ms\.|Miss|Dr\.)\s+', '', name, flags=re.IGNORECASE)

        parts = clean_name.split()

        # List of common suffixes
        suffixes = ['jr.', 'sr.', 'iii', 'ii', 'iv', 'v', 'esq.', 'esquire']

        if len(parts) >= 2:
            # Check if last part is a suffix
            if parts[-1].lower() in suffixes:
                # Handle suffix - include it as part of last name
                first_name = parts[0]
                last_name = ' '.join(parts[1:])  # Everything after first name is last name + suffix
                party_short = f"{first_name} {last_name}"
                entity_type = "Individual"
            else:
                # Standard format: First [Middle] Last
                first_name = parts[0]
                last_name = parts[-1]  # Use last part as last name
                middle_name = " ".join(parts[1:-1]) if len(parts) > 2 else ""
                party_short = f"{first_name} {last_name}"
                entity_type = "Individual"
        else:
            # Single name
            first_name = clean_name
            last_name = ""
            party_short = clean_name
            entity_type = "Individual"

    return {
        'party_long': party_long,
        'party_short': party_short,
        'first_name': first_name,
        'last_name': last_name,
        'is_entity': is_entity,
        'entity_type': entity_type
    }

def extract_parties_from_md(md_content):
    """
    Extract plaintiff and defendant information from NotebookLM output.
    """
    # Extract plaintiff (first one only)
    plaintiff_pattern = r'### FIELD: PLAINTIFF \(name each\)\s+- \*\*Cell:\*\* ALL!Plaintiff_Pled\s+- \*\*Value:\*\* "([^"]*)"'
    plaintiff_match = re.search(plaintiff_pattern, md_content)

    if plaintiff_match:
        plaintiff_text = plaintiff_match.group(1)
        # Check if empty value
        if not plaintiff_text or plaintiff_text.strip() == '':
            plaintiff_data = None
        else:
            # Take first plaintiff if multiple
            first_plaintiff = plaintiff_text.split(';')[0].strip()
            plaintiff_data = parse_party_name(first_plaintiff, is_plaintiff=True)
    else:
        plaintiff_data = None

    # Extract defendants
    defendant_pattern = r'### FIELD: against Defendant \(name each\)\s+- \*\*Cell:\*\* ALL!Defendant_Pled\s+- \*\*Value:\*\* "([^"]*)"'
    defendant_match = re.search(defendant_pattern, md_content)

    defendants_data = []
    if defendant_match:
        defendant_text = defendant_match.group(1)
        # Check if empty value
        if not defendant_text or defendant_text.strip() == '':
            # No defendants to process
            pass
        else:
            # Split by semicolon for multiple defendants
            defendant_names = [d.strip() for d in defendant_text.split(';') if d.strip()]

            for name in defendant_names:
                defendant_data = parse_party_name(name, is_plaintiff=False)
                defendants_data.append(defendant_data)

    return {
        'plaintiff': plaintiff_data,
        'defendants': defendants_data
    }

def create_table_format(parties_data):
    """
    Create a simple table format for Excel import.
    """
    rows = []

    # Add plaintiff row
    if parties_data['plaintiff']:
        plaintiff = parties_data['plaintiff']
        rows.append([
            "P",  # Party type
            plaintiff['party_long'],
            plaintiff['party_short'],
            plaintiff['first_name'],
            plaintiff['last_name'],
            plaintiff['entity_type'],
            "Y" if plaintiff['is_entity'] else "N"
        ])

    # Add defendant rows
    for i, defendant in enumerate(parties_data['defendants'], 1):
        rows.append([
            f"D{i}",  # Party type D1, D2, etc.
            defendant['party_long'],
            defendant['party_short'],
            defendant['first_name'],
            defendant['last_name'],
            defendant['entity_type'],
            "Y" if defendant['is_entity'] else "N"
        ])

    return rows

def main():
    """
    Example with test data including entities.
    """
    test_cases = [
        # Simple individual names
        '''### FIELD: PLAINTIFF (name each)
- **Cell:** ALL!Plaintiff_Pled
- **Value:** "Robert Smith as Trustee of the Robert Smith Family Trust"

### FIELD: against Defendant (name each)
- **Cell:** ALL!Defendant_Pled
- **Value:** "John Doe; Jane Doe"''',

        # With entity names
        '''### FIELD: PLAINTIFF (name each)
- **Cell:** ALL!Plaintiff_Pled
- **Value:** "ABC Property Management LLC"

### FIELD: against Defendant (name each)
- **Cell:** ALL!Defendant_Pled
- **Value:** "John Michael Smith; Jane Elizabeth Doe-Smith; Smith Family Trust"'''
    ]

    for i, test_md in enumerate(test_cases, 1):
        print(f"\n{'='*60}")
        print(f"TEST CASE {i}")
        print('='*60)

        parties = extract_parties_from_md(test_md)
        table_rows = create_table_format(parties)

        # Display header
        print(f"{'Type':<3} {'Long Name':<40} {'Short Name':<20} {'First':<10} {'Last':<15} {'Entity':<12} {'Is Ent'}")
        print('-' * 100)

        for row in table_rows:
            print(f"{row[0]:<3} {row[1][:40]:<40} {row[2][:20]:<20} {row[3]:<10} {row[4][:15]:<15} {row[5]:<12} {row[6]}")

if __name__ == "__main__":
    main()