import json
from pathlib import Path

def compute_stats(testsuite_path: str):
    tests_path = Path(testsuite_path)
    testcases = json.loads(tests_path.read_text(encoding="utf-8"))

    scores = {}
    avg_score = 0
    below_01 = 0
    below_02 = 0
    below_05 = 0
    above_08 = 0
    above_09 = 0

    for case in testcases:
        value = case["score"]
        scores[case["test_id"]] = value
        if value <= 0.5:
            below_05 += 1
            if value <= 0.2:
                below_02 += 1
            if value <= 0.1:
                below_01 += 1
        elif value >= 0.8:
            above_08 += 1
            if value >= 0.9:
                above_09 += 1

    values = list(scores.values())
    avg_score = sum(values) / len(values)

    data = {
        "average": avg_score,
        "below_0.1": below_01,
        "below_0.2": below_02,
        "below_0.5": below_05,
        "above_0.8": above_08,
        "above_0.9": above_09,
    }

    data_path = tests_path.with_stem(f"{tests_path.stem}_stats")
    data_path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

if __name__ == "__main__":
    compute_stats(
        "GEvalSetup/with_first_three_records/bug_report/tests/gemini-3.5-flash-lite/source_only/suite_0_evaluation.json"
    )