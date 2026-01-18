---

# Automate – Field Layout and Definition  
**Master Field Layout and Definition File**  
**UD‑100 / UD‑105 Automation Pipeline**

This document is the **single source of truth** for all automated extraction fields used in the unlawful detainer workflow.

Each field definition includes:

- **Full printed label** (exactly as it appears on the form)  
- **Excel target**  
- **Data type**  
- **Extraction rule**  
- **Downstream handling (Python)**  
- **Mail merge usage**

---

## Global Extraction Rules

- Extract **exactly** what appears on the form.  
- **Never summarize, paraphrase, or interpret.**  
- Preserve **full printed labels** for every field.  
- Checkbox blocks: extract the **entire printed block**, excluding only the literal checkbox symbols.  
- If a field is blank, return: `""`.  
- Treat each field **independently**.  
- Do not merge content across fields.  
- Multi‑component fields (addresses, checkbox blocks, etc.) are stored **raw** and parsed downstream.

---

# FIELD DEFINITIONS

---

### FIELD: Plaintiff violated the COVID-19 Tenant Relief Act (Code Civ. Proc., § 1179.01 et seq.) or a local COVID-19-related ordinance regarding evictions in some other way (briefly state facts describing this in item 3t)

- **Excel target:** `ALL!A3n`  
- **Data type:** Free-text narrative  
- **Extraction rule:** Extract exactly the tenant’s written explanation.  
- **Downstream handling (Python):** Normalize whitespace only.  
- **Mail merge usage:** COVID‑19 violation narrative.

---

### FIELD: The property is covered by the federal CARES Act and the plaintiff did not provide 30 days' notice to vacate. (Property covered by the CARES Act means property where the landlord is participating in a covered housing program as defined by the Violence Against Women Act; is participating in the rural housing voucher program under section 542 of the Housing Act of 1949; or has a federally backed mortgage loan or a federally backed multifamily mortgage loan.)

- **Excel target:** `ALL!A3o`  
- **Data type:** Checkbox explanation / factual narrative  
- **Extraction rule:** Extract any written explanation. If none, return `""`.  
- **Downstream handling (Python):** Non‑empty text triggers CARES Act defense logic.  
- **Mail merge usage:** CARES Act notice‑period defense.

---

### FIELD: Plaintiff improperly applied payments made by defendant in a tenancy that was in existence between March 1, 2020, and September 30, 2021 (Code Civ. Proc., § 1179.04.5), as follows (check all that apply)

- **Excel target:** `ALL!A3p`  
- **Data type:** Checkbox block (raw)  
- **Extraction rule:** Extract the **entire printed checkbox block**, preserving wording and order.  
- **Downstream handling (Python):** Parsed into specific misapplication scenarios.  
- **Mail merge usage:** Misapplication‑of‑rent defenses.

---

### FIELD: Plaintiff refused to accept payment from a third party for rent due. (Civ. Code, § 1947.3; Gov. Code, § 12955.)

- **Excel target:** `ALL!A3q`  
- **Data type:** Checkbox / short narrative  
- **Extraction rule:** Extract written explanation if present; otherwise `""`.  
- **Downstream handling (Python):** Used as a flag + narrative.  
- **Mail merge usage:** Third‑party payment defense.

---

### FIELD: Defendant has a disability and plaintiff refused to provide a reasonable accommodation that was requested. (Cal. Code Regs. tit 2. § 12176(c).)

- **Excel target:** `ALL!A3r`  
- **Data type:** Narrative / issue flag  
- **Extraction rule:** Extract exactly the text describing disability and refused accommodation.  
- **Downstream handling (Python):** Non‑empty → disability defense active.  
- **Mail merge usage:** Reasonable accommodation / discrimination defenses.

---

### FIELD: the fair rental value of the premises alleged in the complaint is excessive (explain below or, if more room needed, on form MC-025).

- **Excel target:** `ALL!4b`  
- **Data type:** Narrative  
- **Extraction rule:** Extract full explanation exactly as written.  
- **Downstream handling (Python):** Raw narrative; optional numeric parsing if present.  
- **Mail merge usage:** Fair rental value challenge.

---

### FIELD: The amount of rent demanded in the notice and/or the daily rental value demanded in the complaint is excessive because Plaintiff has failed to provide habitable premises as required by Civil Code §1941.1 and/or Health and Safety Code §17920.3, of which the plaintiff had actual and/or constructive notice and which are listed by way of example and not limitation: Damp/leaking ceiling or walls [_] Missing/broken smoke detectors [_] Falling plaster/peeling paint [_] Infestation of roaches/rodents/insect/vermin [_] Lack of/Inadequate heat [_] Common areas unclean [_] Lack of/Inadequate hot water [_] Inadequate trash receptacles/collection [_] Defective/Inadequate gas services [_] Unsafe stairways/railings [_] Missing/broken windows or doors [_] Inadequate security locks [_] Missing/torn window screens [_] Defective electrical wiring [_] Holes in walls/floor/carpet [_] Lead hazards [_] Defective/leaking plumbing [_] Mold [_] Other:

- **Excel target:** `ALL!Hability_raw`  
- **Data type:** Checkbox block (habitability – raw)  
- **Extraction rule:** Extract the **entire printed block**, preserving order and wording, excluding only checkbox symbols.  
- **Downstream handling (Python):**  
  - Parse into structured habitability conditions.  
  - Optionally map to boolean columns.  
- **Mail merge usage:** Habitability allegations and rent‑reduction arguments.

---

# END OF MASTER FILE

---
