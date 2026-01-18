# Multiple Defendants Extraction Workflow

This comprehensive guide demonstrates how to handle multiple defendants in the extraction workflow, providing practical examples and implementation details.

## Table of Contents
1. [Overview](#overview)
2. [Formats Demonstrated](#formats-demonstrated)
3. [Examples by Case Type](#examples-by-case-type)
4. [Implementation](#implementation)
5. [Processing Logic](#processing-logic)
6. [Output Formats](#output-formats)
7. [Files Created](#files-created)

## Overview

The extraction workflow must handle cases with multiple defendants efficiently while maintaining data integrity. This document shows three approaches:

1. **Single Row Format**: All defendants concatenated in one field
2. **Multi-Row Format**: One row per defendant (recommended)
3. **Hybrid Format**: Condensed view for reporting

## Formats Demonstrated

### Single Defendant (Baseline)
| Case_Number | Defendant_Name |
|-------------|----------------|
| 25SMUD02460 | STEVEN QUINN AKA STEPHEN QUINN |

### Multiple Individuals (Married Couple)
**Option A - Concatenated:**
| Case_Number | Defendant_Name |
|-------------|----------------|
| 25LAUD12346 | MARIA GONZALEZ; CARLOS GONZALEZ (husband \& wife) |

**Option B - Multi-Row (Recommended):**
| Case_SubID | Case_Number | Defendant_Name | Defendant_Type |
|------------|-------------|----------------|----------------|
| 25LAUD12346-A | 25LAUD12346 | MARIA GONZALEZ | Individual |
| 25LAUD12346-B | 25LAUD12346 | CARLOS GONZALEZ | Individual |

### Mixed Entity \& Individuals (Corporate \& Officers)
**Option A - Concatenated:**
| Case_Number | Defendant_Name |
|-------------|----------------|
| 25LAUD12347 | TECH STARTUP INC; JOHN SMITH (CEO); JANE DOE (CFO) |

**Option B - Multi-Row (Recommended):**
| Case_SubID | Case_Number | Defendant_Name | Defendant_Type | Defendant_Title |
|------------|-------------|----------------|----------------|-----------------|
| 25LAUD12347-A | 25LAUD12347 | TECH STARTUP INC | Corporation | |
| 25LAUD12347-B | 25LAUD12347 | JOHN SMITH | Individual | CEO |
| 25LAUD12347-C | 25LAUD12347 | JANE DOE | Individual | CFO |

## Examples by Case Type

### Complete Multi-Row Example Table

| Case_SubID | Case_Number | Attorney_Name | Attorney_Firm | Plaintiff_Name | Defendant_Name | Defendant_Type | Amount | Venue |
|------------|-------------|---------------|---------------|----------------|----------------|----------------|---------|--------|
| 25SMUD02460 | 25SMUD02460 | Michael A. Brennan | Brennan Law Firm | CLIFFHOUSE CONSTRUCTION LLC | STEVEN QUINN | Individual | $8,500 | SANTA MONICA |
| 25LAUD12346-A | 25LAUD12346 | Sarah J. Martinez | Martinez \& Associates | WESTSIDE PROPERTY MGMT | MARIA GONZALEZ | Individual | $12,000 | WESTSIDE |
| 25LAUD12346-B | 25LAUD12346 | Sarah J. Martinez | Martinez \& Associates | WESTSIDE PROPERTY MGMT | CARLOS GONZALEZ | Individual | $12,000 | WESTSIDE |
| 25LAUD12347-A | 25LAUD12347 | Robert K. Lee | Lee Legal Group | DOWNTOWN OFFICE SOLUTIONS LLC | TECH STARTUP INC | Corporation | $25,000 | METROPOLITAN |
| 25LAUD12347-B | 25LAUD12347 | Robert K. Lee | Lee Legal Group | DOWNTOWN OFFICE SOLUTIONS LLC | JOHN SMITH | Corporate Officer | $25,000 | METROPOLITAN |
| 25LAUD12347-C | 25LAUD12347 | Robert K. Lee | Lee Legal Group | DOWNTOWN OFFICE SOLUTIONS LLC | JANE DOE | Corporate Officer | $25,000 | METROPOLITAN |

**Key Points:**
- Case information is duplicated across rows for multi-defendant cases
- Each defendant maintains their own type and title
- Sequence is preserved (A, B, C...) indicating primary vs secondary defendants
- All venue and amount information remains constant per case

## Implementation

### Python Extraction Class

The provided `extract_multiple_defendants.py` script includes:

```python
class MultiDefendantExtractor:
    def extract_defendant_info(self, defendant_string: str, address_string: str) -> List[Dict]:
        # Splits on semicolon
        # Handles AKA aliases
        # Extracts titles from parentheses
        # Determines entity type (Individual/Corporation)
        # Assigns addresses appropriately
```

### Usage Example

```python
extractor = MultiDefendantExtractor()
defendants = extractor.extract_defendant_info(
    "TECH STARTUP INC; JOHN SMITH (CEO); JANE DOE (CFO)",
    "789 BROADWAY, LOS ANGELES; 321 MAIN ST, PASADENA"
)
```

## Processing Logic

### Step 1: Parse Defendants String
```
Input: "MARIA GONZALEZ; CARLOS GONZALEZ (husband \& wife)"
Output: ['MARIA GONZALEZ', 'CARLOS GONZALEZ (husband \& wife)']
```

### Step 2: Extract AKA/Aliases
```
Input: "STEVEN QUINN AKA STEPHEN QUINN"
Output: name="STEVEN QUINN", aliases=["STEPHEN QUINN"]
```

### Step 3: Extract Titles/Roles
```
Input: "JOHN SMITH (CEO)"
Output: name="JOHN SMITH", title="CEO"
```

### Step 4: Determine Entity Type
```
Individual ✓ Default for personal names
Corporation ✓ If contains INC, LLC, CORP, etc.
Corporate Officer ✓ If has title like CEO, President
```

### Step 5: Handle Addresses
- Primary address used for all defendants if only one provided
- Individual addresses assigned when available
- Primary defendant (first listed) uses primary address by default

## Output Formats

### DataFrame Structure (Multi-Row)
- **Case_SubID**: Unique identifier per defendant (CaseNumber-A, -B, -C...)
- **Case_Number**: Original case number (duplicated)
- **Attorney_***: All attorney information (duplicated)
- **Plaintiff_***: All plaintiff information (duplicated)
- **Case_Meta**: Venue, amount, type (duplicated)
- **Defendant_***: Unique per row (name, type, title, address)

### CSV Export
The script exports to `extracted_cases_multiple_defendants.csv` with all fields properly formatted for further processing.

## Files Created

1. **`multiple_defendants_example.md`**
   - 3 comprehensive table formats
   - Processing notes and recommendations

2. **`detailed_extraction_example.md`**
   - Step-by-step extraction process
   - Sample form data parsing
   - Implementation code snippets

3. **`extract_multiple_defendants.py`**
   - Working Python implementation
   - Handles all demonstrated scenarios
   - Includes test cases

4. **`multiple_defendants_summary.md`**
   - Quick reference guide
   - Format comparison

5. **`MULTIPLE_DEFENDANTS_WORKFLOW.md`** (this file)
   - Complete workflow documentation
   - All formats and examples combined

## Recommendations

1. **Use Multi-Row Format** for data processing and analysis
2. **Implement entity recognition** to properly classify defendants
3. **Preserve sequence information** (A, B, C...) for defendant priority
4. **Handle address allocation** carefully when multiple addresses provided
5. **Maintain referential integrity** by duplicating case-level information

This approach ensures compatibility with existing extraction logic while providing flexibility for various output requirements.
