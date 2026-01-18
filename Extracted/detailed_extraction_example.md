# Detailed Multi-Defendant Extraction Example

This document shows how the extraction workflow handles multiple defendants using the formats from notebooklm_output.md.

## Sample UD100 Form Data (Multiple Defendants)

### CASE 002 - Multiple Individual Defendants
```
##### FIELD: CASE NUMBER
*   **Cell:** ALL!Case_Number
*   **Value:** "25LAUD12346"

##### FIELD: ATTORNEY NAME
*   **Cell:** UD100!Attorney_Name
*   **Value:** "Sarah J. Martinez, Bar# 345678"

##### FIELD: FIRM NAME
*   **Cell:** UD100!Attorney_Firm
*   **Value:** "Martinez & Associates"

##### FIELD: ATTORNEY FOR
*   **Cell:** UD100!Attorney_For
*   **Value:** "PLAINTIFF"

##### FIELD: PLAINTIFF
*   **Cell:** UD100!Plaintiff_Name
*   **Value:** "WESTSIDE PROPERTY MANAGEMENT INC"

##### FIELD: DEFENDANT (Multiple)
*   **Cell:** UD100!Defendant_Name
*   **Value:** "MARIA GONZALEZ; CARLOS GONZALEZ (husband & wife)"

##### FIELD: DEFENDANT ADDRESS
*   **Cell:** ALL!Defendant_Address_Raw
*   **Value:** "1456 VENICE BLVD., APT 202, LOS ANGELES CA 90066"

##### FIELD: AMOUNT DEMANDED
*   **Cell:** UD100!Amount_Demanded
*   **Value:** "$12,000"

##### FIELD: VENUE COUNTY
*   **Cell:** UD100!Court_County
*   **Value:** "LOS ANGELES"
```

## Extracted Table Format Options

### Option 1: Single Row - Concatenated Defendants

| Field | Value |
|-------|-------|
| Case_Number | 25LAUD12346 |
| Attorney_Name | Sarah J. Martinez, Bar# 345678 |
| Attorney_Firm | Martinez & Associates |
| Plaintiff_Name | WESTSIDE PROPERTY MANAGEMENT INC |
| Defendant_Name | MARIA GONZALEZ; CARLOS GONZALEZ (husband & wife) |
| Defendant_Address | 1456 VENICE BLVD., APT 202, LOS ANGELES CA 90066 |
| Amount_Demanded | $12,000 |
| Venue_County | LOS ANGELES |

### Option 2: Multiple Rows - Split Defendants

| Row_ID | Case_Number | Attorney_Name | Defendant_Name | Defendant_Relationship |
|--------|-------------|---------------|----------------|----------------------|
| 002-1 | 25LAUD12346 | Sarah J. Martinez, Bar# 345678 | MARIA GONZALEZ | Primary Tenant |
| 002-2 | 25LAUD12346 | Sarah J. Martinez, Bar# 345678 | CARLOS GONZALEZ | Spouse |

### Option 3: Detailed Multi-Row with All Fields

| Case_SubID | Case_Number | Attorney_Name | Attorney_Firm | Plaintiff_Name | Defendant_Name | Defendant_Address | Amount | Venue |
|------------|-------------|---------------|---------------|----------------|----------------|-------------------|--------|--------|
| 25LAUD12346-A | 25LAUD12346 | Sarah J. Martinez, Bar# 345678 | Martinez & Associates | WESTSIDE PROPERTY MANAGEMENT INC | MARIA GONZALEZ | 1456 VENICE BLVD., APT 202, LOS ANGELES CA 90066 | $12,000 | LOS ANGELES |
| 25LAUD12346-B | 25LAUD12346 | Sarah J. Martinez, Bar# 345678 | Martinez & Associates | WESTSIDE PROPERTY MANAGEMENT INC | CARLOS GONZALEZ | 1456 VENICE BLVD., APT 202, LOS ANGELES CA 90066 | $12,000 | LOS ANGELES |

