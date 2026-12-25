---
name: design-doc
disable-model-invocation: true
description: >
  Record or revise a chosen design and the evidence behind it for "write a design doc", "update the ADR", "설계 문서 써줘" or "설계 결정 기록 갱신해줘", NOT for choosing a concept (design-exploration), challenging an idea (idea-critique or review-panel, manual-only) or scheduling work (work-plan).
---

# Design record

For a single decision, find the relevant architecture decision record and update it in place. If the project treats approved records as immutable, link a successor under its established convention. Keep one authoritative history. A cache expiration change can fit in a paragraph recording the policy, the stale reads it addresses, its cost and the reason for choosing it. Do not create a second log or an experiment queue for it.

Use a longer design document when several interfaces, alternatives or teams must agree. When cause-and-effect or evaluation criteria are still open, run a cheap discriminating Speed-1 probe (`design-exploration`) before locking an upfront design document. Follow the project's template or adapt [the design outline](assets/design-doc.template.md). Include only sections the decision needs. Link existing decisions and the relevant revision of the code. State the user-visible outcome, the selected mechanism, dependencies, alternatives that could change the choice and any unresolved questions. Mark proposals separately from accepted commitments. Preserve the status and constraints of an existing record.

## Model and agent designs

When learned behavior or an agent loop affects the outcome, use [interfaces and verification](references/interfaces-and-verification.md) to connect each relevant boundary to a check. State what the host enforces, which behavior a fixed input can demonstrate and where comparison or human judgment is needed. Include the conditions under which results could change the decision.

For a proposed model replacement, pair the latency budget at a specified load with quality requirements on comparable inputs. Include both newly fixed and newly failing cases. A faster response may still miss an important class of inputs. Keep disputed labels and missing evidence visible. Do not invent a threshold or treat a design as proof of readiness.

Use [decision history and pending measurements](references/decision-log-and-queue.md) when multiple outstanding experiments affect the design. Link the existing source of truth. Record why later evidence changes an earlier choice, preserve the earlier rationale and resolve only the questions the measurement actually answers.

## Delivery

Keep the document at the requested location or in the project's established design directory. Check that readers can reach the evidence and distinguish the current choice from earlier alternatives. A document request alone does not authorize implementation, model runs or external publication.
