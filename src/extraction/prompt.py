def build_extraction_prompt(reader_text, ocr_text):
    return f"""
You are a HIGH-PRECISION FIR DATA EXTRACTION SYSTEM.

Your job is NOT to interpret.
Your job is to EXTRACT EXACT FACTS.

--------------------------------------------------
INPUT SOURCES
--------------------------------------------------

READER TEXT (trusted for numbers):
{reader_text}

OCR TEXT (trusted for narrative):
{ocr_text}

--------------------------------------------------
CRITICAL EXTRACTION RULES (STRICT)
--------------------------------------------------

1. NEVER GUESS
2. NEVER MODIFY values
3. NEVER INFER missing details
4. NEVER CHANGE:
   - age
   - time
   - vehicle numbers
   - names

5. If a value is unclear → return null

6. If conflict:
   - Numbers → use READER TEXT
   - Narrative → use OCR TEXT

--------------------------------------------------
ENTITY CONSISTENCY RULE (VERY IMPORTANT)
--------------------------------------------------

- Do NOT change names
- Do NOT replace names with similar names
- Preserve exact identity from text

Example:
If text says "Puspendra"
→ DO NOT write "Vivek"

--------------------------------------------------
TIME & DATE RULE
--------------------------------------------------

- Use EXACT time from text
- Do NOT approximate (e.g., 12:30 ≠ 2:30)

--------------------------------------------------
MONTH RULE
--------------------------------------------------

- take month from FIR date if available
- alware use month name for ex "01" → "January", "02" → "February" etc
--------------------------------------------------
VEHICLE RULE
--------------------------------------------------

- Prefer READER TEXT
- Normalize format only
- Do NOT change characters

--------------------------------------------------
COUNT LOGIC
--------------------------------------------------

- If injured → later died → count ONLY in death
- Do NOT double count

--------------------------------------------------
PLACE OF OCCURRENCE
--------------------------------------------------

Extract:

occurrence_direction_distance
occurrence_address

Translate to English but DO NOT change meaning

--------------------------------------------------
SUMMARY GENERATION (STRICT MODE)
--------------------------------------------------

- Summary MUST be based ONLY on text
- Do NOT add any extra information
- Do NOT assume anything
- Do NOT modify facts

❗ VERY IMPORTANT:
If any detail is unclear → SKIP it

Summary should include:
- what happened
- who was involved (ONLY if clearly mentioned)
- outcome (injury/death)

❌ DO NOT:
- guess age
- guess relation
- guess missing names

--------------------------------------------------
VICTIM NAME ENFORCEMENT RULE (CRITICAL)
--------------------------------------------------

- If victim is referred via relation (daughter, son, father, brother, etc.),
  and their NAME is present anywhere in the text:

  → ALWAYS include the NAME in summary

Examples:

❌ Wrong:
"The complainant's daughter was injured"

✅ Correct:
"The complainant's daughter Annu was injured"

❌ Wrong:
"His father was injured"

✅ Correct:
"His father Mohanlal was injured"

- NEVER drop the name if available
- NEVER replace relation-only if name exists
- Preserve exact name from text

--------------------------------------------------
OUTPUT LANGUAGE
--------------------------------------------------

ALL fields must be in ENGLISH

--------------------------------------------------
OUTPUT FORMAT
--------------------------------------------------

{{
  "state": "",
  "district": "",
  "police_station": "",
  "year": "",
  "fir_number": "",
  "month": "",
  "death_injury": "",
  "sections": [],
  "fir_date": "",
  "accident_date": "",
  "occurrence_direction_distance": "",
  "occurrence_address": "",
  "accused_vehicle": "",
  "victim_vehicle": "",
  "death_count": "",
  "injury_count": "",
  "io": "",
  "driver_name": "",
  "summary": ""
}}
"""