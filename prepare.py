from __future__ import annotations

from hashlib import sha256
from pathlib import Path

import pandas as pd


SALT = "city-permit-policy-rag-public-split-v2"
TEST_FRACTION = 0.22


def stable_fraction(value: str) -> float:
    digest = sha256(f"{SALT}:{value}".encode("utf-8")).hexdigest()
    return int(digest[:12], 16) / float(16**12)


def prepare(raw: Path, public: Path, private: Path) -> None:
    public.mkdir(parents=True, exist_ok=True)
    private.mkdir(parents=True, exist_ok=True)

    policy = pd.read_csv(raw / "policy_sections.csv")
    cases = pd.read_csv(raw / "cases.csv").sort_values("case_id").reset_index(drop=True)

    test_mask = cases["case_id"].map(stable_fraction) < TEST_FRACTION
    train_cases = cases.loc[~test_mask].copy()
    test_cases = cases.loc[test_mask].copy()

    answers = test_cases[["case_id", "answer_json"]].copy()
    test_cases = test_cases.drop(columns=["answer_json"])

    sample_submission = pd.DataFrame(
        {
            "case_id": test_cases["case_id"],
            "answer_json": [
                '{"review_track":"","required_documents":[],"risk_flags":[],"escalation_offices":[],"sla_business_days":0,"cited_sections":[]}'
            ]
            * len(test_cases),
        }
    )

    policy.to_csv(public / "policy_sections.csv", index=False)
    train_cases.to_csv(public / "train_cases.csv", index=False)
    test_cases.to_csv(public / "test_cases.csv", index=False)
    sample_submission.to_csv(public / "sample_submission.csv", index=False)
    answers.to_csv(private / "answers.csv", index=False)


if __name__ == "__main__":
    root = Path(__file__).parent
    prepare(root / "raw", root / "public", root / "private")
