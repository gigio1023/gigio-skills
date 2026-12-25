---
name: design-exploration
description: >
  Explore technical directions for an open system, model, or agent design and
  show which observations would change the choice. Use for "how could we
  build this", "compare architectures", "what would you try first", "설계 방향
  탐색", "하네스 구조를 어떻게 잡을까", or "기술적으로 어디부터 바꿀까".
  NOT for reviewing one claim (idea-critique), a literature survey alone
  (literature-research), committing resources (praxis-direction), or writing
  up an agreed architecture (design-doc).
---

# Design Exploration

Lead with the decision and the observation that makes it difficult. Keep a supplied intuition in play and say what it predicts. If the user already explained the problem, move directly to alternatives. When cause-and-effect or evaluation criteria are still unknown (discovery regime), favor a cheap discriminating probe over locking an upfront architecture spec. A request for open questions can end with the consequential unknowns and a way to resolve each.

## Technical direction

Recover the intended behavior, the constraints that actually bind and who can change what. Distinguish the full target from an example the user supplied. Check existing decisions before reviving an option the user ruled out. Ask together only for missing judgments that would change the work. Show the consequences of each answer when progress is possible without one.

For an established system, follow a representative request from entry through model inputs, tool results, state writes and the final consumer. Inspect a contrasting trace if available. Cite the revision or run where a fact comes from. Code can show that a path exists. A trace can show which path ran. Check who else reads a shared record, how retries and older clients would behave after a change, and whether the harness can make the change locally. Prefer an existing project map or trace over another inventory.

Before combining tools, look for a real caller that needs one operation alone. A single search-and-save call can reduce round trips, but a reader may need previews without writes. Compare permission boundaries, partial failures and retry behavior on that request before choosing one interface or two.

Look for different mechanisms that explain the same observation. For each plausible direction, explain where it acts, what information or authority it needs, what behavior it risks losing and a case where its strongest competitor would do better. Include the current path when it remains viable. A simpler intervention that would work just as well changes the decision. Group parameter variants under the same mechanism. Three window sizes test one retrieval strategy. A missing paragraph boundary and a vocabulary mismatch predict different failures.

When drawing on another field, translate the mechanism into a prediction here and say where the analogy breaks. For example, a cache with explicit invalidation predicts stale reads until a revision changes. A language model may repeat an old claim even after a fresh read, so inspect which revision reached the final prompt. This check draws on [creative thinking for research](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/773a52944ba4747a18bd4ae9ade53fff041adcbc/21-research-ideation/creative-thinking-for-research/SKILL.md#L43-L57). For research-grounded exploration, link the relevant paper, implementation or negative result and state which assumptions transfer.

## A choice in an agent harness

Suppose an assistant cites an obsolete date after someone revises a shared note. The user's hunch is that summarization discards the correction. Inspect the retrieved revision, the context before and after summarization and the final answer on the same request.

- If the retriever returned the earlier edition, check whether the store had published the update at read time. Version-aware reads need an agreed freshness rule. Always returning the newest note would break requests for a historical edition.
- If the new date disappeared during summarization, replay from the same pre-summary state with the corrected passage retained under the same token budget. A local change to context selection may suffice. Check what the extra passage displaced.
- If the correction remained visible, inspect which source the answer used. Give the unchanged model a version-labeled pair in both orders. Sensitivity to order would weaken the case for a storage change.

A read-only assistant can cite the conflict or request clarification. Distinguish a personal correction from a change to the shared source. Test the same wording once as a private annotation and once as an approved shared revision. The interface may look identical while downstream readers should see different versions. If editors disagree, establish who can resolve the conflict before changing shared state. One trace can locate a failure and still leave its prevalence open.

## Decision and next observation

Prefer a check that makes the leading explanations predict different outcomes. Use existing evidence first. When a runnable sketch would resolve a behavioral question, see [throwaway prototypes](references/throwaway-prototype.md). State what would reverse the recommendation and what still needs judgment, such as the relative cost of a stale answer and a delayed one. Keep disagreements visible where competent readers prefer different tradeoffs.

Recommend a direction when asked and distinguish it from the user's decision. Exploration alone authorizes no implementation, shared-state change or new spending. If the request includes the next step, carry the constraints and open questions forward. No extra interview, critique, handoff or document is required.

Record selected and rejected options with the reasons the user gave. Use an existing project record when writing is in scope, otherwise answer in chat. Revisit a rejected option only when new evidence changes its premise.
