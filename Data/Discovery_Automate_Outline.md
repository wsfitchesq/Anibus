# UD-100 → Discovery → RFA/RFP/SROG Automation Pipeline  
### Master Process Outline (Version 1.0)

This document defines the **exact sequence of operations** required to generate
clean, randomized, court‑ready documents for all defendants across all templates.

It is the source of truth for the entire automation system.

---

# 1. NotebookLM Extraction  
NotebookLM processes the uploaded UD‑100 and produces a structured Markdown file.

### Requirements:
- Every field must follow the strict extraction block format:
- No summarization  
- No interpretation  
- No reformatting  
- Full printed labels preserved  
- Checkbox blocks stored as raw text  

### Output:
`extraction.md`

---

# 2. Python Markdown Parsing  
Python reads `extraction.md` and extracts all field blocks.

### Tasks:
- Parse each `FIELD:` block  
- Validate `Sheet!Cell` format  
- Produce a list of `(sheet, cell, value)` tuples  

### Output:
In‑memory list of parsed fields.

---

# 3. Python → Excel Population  
Python writes parsed values into the workbook.

### Targets:
- `ALL!` sheet (master data)  
- `Discovery!` sheet (merge source for Discovery templates)

### Behavior:
- Overwrites only the cells specified in the Markdown  
- Saves the workbook  
- Does **not** touch RFA/RFP/SROG sheets  

### Output:
`Discovery.xlsx` updated with all defendant rows.

---

# 4. Excel Auto‑Population  
Excel formulas populate all dependent sheets.

### Sheets auto-filled:
- `RFA!`
- `RFP!`
- `SROG!`
- Any future workflow sheets

### Behavior:
- No Python involvement  
- No manual edits  
- ALL! is the single source of truth  

---

# 5. Python Multi‑Template Merge Engine  
Python loops through each template and each defendant.

### Templates:
- `SROG.docm`
- `RFP.docm`
- `RFA.docm`
- (extendable)

### For each template:
1. Open template  
2. Attach Excel as data source  
3. Determine number of defendants (records)  
4. Loop through each record:
 - Merge record N  
 - Open merged output  
 - Run macros (see Step 6)  
 - Save output  
 - Close merged document  

### Output:
One merged document per defendant per template.

---

# 6. Word Macros (Inside Each .docm Template)  
Each template contains **two macros**, executed in this order:

### 6.1 `Cleanup`
- Normalize spacing  
- Fix numbering  
- Remove artifacts  
- Standardize formatting  
- Prepare document for randomization  

### 6.2 `RandomizeSetTwo`
- Detect document type (RFA/RFP/SROG)  
- Count questions  
- Cut question paragraphs  
- Randomize order  
- Paste back with hanging indents  
- Bold definitions  
- Produce final randomized output  

### Output:
Clean, randomized, court‑ready document.

---

# 7. Python Output Saving  
Python saves each merged + cleaned + randomized document using:

### Example:
- `RFA_Record1.docx`
- `RFA_Record2.docx`
- `SROG_Record1.docx`

All files stored in `/Output`.

---

# 8. End of Pipeline  
At completion:
- All defendants processed  
- All templates processed  
- All documents cleaned  
- All documents randomized  
- All outputs saved  

No manual steps required.

---

# Summary of Execution Order

1. NotebookLM → Extract Markdown  
2. Python → Parse Markdown  
3. Python → Write Excel (ALL! + Discovery!)  
4. Excel → Auto‑populate dependent sheets  
5. Python → Multi‑template merge  
6. Word → Cleanup macro  
7. Word → RandomizeSetTwo macro  
8. Python → Save output  
9. Repeat for all defendants  
10. Repeat for all templates  

---

# End of File
