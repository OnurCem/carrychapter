# Drive file update validation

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