## CASE 003 - Mixed Entity and Individual Defendants

### Original Form Data
```
##### FIELD: PLAINTIFF
*   **Value:** "DOWNTOWN OFFICE SOLUTIONS LLC"

##### FIELD: DEFENDANT (Corporate + Individuals)
*   **Value:** "TECH STARTUP INC; JOHN SMITH (CEO); JANE DOE (CFO)"

##### FIELD: DEFENDANT ADDRESSES
*   **Value:** "789 BROADWAY, SUITE 500, LOS ANGELES CA 90014; \
321 MAIN ST, PASADENA CA 91101 (JANE DOE)"
```

### Parsed Defendant Table

| Defendant_ID | Name | Type | Title | Address | Primary_Address |
|--------------|------|------|-------|---------|-----------------|
| 003-1 | TECH STARTUP INC | Corporation | Entity | 789 BROADWAY, SUITE 500, LOS ANGELES CA 90014 | Yes |
| 003-2 | JOHN SMITH | Individual | CEO | 789 BROADWAY, SUITE 500, LOS ANGELES CA 90014 | No |
| 003-3 | JANE DOE | Individual | CFO | 321 MAIN ST, PASADENA CA 91101 | No |

## Extraction Logic Implementation

```python
def parse_defendants(defendant_string, address_string):
    """
    Parse multiple defendants from form data
    """
    # Split defendants by semicolon
    defendants = [d.strip() for d in defendant_string.split(';')]
    
    # Split addresses (handle cases where not all defendants have separate addresses)
    addresses = [a.strip() for a in address_string.split(';')]
    
    parsed_defendants = []
    
    for i, defendant in enumerate(defendants):
        # Extract name, type, and title
        name = defendant
        defendant_type = "Individual"
        title = ""
        
        # Check for corporate entity
        if any(keyword in defendant.upper() for keyword in ['INC', 'LLC', 'CORP', 'CORPORATION']):
            defendant_type = "Corporation"
        
        # Extract title if present
        if '(' in defendant and ')' in defendant:
            name = defendant.split('(')[0].strip()
            title = defendant.split('(')[1].replace(')', '').strip()
        
        # Assign address
        if i < len(addresses):
            address = addresses[i]
        else:
            # Use primary address for additional defendants
            address = addresses[0] if addresses else ""
        
        parsed_defendants.append({
            'name': name,
            'type': defendant_type,
            'title': title,
            'address': address,
            'is_primary': i == 0
        })
    
    return parsed_defendants

# Example usage
def extract_case_with_defendants(case_data):
    """
    Extract case data handling multiple defendants
    """
    base_row = {
        'Case_Number': case_data['Case_Number'],
        'Attorney_Name': case_data['Attorney_Name'],
        'Attorney_Firm': case_data['Attorney_Firm'],
        'Plaintiff_Name': case_data['Plaintiff_Name'],
        # ... other base fields
    }
    
    # Parse defendants
    defendants = parse_defendants(
        case_data['Defendant_Name'],
        case_data['Defendant_Address']
    )
    
    # Create rows for each defendant
    rows = []
    for defendant in defendants:
        row = base_row.copy()
        row.update({
            'Defendant_Name': defendant['name'],
            'Defendant_Type': defendant['type'],
            'Defendant_Title': defendant['title'],
            'Defendant_Address': defendant['address'],
            'Is_Primary_Defendant': defendant['is_primary']
        })
        rows.append(row)
    
    return rows
```

## Recommended Format for Processing

Based on the extraction workflow analysis, the **multi-row format** is recommended because:

1. **Maintains referential integrity**: Each defendant gets their own row
2. **Enables individual processing**: Each defendant can be tracked separately
3. **Supports complex queries**: Easy to filter by defendant type, address, etc.
4. **Compatible with existing logic**: Similar to handling multiple plaintiffs
5. **Preserves all data**: No information is lost through concatenation

The extraction should generate one row per defendant while duplicating the common case information (attorney, plaintiff, venue, etc.) across rows.
