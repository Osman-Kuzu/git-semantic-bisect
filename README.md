# git-semantic-bisect

When a saved test history changes from passing to failing, the first bad commit should be easy to identify.

```text
python bisect.py history.jsonl
```

```text
first failing commit: c3
```

The command exits with status 1. It bisects a saved monotonic pass/fail history. It does not run Git commands or tests.

## Test

```text
python test_bisect.py
```

The tool uses only the Python standard library and local files.

What is not built yet is listed in [ROADMAP.md](ROADMAP.md).
