# Sources and Maintenance Notes

This skill adapts ideas from open engineering workflows and cognitive/epistemology literature into an original, domain-general pre-work protocol under this repository's MIT license.

## Engineering workflow inspiration

- **Lauren Tan (`@poteto`), `pstack` (`/reframe` and `/sharpen`):** Inspired the two-part entry ramp of starting from raw operator artifacts, splitting ambiguous problem frames with distinguishing signs, borrowing cross-field analogies with explicit break points, verifying every cited link before keeping it (`/reframe`), and deepening tasks via top-practitioner raw materials, external oracles, and experiment-vs.-preference separation (`/sharpen`). Source inspected at `backnotprop/pstack` (`skills/reframe/SKILL.md`, `skills/sharpen/SKILL.md`).

## Cognitive science and epistemology foundations

- **Threshold Concepts:** Jan H. F. Meyer & Ray Land (2003), *"Threshold Concepts and Troublesome Knowledge: Linkages to Ways of Thinking and Practising within the Disciplines,"* ETL Project Occasional Report 4 — motivates restricting Step 1 to 4–6 transformative, decision-changing concepts rather than flat glossary dumps.
- **Structure-Mapping and Negative Analogy:** Dedre Gentner (1983), *"Structure-Mapping: A Theoretical Framework for Analogy,"* *Cognitive Science* 7(2):155–170; Mary Hesse (1966), *Models and Analogies in Science* — motivates transferring relational structure across neighboring fields while explicitly stating where the analogy breaks (*negative analogy*).
- **Problem Setting and Frame Innovation:** Donald A. Schön (1983), *The Reflective Practitioner*; Kees Dorst (2015), *Frame Innovation: Create New Thinking by Design* (MIT Press) — motivates explicit problem reframing before solution execution.
- **Epistemic Trespassing and Interactional Expertise:** Nathan Ballantyne (2019), *"Epistemic Trespassing,"* *Mind* 128(510):367–395; Harry Collins & Robert Evans (2007), *Rethinking Expertise* (University of Chicago Press) — motivates separating *settled* consensus from *contested* debates and anchoring every frame to an external oracle so fluent AI terminology does not create an illusion of domain mastery.

## Maintenance rules

- Keep implicit invocation enabled (`allow_implicit_invocation: true` in `agents/openai.yaml`, no `disable-model-invocation: true` in `SKILL.md`) with a tight, bounded description (<= 380 chars) and explicit exclusions (`terminology`, `literature-research`, `research-framing`) so `/reframe-task` triggers naturally from casual requests without shadowing routine coding or lookup tasks.
- Keep `SKILL.md` crisp and focused on adaptive procedure; put worked examples and templates in `references/protocol-and-rubric.md`.
- Do not copy proprietary or private project examples into this public package; keep all worked examples synthetic.
