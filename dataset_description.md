# City Permit Policy RAG Dataset

## Overview

This is a fully synthetic dataset for a retrieval-augmented generation challenge. It represents a fictional city permit intake office with a small policy manual and permit application questions. Agents must use the policy manual as the knowledge base, retrieve the controlling policy sections, and produce grounded structured answers for each permit case.

The data is designed for RAG-style evaluation: the relevant evidence appears in policy text, while each case asks for review requirements, documents, risk flags, offices, service targets, and cited policy sections. The records are synthetic and do not come from a real municipality, applicant, or permit portal.

## File Structure

- `policy_sections.csv` - synthetic city permit policy manual sections
- `cases.csv` - synthetic permit intake questions with ground-truth structured answers

## Features

| Column | Type | Description |
|---|---|---|
| section_id | string | Unique identifier for a policy manual section, such as `CPM-143` |
| section_title | string | Short title of the policy section |
| policy_text | string | Policy text containing review track rules, required documents, offices, and service targets |
| case_id | string | Unique identifier for a permit intake case |
| application_summary | string | Synthetic natural-language description of the permit application |
| question | string | Intake question that must be answered using the policy manual |
| answer_json | string | Ground-truth JSON answer for the raw case record |

## Data Characteristics

- Knowledge base: `policy_sections.csv` contains 16 synthetic policy sections.
- Case set: `cases.csv` contains 360 synthetic permit intake questions.
- Task format: each answer must be grounded in one or more cited policy sections.
- Answer fields: review track, required documents, risk flags, escalation offices, service target, and cited policy section IDs.
- Multi-hop cases: some cases require combining multiple policy sections, such as food service plus historic review.
- Hidden answers: the preparation script removes `answer_json` from the public test cases and writes private answers separately for grading.

## License and Source

The dataset is generated synthetically for this challenge and is released under CC0 1.0 Universal. There is no external source URL because the policy manual and permit cases are fictional.
