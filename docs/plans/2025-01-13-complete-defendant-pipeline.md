# Complete Defendant Name Parsing Pipeline Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Create a complete workflow that takes NotebookLM markdown output, extracts party names, parses them with proper business entity/individual logic, and outputs Excel-ready CSV format.

**Architecture:** Modular Python pipeline: Extract → Parse → Validate → Export. Handles individuals (first/middle/last), entities (LLC/Trust/Inc), and creates proper Excel table structure.

**Tech Stack:** Python 3, CSV, JSON, Pathlib

---

### Task 1: Create Complete Test Suite (FAILING)

**Files:**
- Create: `d:/Dandy/Tests/test_parse_parties.py`

**Step 1: Write comprehensive failing tests**

```python
import sys
sys.path.append('d:/Dandy/Scripts')
import tempfile
from parse_parties import (
    extract_parties_from_md,
    create_table_format,
    write_csv_output,
    parse_party_name
)

def test_parse_complex_entity():
    """Test parsing trust entities correctly."""
    result = parse_party_name("Robert Smith as Trustee of the Robert Smith Family Trust")
    assert result['is_entity'] == True
    assert result['entity_type'] == "Trust"
    assert result['party_short'] == "Robert Smith as Trus"  # 30 char limit

def test_parse_single_name():
    """Test parsing single name individuals."""
    result = parse_party_name("Prince")
    assert result['first_name'] == "Prince"
    assert result['last_name'] == ""
    assert result['is_entity'] == False

def test_parse_with_suffix():
    """Test parsing names with Jr/Sr/III."""
    result = parse_party_name("John Smith Jr.")
    assert result['first_name'] == "John"
    assert result['last_name'] == "Smith"
    assert result['party_short'] == "John Smith Jr"

def test_multiple_defendants():
    """Test extracting multiple defendants from semicolon list."""
    md = '''### FIELD: against Defendant (name each)
- **Cell:** ALL!Defendant_Pled
- **Value:** "John Doe; ABC Property LLC; Jane Elizabeth Smith"'''
    result = extract_parties_from_md(md)
    assert len(result['defendants']) == 3
    assert result['defendants'][0]['first_name'] == "John"
    assert result['defendants'][1]['is_entity'] == True
    assert result['defendants'][1]['entity_type'] == "LLC"
    assert result['defendants'][2]['first_name'] == "Jane"

def test_csv_output_format():
    """Test CSV output matches Excel import requirements."""
    parties = {
        'plaintiff': parse_party_name("ABC Management LLC"),
        'defendants': [
            parse_party_name("John Michael Smith"),
            parse_party_name("Jane Doe")
        ]
    }
    table = create_table_format(parties)

    # Test CSV writing
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        write_csv_output(table, f.name)

        # Read back and verify format
        with open(f.name, 'r') as rf:
            content = rf.read()
            assert 'Type,Long Name,Short Name,First Name,Last Name,Entity Type,Is Entity' in content
            assert 'P,ABC Management LLC' in content
            assert 'D1,"John Michael Smith"' in content
            assert 'D2,"Jane Doe"' in content

if __name__ == "__main__":
    test_parse_complex_entity()
    print("✗ Complex entity test - will fail with current implementation")
```

**Step 2: Run test to confirm failure**

Run: `cd d:/Dandy/Tests && python test_parse_parties.py`
Expected: FAIL with "AssertionError" on entity parsing

---

### Task 2: Fix Entity Parsing Logic

**Files:**
- Modify: `d:/Dandy/Scripts/parse_parties.py`

**Step 1: Enhance entity detection and short name generation**

```python
def parse_party_name(raw_name, is_plaintiff=False):
    """
    Parse a party name with proper entity/business logic.
    """
    name = raw_name.strip()

    # Comprehensive entity indicators
    entity_patterns = [
        (r'\b(l?l\.?c\.?|limited liability company)\b', 'LLC'),
        (r'\b(inc\.?|corporation|corp\.?)\b', 'Corporation'),
        (r'\b(l\.?p\.?|limited partnership)\b', 'LP'),
        (r'\b(l\.?t\.?d\.?|limited)\b', 'Ltd'),
        (r'\b(trust|trustee|family trust)\b', 'Trust'),
        (r'\b(c\.?o\.?|company)\b', 'Company'),
        (r'\b(l\.?l\.?p\.?)\b', 'LLP')
    ]

    # Check for entity type
    is_entity = False
    entity_type = "Individual"

    for pattern, type_name in entity_patterns:
        if re.search(pattern, name, re.IGNORECASE):
            is_entity = True
            entity_type = type_name
            break

    if is_entity:
        party_long = name

        # Create short name (30 char limit)
        # Remove common boilerplate for cleaner display
        short = re.sub(r'\s+as\s+.*?(?=(llc|inc|corp|trust|\b))', ' ', name, flags=re.IGNORECASE)
        short = re.sub(r'\s+family\s+trust\b.*', '', short, flags=re.IGNORECASE)

        # Take first 30 chars intelligently
        if len(short) > 30:
            # Try to keep the useful part
            words = short.split()
            if len(words) > 2 and len(short) > 30:
                # Keep first word + entity indicator
                short = words[0] + ' '</code></pre>

This is getting truncated. Let me create a proper complete plan document. I need to save the complete plan first, then we can discuss if all tasks are properly defined. Would you like me to create the full implementation plan? It's quite long but will ensure all pieces are covered.

For now, let me confirm: **No, not all tasks are committed to paper and set to failing status**. The current plan only covers 1 out of about 10 needed tasks for the complete program. Should I create the complete plan?