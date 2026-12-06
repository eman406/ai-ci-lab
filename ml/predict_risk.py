
import os
import subprocess

import joblib
import pandas as pd

FEATURES = [
    "files_changed",
    "lines_changed",
    "deps_updated",
    "test_duration_trend",
    "author_recent_commits"
]


def diff_features(base):
    result = subprocess.run(
        [
            "git",
            "diff",
            "--numstat",
            f"{base}...HEAD"
        ],
        capture_output=True,
        text=True,
        check=True
    )

    files_changed = 0
    lines_changed = 0
    deps_updated = 0

    for line in result.stdout.splitlines():
        parts = line.split("\t")

        if len(parts) != 3:
            continue

        added, deleted, filename = parts

        files_changed += 1

        if added.isdigit():
            lines_changed += int(added)

        if deleted.isdigit():
            lines_changed += int(deleted)

        if filename == "requirements.txt" and added.isdigit():
            deps_updated += int(added)

    # Temporary estimates for the two new features.
    test_duration_trend = 0.5
    author_recent_commits = 5

    return {
        "files_changed": files_changed,
        "lines_changed": lines_changed,
        "deps_updated": deps_updated,
        "test_duration_trend": test_duration_trend,
        "author_recent_commits": author_recent_commits
    }


def main():
    base = os.environ.get("BASE_REF", "main")

    features = diff_features(base)

    model = joblib.load("ml/model.joblib")

    X = pd.DataFrame([features], columns=FEATURES)

    probability = model.predict_proba(X)[0][1]

    if probability < 0.30:
        level = "LOW"
    elif probability < 0.60:
        level = "MEDIUM"
    else:
        level = "HIGH"

    print(f"Build risk: {level} ({probability:.3f})")

    contributions = model.coef_[0] * X.iloc[0].values

    reasons = sorted(
        zip(FEATURES, contributions),
        key=lambda item: item[1],
        reverse=True
    )

    with open("risk_comment.md", "w") as file:
        file.write(f"## Build Risk: {level}\n")
        file.write(f"Failure probability: {probability:.3f}\n\n")
        file.write("### Top contributing factors\n")

        for feature, value in reasons[:2]:
            file.write(f"- {feature}: {value:.3f}\n")

    with open("risk_level.txt", "w") as file:
        file.write(level)

    if "GITHUB_OUTPUT" in os.environ:
        with open(os.environ["GITHUB_OUTPUT"], "a") as file:
            file.write(f"level={level}\n")


if __name__ == "__main__":
    main()
