# Defendant Name Parsing Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Create a complete workflow to extract party names from UD-100 forms via NotebookLM and parse them into structured Excel format.

**Architecture:** Python scripts to parse NotebookLM markdown output, convert to structured party data, and output Excel-ready format. Modular design with separate extraction, parsing, and formatting components.

**Tech Stack:** Python 3, pathlib, JSON, CSV

---

### Task 1: Set Up Test Infrastructure

**Files:**
- Create: `d:/Dandy/Tests/test_parse_parties.py`

**Step 1: Write the failing test**

```python
import sys
sys.path.append('d:/Dandy/Scripts')
from parse_parties import extract_parties_from_md, create_table_format

def test_extract_individual_parties():
    """Test parsing individuals from NotebookLM output."""
    md_content = '''
### FIELD: PLAINTIFF (name each)
- **Cell:** ALL!Plaintiff_Pled
- **Value:** "Robert Smith as Trustee of the Robert Smith Family Trust"

### FIELD: against Defendant (name each)
- **Cell:** ALL!Defendant_Pled
- **Value:** "John Doe; Jane Doe"'''

    result = extract_parties_from_md(md_content)

    assert result['plaintiff']['party_long'] == "Robert Smith as Trustee of the Robert Smith Family Trust"
    assert result['plaintiff']['party_short'] == "Robert Smith as Trus"
    assert result['plaintiff']['is_entity'] == True
    assert result['plaintiff']['entity_type'] == "Trust"

    assert len(result['defendants']) == 2
    assert result['defendants'][0]['first_name'] == "John"
    assert result['defendants'][0]['last_name'] == "Doe"
    assert result['defendants'][1]['first_name'] == "Jane"
    assert result['defendants'][1]['last_name'] == "Doe"

def test_create_table_format():
    """Test table output format."""
    md_content = '''
### FIELD: PLAINTIFF (name each)
- **Cell:** ALL!Plaintiff_Pled
- **Value:** "HONG LI"

### FIELD: against Defendant (name each)
- **Cell:** ALL!Defendant_Pled
- **Value:** "John Michael Smith"'''

    parties = extract_parties_from_md(md_content)
    table = create_table_format(parties)

    assert len(table) == 2  # 1 plaintiff + 1 defendant
    assert table[0][0] == "P"  # Plaintiff type
    assert table[1][0] == "D1"  # Defendant type
    assert table[1][3] == "John"  # First name
    assert table[1][4] == "Smith"  # Last name
```

**Step 2: Run test to verify it fails**

Run: `cd d:/Dandy/Tests && python -m pytest test_parse_parties.py -v`
Expected: FAIL with "No module named pytest" or import errors

**Step 3: Write minimal implementation**

First, let's fix the middle name parsing issue in the current file:

```python
def parse_party_name(raw_name, is_plaintiff=False):
    """
    Parse a party name into standardized components.
    """
    name = raw_name.strip()

    # Common entity indicators
    entity_indicators = ['llc', 'inc', 'corp', 'corporation', 'company',
                        'trust', 'lp', 'ltd', 'llp', 'plc', 'co', 'l.l.c.']

    # Check if it's an entity
    is_entity = any(indicator in name.lower() for indicator in entity_indicators)

    if is_entity:
        # For entities, use full name
        party_long = name
        # Shorten long entity names for display
        if len(name) > 30:
            party_short = name[:30] + "..."
        else:
            party_short = name
        first_name = ""
        last_name = ""

        # Extract entity type
        entity_type = "Other"
        for indicator in entity_indicators:
            if indicator in name.lower():
                if indicator in ['trust', 'family trust']:
                    entity_type = "Trust"
                elif indicator in ['llc', 'l.l.c.']:
                    entity_type = "LLC"
                elif indicator in ['inc', 'corporation']:
                    entity_type = "Corporation"
                elif indicator in ['lp']:
                    entity_type = "LP"
                elif indicator in ['ltd']:
                    entity_type = "Ltd"
                break
    else:
        # Individual parsing
        party_long = name

        # Remove titles
        clean_name = re.sub(r'^(Mr\.?|Mrs\.?|Ms\.?|Miss|Dr\.?)\s+', '', name, flags=re.IGNORECASE)

        # Handle Jr., Sr., III, etc.
        suffix_pattern = r'\s+(Jr\.?|Sr\.?|III|II|IV|V)\.?$'
        suffix_match = re.search(suffix_pattern, clean_name, re.IGNORECASE)
        suffix = suffix_match.group(0).strip() if suffix_match else ""
        if suffix:
            clean_name = re.sub(suffix_pattern, '', clean_name, flags=re.IGNORECASE).strip()

        parts = clean_name.split()
        if len(parts) >= 2:
            # Standard format: First [Middle] Last
            first_name = parts[0]
            last_name = parts[-1]  # Last part as last name
            # Short name is just first and last, no middle
            party_short = f"{first_name} {last_name}{' ' + suffix if suffix else ''}"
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
```

**Step 4: Run test to verify it passes**

Run: `cd d:/Dandy/Tests && python -c "import test_parse_parties; test_parse_parties.test_extract_individual_parties(); print('TEST PASSED')"