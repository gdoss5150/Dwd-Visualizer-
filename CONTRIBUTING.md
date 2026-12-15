# Contributing to DRIP for Python

Maintain the original engine and its command-line interface.

1. Start from the current default branch. Use a focused topic branch and synthetic test data.
2. Follow the README to reproduce the behavior. Include a minimal regression test and update the changelog when behavior changes.
3. Run the checks below from the repository root. Report failures and skipped checks. For a UI change include the browser, screen width and a keyboard or touch walkthrough.
4. Open a pull request with a clear rollback path. Keep credentials, private work and generated caches out of the diff. Describe the origin and terms of any third-party content.

```sh
python -m pip install .
python -m unittest discover -s tests
dwd-visualizer --mode vogue --sex Female --json
```

Read [security reporting](SECURITY.md) before reporting a vulnerability. Check licensing with the owner before redistributing work. This guide grants no additional rights.
