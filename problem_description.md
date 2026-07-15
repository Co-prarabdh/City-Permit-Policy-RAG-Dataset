# City Permit Policy RAG

## Overview

Build a retrieval-augmented answering system for a fictional city permit intake office. You are given a synthetic policy manual and a set of permit application questions. For each test case, retrieve the relevant policy sections and return a structured JSON answer grounded in those sections.

This is a RAG task, not a label prediction task. Good solutions should read the policy text, identify the controlling rules for each application, combine multiple policy sections when needed, and cite the exact section IDs used to support the answer.

## Public Files

- `policy_sections.csv` - the policy knowledge base
- `train_cases.csv` - example permit questions with `answer_json`
- `test_cases.csv` - permit questions to answer
- `sample_submission.csv` - required submission format

## Submission Format

Submit a CSV file with exactly these columns:

| Column | Type | Description |
|---|---|---|
| case_id | string | Identifier from `test_cases.csv` |
| answer_json | string | JSON object containing the grounded answer |

Each `answer_json` value must decode to an object with exactly these required fields:

- `review_track`: string
- `required_documents`: list of strings
- `risk_flags`: list of strings
- `escalation_offices`: list of strings
- `sla_business_days`: integer
- `cited_sections`: list of policy section IDs

Example:

```csv
case_id,answer_json
CASE-0007,"{""review_track"":""historic_preservation_review"",""required_documents"":[""facade_photographs"",""historic_compatibility_narrative"",""materials_schedule""],""risk_flags"":[""historic""],""escalation_offices"":[""historic_preservation""],""sla_business_days"":35,""cited_sections"":[""CPM-151""]}"
```

## Evaluation

Submissions are scored by deterministic partial credit against private answers. Higher scores are better. The grader checks:

- exact `review_track`
- F1 overlap for cited policy sections
- F1 overlap for required documents
- F1 overlap for risk flags
- F1 overlap for escalation offices
- exact or near match for `sla_business_days`

The final score is the mean case score from 0.0 to 1.0.

## Guidance

Strong approaches should retrieve relevant policy sections from `policy_sections.csv`, then generate or assemble a structured answer from those sections. The training cases are examples of the expected schema and reasoning pattern; the test cases should be answered from the policy knowledge base rather than by memorizing row order.
