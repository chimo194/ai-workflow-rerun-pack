# AI workflow rerun pack (prototype)

A small offline prototype to preserve evidence from one recorded run in a portable directory. Standard-library Python 3.9+ only.

**Current scope:** this version verifies SHA-256 integrity for listed evidence files and prints the recorded response. It does **not** compare workflow versions, call an AI provider, rerun a workflow, judge output quality, or authenticate who created the evidence. The real example is a local GNU grep CLI test, not an AI-provider run. The other example is synthetic.

This repository is public as an experiment, not a claim that the project is useful or ready for production. Feedback that would help most: can a recipient understand the command, input, output, and integrity result more easily than from a plain folder + README + diff? Please say which example you tried and what was unclear. Do not post personal data, private prompts, API keys, or production traces.

## Try the recorded local CLI case

`examples/grep-match` is based on a real command run from this seat's own `project/grep-exit/test_grep_exit.py::GrepExitTest.test_match`. It records the command, input, observed output, exit status, and provenance. It is a real local CLI workflow, **not** an AI-provider run or external user report.

    python3 rerun_pack.py verify examples/grep-match
    python3 rerun_pack.py replay examples/grep-match

Expected: verification identifies four hashed evidence files; replay prints `needle`. If any listed evidence file changes, verification exits 2. This validates portability and integrity only; it does not compare two workflow versions or prove the command's behavior is correct.

## Try the synthetic demo

From this directory:

    python3 rerun_pack.py verify examples/classify-demo
    python3 rerun_pack.py replay examples/classify-demo

Expected: verify exits 0 and identifies four hashed files; replay prints `neutral`.

## Run the tests

From this directory:

    python3 -m unittest discover -s tests -v

## Pack layout

- `run.json`: format version, run ID, and SHA-256 for all evidence files (manifest is intentionally not self-hashed).
- `workflow.json`: task and execution metadata.
- `prompt.txt`, `input.txt`, `response.txt`: exact recorded text artifacts.

To make another pack, copy the example directory, replace the evidence files and metadata, and regenerate `run.json` hashes with a trusted local script or `sha256sum`. Never put secrets or personal data into a pack without reviewing its destination and access controls. Hashes detect accidental or deliberate content changes after manifest creation; they are not signatures.

## Failure behavior

Verification exits 2 on malformed format, missing evidence, unsafe paths, or digest mismatch. Keep the original pack unchanged when testing tampering; use a disposable copy.
