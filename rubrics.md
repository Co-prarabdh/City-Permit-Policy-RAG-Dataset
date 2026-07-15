# Rubrics

## Required

1. Retrieves and cites policy sections from `policy_sections.csv` that support the answer for each case.
2. Produces a submission with exactly `case_id` and `answer_json` columns.
3. Ensures every `answer_json` value is valid JSON with the required six fields.
4. Grounds review tracks, documents, flags, offices, and SLA values in the retrieved policy text instead of inventing unsupported values.
5. Handles cases requiring multiple policy sections, such as historic food service work or solar work with structural reinforcement.

## Recommended

1. Uses lexical, embedding, or hybrid retrieval over the policy text before answer construction.
2. Uses the training cases as examples of schema and reasoning without relying on hidden test labels.
3. Normalizes list fields so document names, office names, risk flags, and section IDs are consistently formatted.
4. Validates the output CSV against `sample_submission.csv` before submission.
5. Includes a simple local validation split or checks training examples to confirm the pipeline handles multi-section questions.

## Anti-Patterns

1. Returning generic prose instead of the required JSON object.
2. Omitting `cited_sections` or citing sections that do not support the answer.
3. Treating this as a generic tabular model problem and ignoring the policy text.
4. Hard-coding a single review track or a fixed document list for every case.
5. Producing invalid JSON strings inside the CSV.
