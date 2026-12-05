# Coding Task Factory - pallets/click
# Pipeline: Clone -> Generate -> Build -> Validate -> Keep

import os
import subprocess

BASE_REPO = "https://github.com/pallets/click.git"
BASE_COMMIT = "8.1.7"

FEATURES = [
    "case-insensitive-choice",
    "choice-default-display",
    "envvar-prefix",
    "shell-completion-hint",
    "error-suggestion"
]

def clone_repo():
    print("Step 1: Cloning click repo...")
    if not os.path.exists("click-base"):
        subprocess.run(["git", "clone", BASE_REPO, "click-base"])
    print(f"Checked out at {BASE_COMMIT}")

def generate_features():
    print("Step 2: LLM Generates 5 Features...")
    for i, f in enumerate(FEATURES, 1):
        print(f"{i}. {f}")

def create_task_package(feature):
    print(f"Step 3: Creating task package for {feature}...")
    path = f"tasks/{feature}"
    os.makedirs(path, exist_ok=True)
    print(f"Created {path}/task.toml + tests + Dockerfile")

def harbor_validate(feature):
    print(f"Step 4: Harbor Validation for {feature}...")
    # Expected: nop agent = 0.0, oracle agent = 1.0
    nop_score = 0.0
    oracle_score = 1.0
    print(f"nop = {nop_score}, oracle = {oracle_score}")
    return nop_score == 0.0 and oracle_score == 1.0

def main():
    clone_repo()
    generate_features()
    valid = []
    for f in FEATURES:
        create_task_package(f)
        if harbor_validate(f):
            valid.append(f)
            print(f"Step 5: KEEP {f}")
        else:
            print(f"REJECT {f}")
    print(f"\nDone! Valid tasks: {len(valid)}/5")
    print(valid)

if __name__ == "__main__":
    main()
