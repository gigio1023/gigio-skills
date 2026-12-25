# Security Root-Cause, Variant Analysis & Refutation Audit

Apply these practitioner patterns (Trail of Bits, Google Project Zero, James Kettle, Halvar Flake) whenever diagnosing security flaws, parser bugs, auth/boundary violations, or multi-component failures.

## 1. Context-First Comprehension (`audit-context-building`)

Before hunting or claiming a bug, map the exact entry points, trust boundaries, privilege transitions, and invariants function by function. Never diagnose a security flaw from a single grep hit without tracing caller guards and runtime preconditions on the shipped build.

## 2. Differential & Boundary Analysis

- **Differential Review (`differential-review`):** Use `git blame` and commit history on removed or weakened checks; trace transitive callers to bound blast radius; identify missing regression tests.
- **Parser Differentials (James Kettle):** Look wherever two components interpret the same byte stream, header, token sequence, or serialized object differently (proxy vs. backend, size-pass vs. decode-pass, validator vs. executor, auth check vs. consumer). Use out-of-band callbacks (OAST) or instrumented observers to make blind/asynchronous execution paths talk.
- **Weird Machines & Primitives (Halvar Flake):** Classify each defect by the exact primitive it yields (info leak, OOB read/write, state desync, auth confusion, sandbox escape) and whether weak primitives compose across boundaries rather than discarding low-severity hits prematurely.

## 3. Four-Step Formalized Variant Analysis (Project Zero / Trail of Bits)

Because ~40-50% of in-the-wild 0-days are variants of previously patched bugs (Project Zero RCA data), never stop at one fix or one PoC:

1. **Extract Root Cause:** State the broken structural invariant, not the surface crash line.
2. **Exact-Match Calibration:** Write a narrow CodeQL, Semgrep, or `rg`/AST query matching *only* the known defect to calibrate zero false negatives.
3. **Controlled Stepwise Generalization:** Relax one abstraction axis at a time (tag/opcode switches, sibling parsers, adjacent endpoints, consumer guards) while pruning noise.
4. **Bug-Class Elimination:** Turn confirmed variants into permanent structural guards or CI regression rules rather than symptom-only patches.

## 4. Mandatory Refuting Verifier (`fp-check`) & Negative-Space Logging

- **Refute Before Claiming:** Run a dedicated adversarial pass trying to *disprove* reachability, exploitability, or vendor trust-boundary violation (check real shipped defaults, downstream consumer caps, and prior CVE/PR history).
- **Minimal Repro (Delta Debugging):** Shrink the PoC to the minimal deterministic trigger stripping coincidental environment or harness artifacts.
- **Negative-Space Log:** Record dead ends explicitly (`surface -> commit SHA -> hypothesis tested -> blocking guard/mitigation -> unmeasured edges`) so teammates and future sessions never re-audit closed branches.
