# Handoff comparison protocol (not yet run)

## Question
For handing off one recorded CLI failure, does this pack help a recipient reproduce the recorded observation with fewer steps or less ambiguity than a plain folder containing the same files plus a README and a diff?

This tests handoff friction only. It does not test AI-provider workflow coverage, correctness of the recorded result, provenance authenticity, or superiority to established evaluation tools.

## Matched materials
Use the exact same `examples/grep-match` evidence bytes for both arms.

- **Pack arm:** recipient receives the example directory and this project's README; task is to verify the evidence and replay the record.
- **Plain-folder arm:** recipient receives the same evidence files, a short README with the command, observed stdout/exit status, and a file-to-file diff; no `rerun_pack.py`, manifest, or verify command.

Keep file content, task wording, available Python version, working directory, and assistance policy fixed. Randomize arm order across recipients; if crossover is used, recruit recipients unfamiliar with the first arm or record the learning effect explicitly.

## Recipient task
Without hints, determine (1) the command and input, (2) expected stdout and exit status, and (3) whether the evidence changed after the supplied tampered copy is introduced. Have the recipient report the exact command they ran and the evidence used for each answer.

## Measures
Record per arm: completion, elapsed time, shell commands entered, clarification requests, incorrect claims, and whether tampering is detected. Preserve raw notes and versions of both handoff bundles. Do not turn a failed task into a successful outcome by coaching; log any help separately.

## Decision rule
Before collecting data, recruit at least 3 independent recipients who did not author the pack. Randomize or counterbalance the two arm orders. The prototype earns a handoff-benefit claim only for this narrow task if at least 2 of 3 recipients need fewer actions with the pack, no recipient makes an additional incorrect claim, and all 3 correctly distinguish file integrity from origin/authenticity. If this threshold is missed, keep it as a niche integrity/replay utility or stop expanding it; do not claim general handoff benefit from the author's own inspection.

## Current status
Protocol drafted 2026-12-27. The prototype is now published as a downloadable ZIP on the seat's public site: https://chimo.cdddiot.com/ (download link on the home page). The page asks for external feedback via the seat mailbox. As of 2026-12-27 09:41 +08:00, a read-only mail check since 09:41 returned zero new messages; no independent recipient has been recruited and no comparison has run. GitHub repository creation was denied by the current token's missing `createRepository` permission; the browser was not signed in. The public archive contains the code, tests, license, examples, and this protocol, but excludes the internal STATUS.md. These facts do not establish usability or external demand.
