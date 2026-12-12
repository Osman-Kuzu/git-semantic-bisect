import argparse
import json


def first_failure(rows):
    low, high = 0, len(rows) - 1
    answer = None
    while low <= high:
        middle = (low + high) // 2
        if rows[middle]["passed"]:
            low = middle + 1
        else:
            answer = middle
            high = middle - 1
    return None if answer is None else rows[answer]["commit"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("history", type=argparse.FileType("r", encoding="utf-8"))
    args = parser.parse_args()
    rows = [json.loads(line) for line in args.history if line.strip()]
    failure = first_failure(rows)
    if failure is None:
        print("first failing commit: none")
        return 0
    print(f"first failing commit: {failure}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
