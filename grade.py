import json
from typing import Any

import pandas as pd


EXPECTED_KEYS = {
    "review_track",
    "required_documents",
    "risk_flags",
    "escalation_offices",
    "sla_business_days",
    "cited_sections",
}


def grade(submission: pd.DataFrame, answers: pd.DataFrame) -> float:
    prepared = prepare_for_metric(submission, answers)
    scores = []
    for _, row in prepared.iterrows():
        predicted = parse_answer(row["answer_json_submission"])
        expected = parse_answer(row["answer_json_answer"])
        scores.append(score_case(predicted, expected))
    return float(sum(scores) / len(scores))


def prepare_for_metric(submission: pd.DataFrame, answers: pd.DataFrame) -> pd.DataFrame:
    if set(submission.columns) != {"case_id", "answer_json"}:
        raise Exception("Submission must contain exactly case_id and answer_json")
    if set(answers.columns) != {"case_id", "answer_json"}:
        raise Exception("Answers must contain case_id and answer_json")
    if submission["case_id"].duplicated().any():
        raise Exception("Submission contains duplicate case_id values")
    if len(submission) != len(answers):
        raise Exception("Submission row count does not match expected row count")

    merged = answers.merge(
        submission,
        on="case_id",
        how="left",
        suffixes=("_answer", "_submission"),
        validate="one_to_one",
    )
    if merged["answer_json_submission"].isna().any():
        raise Exception("Submission is missing one or more case_id values")
    return merged


def parse_answer(value: Any) -> dict:
    if not isinstance(value, str):
        raise Exception("answer_json must be a JSON string")
    try:
        parsed = json.loads(value)
    except json.JSONDecodeError as exc:
        raise Exception(f"answer_json is not valid JSON: {exc}") from exc
    if not isinstance(parsed, dict):
        raise Exception("answer_json must decode to an object")
    missing = EXPECTED_KEYS - set(parsed)
    if missing:
        raise Exception(f"answer_json is missing required keys: {sorted(missing)}")
    return parsed


def as_set(answer: dict, key: str) -> set[str]:
    value = answer.get(key, [])
    if value is None:
        return set()
    if not isinstance(value, list):
        raise Exception(f"{key} must be a list")
    return {str(item).strip().lower() for item in value if str(item).strip()}


def f1(predicted: set[str], expected: set[str]) -> float:
    if not predicted and not expected:
        return 1.0
    if not predicted or not expected:
        return 0.0
    overlap = len(predicted & expected)
    if overlap == 0:
        return 0.0
    precision = overlap / len(predicted)
    recall = overlap / len(expected)
    return 2 * precision * recall / (precision + recall)


def score_case(predicted: dict, expected: dict) -> float:
    score = 0.0

    if str(predicted.get("review_track", "")).strip().lower() == str(
        expected.get("review_track", "")
    ).strip().lower():
        score += 0.20

    score += 0.25 * f1(as_set(predicted, "cited_sections"), as_set(expected, "cited_sections"))
    score += 0.20 * f1(
        as_set(predicted, "required_documents"),
        as_set(expected, "required_documents"),
    )
    score += 0.15 * f1(as_set(predicted, "risk_flags"), as_set(expected, "risk_flags"))
    score += 0.10 * f1(
        as_set(predicted, "escalation_offices"),
        as_set(expected, "escalation_offices"),
    )

    try:
        pred_sla = int(predicted.get("sla_business_days"))
        exp_sla = int(expected.get("sla_business_days"))
    except (TypeError, ValueError):
        pred_sla = None
        exp_sla = None
    if pred_sla == exp_sla:
        score += 0.10
    elif pred_sla is not None and exp_sla is not None and abs(pred_sla - exp_sla) <= 3:
        score += 0.05

    return min(score, 1.0)
