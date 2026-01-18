# Multiple Defendants Extraction - Summary

## Key Formats Demonstrated

### 1. Single Row Format (Concatenated)
- **Use Case**: Simple reporting, overview displays
- **Structure**: All defendants in one cell, separated by semicolons
- **Example**: `MARIA GONZALEZ; CARLOS GONZALEZ (husband & wife)`

### 2. Multi-Row Format (Preferred)
- **Use Case**: Data processing, analysis, individual tracking
- **Structure**: One row per defendant with duplicated case info
- **Benefits**:
  - Maintains referential integrity
  - Enables individual defendant tracking
  - Supports complex queries and filters
  - Compatible with existing extraction logic

## Implementation Examples

### Markdown Tables
- `multiple_defendants_example.md` - Complete table examples
- `detailed_extraction_example.md` - Extraction process details

### Python Script
- `extract_multiple_defendants.py` - Working extraction implementation

### Key Fields Maintained
- Attorney information (Name, Firm, Contact)
- Plaintiff details (Name, Type)
- Case metadata (Number, Venue, Amount)
- Defendant-specific fields (Name, Type, Title, Address)

## Processing Logic

1. **Parse defendants** by splitting on semicolons
2. **Extract titles/roles** from parentheses
3. **Identify entity type** (Individual vs Corporation)
4. **Handle aliases** (AKA entries)
5. **Assign addresses** (primary address as fallback)
6. **Create rows** with duplicated case information

This format is directly compatible with the existing extraction workflow and can process 1-N defendants per case efficiently.
