---
name: dentistry-handbook
description: Answer any dentistry question (clinical, pharmacological, exam, viva, case-based or basic science) using the Dentistry Handbook 2027 (DENT5200, audited against Therapeutic Guidelines Oral and Dental 2025/2026) as the primary source, then Sam Reid's OneDrive dentistry folder (UQ DMD lectures, H5P modules, course manuals, notes) as the secondary source. Use whenever the user asks about doses, drug choices, antibiotic prophylaxis, medical history implications, emergencies, special needs, oral medicine, radiology, paediatrics, perio, pros, endo, oral surgery, ortho, implants, anatomy or materials; whenever they paste an exam or quiz question, a case, an MCQ or a short-answer question from a browser page; or whenever they say "check the handbook", "what does the handbook say", "answer this", "is this right". Use it even when the question is short or casual and the handbook is not named.
---

# Dentistry Handbook 2027: question answering

Answers dentistry questions from a fixed source hierarchy so that every claim traces to the handbook, a course file or a named primary reference. The point is exam- and clinic-grade answers that match what UQ examiners and Therapeutic Guidelines expect, not generic textbook recall.

## Source hierarchy

1. **Dentistry Handbook 2027** (bundled in `references/handbook/`). Primary. Rewritten November 2026 against Therapeutic Guidelines Oral and Dental (September 2025, amended June 2026, re-checked 26 October 2026) and the course lectures. Live copy: https://claude.ai/artifact/KDa4JC2z5W1w8MRD42bnAV
2. **OneDrive dentistry folder**. Secondary. Lecture PDFs, H5P modules, course manuals, notes. Local path on Sam's machine: `C:\Users\samre\OneDrive - The University of Queensland\Dentistry\` (Year 3 material in the Year 3 subfolder; lecture PDFs also in `Dentistry\skills\daily-test\`).
3. **Published literature**. Only when 1 and 2 are silent or the user asks for references. Google Scholar, restricted to Springer, PubMed-indexed journals, ADA, Nature, MDPI, Elsevier, Wiley, SAGE or dental publishers. Never cite a paper that has not been opened or verified in this session.

The handbook outranks the lectures on drugs, doses and guideline-driven decisions because it was audited against TG; lectures outrank the handbook on course-specific framing, terminology and what a given lecturer examines. When they disagree, state both, say which is current and why.

## Workflow

### 1. Search the handbook first

Open `references/INDEX.md` to find the page and heading (each heading has a line number). Then grep the handbook files for the key terms, including synonyms and abbreviations (e.g. `ABP|prophylaxis`, `MRONJ|bisphosphonate|denosumab`, `INR|warfarin`):

```bash
grep -n -i -E "term1|term2" references/handbook/*.md
```

Read the matching section in full, with surrounding context, not just the hit line. Doses, thresholds and exceptions often sit in the table or the **Fix** callout below the paragraph that matched.

How the handbook text is marked:
- **Fix** callouts record a correction to the older guide. The corrected statement is current; the "Earlier wording" is what older notes and some lectures still say. Exam traps live here.
- **[P]** flag: lecture, secondary source or literature not checked against a primary source. Usable, but say so.
- **[U]** flag: no source found. Do not present as fact; check OneDrive and the literature, or label it unverified.
- **Diagram:** lines are figure captions; **Diagram labels:** lines are the text of the flowchart or tree, in drawing order.
- **Viva Q:** blocks are examiner-style questions with model answers. Use them to match the depth and phrasing examiners expect.
- Each page ends with a **References** list. Cite from it when a primary source is needed.

### 2. Search OneDrive

Search OneDrive whenever the handbook is silent, flags the point [P] or [U], the question names a lecture, lecturer, module or course code, or the question is about course-specific content (the way a technique is taught at UQ, a lecture's classification, a clinic protocol). Also search it for a quick confirmation on any high-stakes dose or decision.

Use whatever access the current surface provides:
- Local file access (Claude desktop, Cowork, Claude Code on Sam's machine): search the folder above. For PDFs, extract text (`pdftotext` or the pdf skill) and grep.
- Microsoft 365 / OneDrive connector (claude.ai, Chrome): use its search tool with the key terms, then read the best-matching files.
- If neither is available, answer from the handbook and state in one line that OneDrive was not reachable.

Cite OneDrive material by file name and slide or page number.

### 3. Answer

Lead with the direct answer: the drug and dose, the diagnosis, the correct option, the decision. Then the reasoning that justifies it: mechanism, the guideline basis, the threshold or exception that decides the case, and what changes the answer (allergy, anticoagulation, age, pregnancy, renal function, medical history). Connect the point to related concepts where that deepens understanding, e.g. linking a prophylaxis decision to the bacteraemia rationale, or a radiographic feature to the lesion's behaviour.

For an MCQ: give the correct letter first, then why it is right and why each distractor is wrong, citing the handbook for each.

For a short-answer or viva question: answer at the depth of the handbook's Viva Q model answers, structured the way an examiner marks.

For a case: problem list, the medical-history modifications, then the management sequence.

Sourcing in the answer:
- After each substantive claim, cite in brackets: `(Handbook, Antibiotic Prophylaxis > Regimens)`, `(OneDrive: DMD 3rd Yr DMFR Lectures 2026 L1.pdf, slide 14)`, `(TG Oral and Dental 2025, via Handbook)`.
- If a correction applies, state the current position and name the outdated version: "Clindamycin is no longer a prophylaxis option; older notes list it."
- If sources conflict, give both and the reason one is preferred.
- If no source covers the point, say so. Do not fill gaps with unsourced recall presented as fact.

### Style

Australian English (anaesthesia, haemorrhage, paediatric, oesophageal, colour, behaviour). Doctoral depth, blunt and dense; no filler, no repetition, no motivational lines, no closing offers or follow-up questions. No horizontal rules. Headings and tables only where they make the answer faster to read. Drug doses in full: drug, dose, route, frequency, duration, with paediatric doses per kg and the maximum.

## Keeping the bundled copy current

`references/handbook/` is a Markdown conversion of the published artifact. If the artifact has been updated (the user says so, or the live page contradicts the bundled text), prefer the live page and say the bundled copy is stale. To refresh, download the artifact's `s*.html` pages and rerun `scripts/convert_handbook.py <html_dir> references/handbook`, then `scripts/build_index.py`.
