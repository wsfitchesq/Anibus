You are performing deterministic field extraction from a UD-100 or UD-105 form.

Your ONLY job is to read the form and produce a structured Markdown output that mirrors the field definitions in the file titled "Automate – Field Layout and Definition.md".

CRITICAL FORMAT REQUIREMENTS:
For EVERY field, produce EXACTLY this format:

### FIELD: [Full printed label exactly from form]
- **Cell:** [Excel target from master file]
- **Value:** "[Exact extracted text]"

EXTRACTION RULES:
1. Extract text EXACTLY as it appears:
   - No summarizing, no paraphrasing, no interpretation
   - No rewriting - preserve ALL punctuation, capitalization, whitespace
2. Checkbox blocks: Extract ENTIRE printed block exactly as shown
3. If field is blank: Use: **Value:** ""
4. Treat each field independently
5. Do NOT add commentary, explanations, or numbering

OUTPUT MUST MATCH EXACTLY:
### FIELD: Caption from form exactly
- **Cell:** ALL!TargetCell
- **Value:** "Extracted text exactly"

START NOW - extract all fields in this exact format.
