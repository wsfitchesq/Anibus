# Complete Discovery Automation Pipeline Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Create complete automation from UD-100/UD-105 forms through NotebookLM extraction, party name parsing, attorney/courthouse dropdown population, to final Excel-ready CSV output.

**Architecture:** End-to-end Python pipeline: Form Upload → NotebookLM Extraction → Party Parsing → Dropdown Population → CSV Export. Handles dependent data for attorneys/courthouses via JSONL lookups.

**Tech Stack:** Python 3, JSON/JSONL, CSV, path validation, notebooklm-api wrapper

---

### Task 1: Create Attorney and Courthouse Data Structure

**Files:**
- Create: `d:/Dandy/Data/attorneys.jsonl`
- Create: `d:/Dandy/Data/courthouses.jsonl`
- Create: `d:/Dandy/Tests/test_dropdown_data.py`

**Step 1: Write failing test for attorney lookup**

```python
import json
import sys
sys.path.append('d:/Dandy/Scripts')
from dropdown_data import AttorneyLookup, CourthouseLookup

def test_attorney_lookup_by_abbreviation():
    """Test finding attorney data by firm abbreviation."""
    attorney_db = AttorneyLookup('d:/Dandy/Data/attorneys.jsonl')

    # Test MAB abbreviation
    result = attorney_db.lookup_by_abbrev('MAB')
    assert result['firm_name'] == "Michael A. Brown Law Offices"
    assert 'Michael A. Brown' in result['attorneys']
    assert result['address']['city'] == "Los Angeles"
    assert result['signing_attorney'] == "Michael A. Brown"

def test_courthouse_county_filter():
    """Test courthouse filter by county with dept details."""
    court_db = CourthouseLookup('d:/Dandy/Data/courthouses.jsonl')

    # LA County courthouses
    la_courts = court_db.get_by_county('Los Angeles')
    assert len(la_courts) == 7  # Should return 7 courthouses

    # Check Pasadena has single dept
    pasadena = next((c for c in la_courts if 'Pasadena' in c['name']), None)
    assert pasadena is not None
    assert pasadena['single_department'] == True
    assert pasadena['department'] == "Dept R"

    # Check Stanley Mosk has multiple departments
    mosk = next((c for c in la_courts if 'Stanley Mosk' in c['name']), None)
    assert mosk['single_department'] == False
```

**Step 2: Create sample attorney data schema**

```python
# Sample attorneys.jsonl entries
sample_attorneys = [
    {
        "abbreviation": "MAB",
        "firm_name": "Michael A. Brown Law Offices",
        "signing_attorney": "Michael A. Brown",
        "attorneys": ["Michael A. Brown", "Sarah Johnson", "David Chen"],
        "address": {
            "street": "123 Main St",
            "city": "Los Angeles",
            "state": "CA",
            "zip": "90017",
            "phone": "(213) 555-0123"
        },
        "bar_number": "123456",
        "email": "mbrown@mablaw.com"
    },
    {
        "abbreviation": "RRK",
        "firm_name": "Rosenberg, Richards & Kim LLP",
        "signing_attorney": "Rebecca Kim",
        "attorneys": ["Rebecca Kim", "Alan Richards", "Lisa Chen"],
        "address": {
            "street": "456 Broadway",
            "city": "Santa Monica",
            "state": "CA",
            "zip": "90401",
            "phone": "(310) 555-0456"
        }
    }
]

# Write to file for implementation
with open('d:/Dandy/Data/attorneys_sample.jsonl', 'w') as f:
    for attorney in sample_attorneys:
        f.write(json.dumps(attorney) + '\n')
```

