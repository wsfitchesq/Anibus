# Multiple Defendants Extraction Format

This example demonstrates how to handle multiple defendants in the extraction workflow, showing both approaches:
1. Multiple rows per case (one row per defendant)
2. Multiple defendants in a single cell

## Multi-Row Format (One Row Per Defendant)

| Case_ID | Case_Number | Attorney_Name | Attorney_Firm | Plaintiff_Name | Defendant_Name | Defendant_Address | Venue_County | Venue_Court | Amount_Demanded | Case_Type |
|---------|-------------|---------------|---------------|----------------|----------------|-------------------|--------------|-------------|-----------------|-----------|
| CASE001 | 25LAUD12345 | Michael A. Brennan, Bar# 249342 | Brennan Law Firm | CLIFFHOUSE CONSTRUCTION LLC | STEVEN QUINN AKA STEPHEN QUINN | 3836 OVERLAND AVE., #3, LOS ANGELES CA 90232 | LOS ANGELES | SANTA MONICA COURTHOUSE | \$8,500 | Unlawful Detainer |
| CASE002 | 25LAUD12346 | Sarah J. Martinez, Bar# 345678 | Martinez & Associates | WESTSIDE PROPERTY MANAGEMENT INC | MARIA GONZALEZ | 1456 VENICE BLVD., APT 202, LOS ANGELES CA 90066 | LOS ANGELES | WESTSIDE COURTHOUSE | \$12,000 | Unlawful Detainer |
| CASE002 | 25LAUD12346 | Sarah J. Martinez, Bar# 345678 | Martinez & Associates | WESTSIDE PROPERTY MANAGEMENT INC | CARLOS GONZALEZ | 1456 VENICE BLVD., APT 202, LOS ANGELES CA 90066 | LOS ANGELES | WESTSIDE COURTHOUSE | \$12,000 | Unlawful Detainer |
| CASE003 | 25LAUD12347 | Robert K. Lee, Bar# 987654 | Lee Legal Group | DOWNTOWN OFFICE SOLUTIONS LLC | TECH STARTUP INC | 789 BROADWAY, SUITE 500, LOS ANGELES CA 90014 | LOS ANGELES | METROPOLITAN COURTHOUSE | \$25,000 | Breach of Contract |
| CASE003 | 25LAUD12347 | Robert K. Lee, Bar# 987654 | Lee Legal Group | DOWNTOWN OFFICE SOLUTIONS LLC | JOHN SMITH, CEO | 789 BROADWAY, SUITE 500, LOS ANGELES CA 90014 | LOS ANGELES | METROPOLITAN COURTHOUSE | \$25,000 | Breach of Contract |
| CASE003 | 25LAUD12347 | Robert K. Lee, Bar# 987654 | Lee Legal Group | DOWNTOWN OFFICE SOLUTIONS LLC | JANE DOE, CFO | 321 MAIN ST, PASADENA CA 91101 | LOS ANGELES | METROPOLITAN COURTHOUSE | \$25,000 | Breach of Contract |

## Multi-Defendant in Single Cell Format

| Case_ID | Case_Number | Attorney_Name | Attorney_Firm | Plaintiff_Name | Defendant_Name (Multiple) | Defendant_Address | Venue_County | Venue_Court | Amount_Demanded | Case_Type |
|---------|-------------|---------------|---------------|----------------|---------------------------|-------------------|--------------|-------------|-----------------|-----------|
| CASE001 | 25LAUD12345 | Michael A. Brennan, Bar# 249342 | Brennan Law Firm | CLIFFHOUSE CONSTRUCTION LLC | STEVEN QUINN AKA STEPHEN QUINN | 3836 OVERLAND AVE., #3, LOS ANGELES CA 90232 | LOS ANGELES | SANTA MONICA COURTHOUSE | \$8,500 | Unlawful Detainer |
| CASE002 | 25LAUD12346 | Sarah J. Martinez, Bar# 345678 | Martinez & Associates | WESTSIDE PROPERTY MANAGEMENT INC | MARIA GONZALEZ; CARLOS GONZALEZ (husband & wife) | 1456 VENICE BLVD., APT 202, LOS ANGELES CA 90066 | LOS ANGELES | WESTSIDE COURTHOUSE | \$12,000 | Unlawful Detainer |
| CASE003 | 25LAUD12347 | Robert K. Lee, Bar# 987654 | Lee Legal Group | DOWNTOWN OFFICE SOLUTIONS LLC | TECH STARTUP INC; JOHN SMITH (CEO); JANE DOE (CFO) | 789 BROADWAY, SUITE 500, LOS ANGELES CA 90014 | LOS ANGELES | METROPOLITAN COURTHOUSE | \$25,000 | Breach of Contract |

## Extended Format with Additional Details

