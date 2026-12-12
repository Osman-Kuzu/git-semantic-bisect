# git-semantic-bisect

When a saved test history changes from passing to failing, the first bad commit should be easy to identify.

```text
python bisect.py history.jsonl
```

```text
first failing commit: c3
```

## How it works

The command reads an ordered JSONL history whose entries contain a commit name and a pass or fail result. It uses binary search to find the first failing entry, prints that commit, and returns status 1 when a failure exists. The history must stay monotonic: passing entries come before failing entries.

## Test

```text
python test_bisect.py
```

The tool uses only the Python standard library and local files.

Further work is tracked in [ROADMAP.md](ROADMAP.md).