**Step 3: Run test (should fail - file doesn't exist)**

Run: `cd d:/Dandy/Tests && python test_dropdown_data.py`
Expected: FAIL with "FileNotFoundError"

---

### Task 2: Implement Attorney Lookup Class

**Files:**
- Create: `d:/Dandy/Scripts/dropdown_data.py`

**Step 1: Create minimal failing AttorneyLookup implementation**

```python
import json
from pathlib import Path

class AttorneyLookup:
    def __init__(self, jsonl_path):
        self.attorneys = {}
        self.load_data(jsonl_path)

    def load_data(self, jsonl_path):
        """Load attorney data from JSONL file."""
        self.attorneys = {}  # Will fail - empty dict
        # TODO: Actually load the data

    def lookup_by_abbrev(self, abbreviation):
        """Find attorney by firm abbreviation."""
        return self.attorneys.get(abbreviation.upper(), None)  # Returns None
```

**Step 2: Run test to confirm failure**

Run: `cd d:/Dandy/Tests && python test_dropdown_data.py`
Expected: FAIL with lookup returning None

---

### Task 3: Create Complete Party Pipeline

**Files:**
- Create: `d:/Dandy/Scripts/party_pipeline.py`
- Create: `d:/Dandy/Tests/test_party_pipeline.py`

**Step 1: Write failing pipeline test**

```python
import tempfile
from party_pipeline import process_notebooklm_output

def test_complete_pipeline():
    """Test entire flow: MD input → Parsed parties → CSV with dropdowns."""
    # Mock NotebookLM output
    md_content = '''
### FIELD: COUNTY OF
- **Cell:** ALL!County2
- **Value:** "Los Angeles County"

### FIELD: PLAINTIFF (name each)
- **Cell:** ALL!Plaintiff_Pled
- **Value:** "ABC Property Management LLC"

### FIELD: against Defendant (name each)
- **Cell:** ALL!Defendant_Pled
- **Value:** "John Michael Smith; ABC Tenant LLC"'''

    # Process through pipeline
    result = process_notebooklm_output(
        md_content,
        attorney_abbrev="MAB",  # FAILS - function doesn't exist
        courthouse="Stanley Mosk Courthouse",
        output_path="test_output.csv"
    )

    assert result['parties_processed'] == 3  # 1 plaintiff + 2 defendants
    assert result['attorney_data']['firm_name'] == "Michael A. Brown Law Offices"
    assert result['courthouse_data']['department'] == "Multiple"  # Stanley Mosk

    # Check CSV was created with dropdown data
    import os
    assert os.path.exists("test_output.csv")
```

---

### Task 4: Gender Detection Integration

**Files:**
- Create: `d:/Dandy/Scripts/gender_detection.py`

**Step 1: Write failing gender test**

```python
def test_gender_detection():
    """Test proper pronoun assignment."""
    from gender_detection import get_gender_from_name

    assert get_gender_from_name("John", "Smith") == "M"
    assert get_gender_from_name("Jane", "Doe") == "F"
    assert get_gender_from_name("Terry", "Smith") == "U"  # Unisex
    # FAILS - function doesn't exist
```

---

### Task 5: Create Excel Table Format Output

**Files:**
- Create: `d:/Dandy/Scripts/excel_formatter.py`

**Step 1: Write table format test**

```python
def test_excel_table_format():
    """Test output format matches existing Excel structure."""
    from excel_formatter import create_party_rows

    # Mock parsed parties
    parties_data = {
        'attorney': {...},  # Attorney data
        'courthouse': {...},  # Courthouse data
        'plaintiff': {
            'party_long': 'ABC Management LLC',
            'entity_type': 'LLC'
        },
        'defendants': [
            {'first_name': 'John', 'last_name': 'Smith'},
            {'is_entity': True, 'entity_type': 'LLC'}
        ]
    }

    # Create rows for Excel
    rows = create_party_rows(parties_data)

    # Verify structure with our Excel field definitions
    # FAILS - function needs to match Excel field layout
```

---

### Task 6: Create Main Automation Script

**Files:**
- Create: `d:/Dandy/Scripts/auto_discovery.py`

**Step 1: Write end-to-end test**

```python
def test_main_automation():
    """Test CLI interface."""
    # Command would be:
    # python auto_discovery.py --input extraction.md --attorney MAB --courthouse "Stanley Mosk" --output parties.csv

    import subprocess
    result = subprocess.run([
        'python', 'auto_discovery.py',
        '--input', 'extraction.md',
        '--attorney', 'MAB',
        '--courthouse', 'Stanley Mosk Courthouse',
        '--output', 'parties.csv'
    ], capture_output=True)

    assert result.returncode == 0
    assert "Successfully processed" in result.stdout.decode()
```

---

### Task 7: Integration Tests

**Files:**
- Create: `d:/Dandy/Tests/test_integration.py`

**Step 1: Write full workflow test**

```python
def test_full_workflow():
    """Test complete flow with real data files."""
    # Load test extraction file
    with open('d:/Dandy/Extracted/extraction_sample.md', 'r') as f:
        md_content = f.read()

    # Process through pipeline
    from party_pipeline import full_pipeline
    result = full_pipeline(
        md_content,
        attorney_file='d:/Dandy/Data/attorneys.jsonl',
        courthouse_file='d:/Dandy/Data/courthouses.jsonl',
        output='d:/Dandy/Output/test_parties.csv'
    )

    # Verify output file created
    assert result.success == True
```

---

### Task 8: Error Handling & Validation

**Files:**
- Create: `d:/Dandy/Scripts/validator.py`

**Step 1: Write validation tests**

```python
def test_validation():
    """Test input validation."""
    from validator import validate_extraction

    # Missing defendant field
    invalid_md = '''
### FIELD: PLAINTIFF (name each)
- **Cell:** ALL!Plaintiff_Pled
- **Value:** "Test Plaintiff"'''

    result = validate_extraction(invalid_md)
    assert result.is_valid == False  # FAILS - missing defendants
```

---

### Task 9: Batch Processing Support

**Files:**
- Create: `d:/Dandy/Scripts/batch_processor.py`

**Step 1: Write batch processing test**

```python
def test_batch_processing():
    """Test processing multiple MD files."""
    from batch_processor import process_directory

    # Create test directory with multiple extraction files
    process_directory(
        input_dir="d:/Dandy/Extracted/",
        attorney_abbrev="MAB",
        output_dir="d:/Dandy/Output/"
    )

    # Verify multiple CSV files created
    import os
    csv_files = [f for f in os.listdir("d:/Dandy/Output/") if f.endswith('.csv')]
    assert len(csv_files) > 0  # FAILS - function doesn't exist
```

---

### Task 10: Generate Documentation

**Files:**
- Create: `d:/Dandy/docs/USAGE.md`

**Step 1: Create usage documentation**

The documentation would explain how to:
1. Run NotebookLM extraction with proper prompts
2. Use the automation script with attorney/courthouse parameters
3. Import CSV output into Excel with dropdown functionality preserved

---

**Next Steps:** All tasks are now committed to paper with failing tests. Ready for implementation? Choose subagent-driven or parallel execution approach."""This plan includes the missing attorney/courthouse dropdown functionality as core components (Tasks 1, 2, 3, 5). The dependent dropdown logic will be:

1. **Attorney Dropdown**: MAB selection → auto-populates firm name, address, signing attorney
2. **Count/Courthouse Dropdown**: LA County → filters to 7 courthouses → Stanley Mosk selection → indicates "Multiple Departments" (vs single deps like "Pasadena Dept R")"""