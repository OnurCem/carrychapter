# CarryChapter update validation

## 0.3.0

Scope: source update to 0.3.0. No live Google Drive changes or cross-client transfer tests were performed.

| Check | Evidence | Result |
| --- | --- | --- |
| Both ZIPs contain the linked Drive reference | Rebuilt packages; compared archived SKILL.md and reference bytes to source; resolved local reference links; checked ZIP integrity and paths | Passed locally |
| Manifest version and package script | Parsed both JSON manifests and Python AST | Passed locally |
| Uploaded map with failed Doc registration and a concurrent budget addition | Independent agent received only current skill and simulated observations; planned reuse of the existing Drive ID, fresh read, targeted merge preserving budget, and read-back without claiming execution | Passed simulation |
| Reader permission with no image-inspection tool | Independent agent received only current skill and simulated observations; distinguished inspection capability from ACL failure and declined to infer map contents from its caption | Passed simulation |
| Owner-to-recipient image/PDF/spreadsheet/ZIP transfer | Requires two authorized accounts and live host tools | Not run |
| Web, desktop, and mobile host compatibility | Requires separate live clients | Not run |

The simulated runs validate decisions under the supplied observations, not actual connector execution, model invocation reliability, or recipient access. Use behavioral-scenarios.md for the live acceptance flow.


## 0.3.1

Scope: topic-aware filenames and copyable recipient prompts. File-reading behavior is unchanged from 0.3.0.

- Passed locally: both manifests parse and agree on 0.3.1; both ZIPs pass integrity checks and contain byte-identical canonical skill/reference files; OpenAI ZIP manifest matches source; relative skill links resolve; package script parses; YAML frontmatter parses with Ruby's YAML library; `git diff --check` passes.
- The skill-creator `quick_validate.py` could not run because the local Python lacks PyYAML. The YAML frontmatter check above used Ruby instead; this is not a claim that the full validator passed.
- Added behavioral acceptance cases for titles outside folders, Turkish copy/paste handoff, and pending invitations. The author did not execute these cases with live clients. No new simulations or Drive mutations were performed.
- User-reported acceptance (2026-11-30): the user reported that the latest tests passed. Client versions, action traces, and per-scenario results were not supplied; this is user-reported acceptance rather than an independently verified compatibility matrix.