| Case_ID | Case_Number | Attorney_Name | Attorney_Firm | Attorney_Phone | Attorney_Email | Plaintiff_Name | Plaintiff_Type | Defendant_Name | Defendant_Type | Defendant_Address | Venue_County | Venue_Court | Venue_Address | Amount_Demanded | Amount_Category | Case_Type | Filing_Date |
|---------|-------------|---------------|---------------|----------------|----------------|----------------|----------------|----------------|----------------|-------------------|--------------|-------------|---------------|-----------------|-----------------|-----------|-------------|
| CASE001 | 25LAUD12345 | Michael A. Brennan, Bar# 249342 | Brennan Law Firm | (626)294-0500 | eService@mbrennanlaw.com | CLIFFHOUSE CONSTRUCTION LLC | LLC | STEVEN QUINN AKA STEPHEN QUINN | Individual | 3836 OVERLAND AVE., #3, LOS ANGELES CA 90232, LOS ANGELES COUNTY | LOS ANGELES | SANTA MONICA COURTHOUSE | 1725 MAIN STREET, SANTA MONICA, CA 90401 | \$8,500 | Under \$10,000 | Unlawful Detainer | 2025-01-15 |
| CASE002a | 25LAUD12346 | Sarah J. Martinez, Bar# 345678 | Martinez & Associates | (310)555-0123 | smartinez@martinezlaw.com | WESTSIDE PROPERTY MANAGEMENT INC | Corporation | MARIA GONZALEZ | Individual | 1456 VENICE BLVD., APT 202, LOS ANGELES CA 90066 | LOS ANGELES | WESTSIDE COURTHOUSE | 1633 COSMO ST, LOS ANGELES, CA 90028 | \$12,000 | \$10,000-\$35,000 | Unlawful Detainer | 2025-01-10 |
| CASE002b | 25LAUD12346 | Sarah J. Martinez, Bar# 345678 | Martinez & Associates | (310)555-0123 | smartinez@martinezlaw.com | WESTSIDE PROPERTY MANAGEMENT INC | Corporation | CARLOS GONZALEZ | Individual | 1456 VENICE BLVD., APT 202, LOS ANGELES CA 90066 | LOS ANGELES | WESTSIDE COURTHOUSE | 1633 COSMO ST, LOS ANGELES, CA 90028 | \$12,000 | \$10,000-\$35,000 | Unlawful Detainer | 2025-01-10 |
| CASE003a | 25LAUD12347 | Robert K. Lee, Bar# 987654 | Lee Legal Group | (213)555-0456 | rlee@leegroup.com | DOWNTOWN OFFICE SOLUTIONS LLC | LLC | TECH STARTUP INC | Corporation | 789 BROADWAY, SUITE 500, LOS ANGELES CA 90014 | LOS ANGELES | METROPOLITAN COURTHOUSE | 1945 S. HILL STREET, LOS ANGELES, CA 90007 | \$25,000 | \$10,000-\$35,000 | Breach of Contract | 2025-01-08 |
| CASE003b | 25LAUD12347 | Robert K. Lee, Bar# 987654 | Lee Legal Group | (213)555-0456 | rlee@leegroup.com | DOWNTOWN OFFICE SOLUTIONS LLC | LLC | JOHN SMITH | Individual (CEO) | 789 BROADWAY, SUITE 500, LOS ANGELES CA 90014 | LOS ANGELES | METROPOLITAN COURTHOUSE | 1945 S. HILL STREET, LOS ANGELES, CA 90007 | \$25,000 | \$10,000-\$35,000 | Breach of Contract | 2025-01-08 |
| CASE003c | 25LAUD12347 | Robert K. Lee, Bar# 987654 | Lee Legal Group | (213)555-0456 | rlee@leegroup.com | DOWNTOWN OFFICE SOLUTIONS LLC | LLC | JANE DOE | Individual (CFO) | 321 MAIN ST, PASADENA CA 91101 | LOS ANGELES | METROPOLITAN COURTHOUSE | 1945 S. HILL STREET, LOS ANGELES, CA 90007 | \$25,000 | \$10,000-\$35,000 | Breach of Contract | 2025-01-08 |

## Processing Notes

1. **Single Defendant Cases**: Use one row per case (CASE001)
2. **Multiple Defendant Cases**: 
   - Option A: Multiple rows with same Case_Number (CASE002a, CASE002b)
   - Option B: Single row with semicolon-separated defendants
3. **Key Relationships**:
   - Attorney/Firm information remains constant per case
   - Plaintiff details remain constant per case
   - Case metadata (venue, amount, type) remains constant per case
   - Only defendant information varies across rows for multi-defendant cases

## Extraction Logic for Multiple Defendants

```python
# Example processing logic
def process_multi_defendant_case(case_data):
    """
    Handle cases with multiple defendants
    """
    defendants = extract_defendants(case_data['defendants_raw'])
    
    # Create separate row for each defendant
    rows = []
    for defendant in defendants:
        row = {
            'Case_ID': case_data['case_id'],
            'Case_Number': case_data['case_number'],
            'Attorney_Name': case_data['attorney_name'],
            'Attorney_Firm': case_data['attorney_firm'],
            'Plaintiff_Name': case_data['plaintiff_name'],
            'Defendant_Name': defendant['name'],
            'Defendant_Address': defendant['address'],
            # ... other fields
        }
        rows.append(row)
    
    return rows
```
