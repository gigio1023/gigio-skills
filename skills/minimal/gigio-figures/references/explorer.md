# Explorer Mode for Systems, Runs and Proposals

Never explain an architecture, agent pipeline or design proposal by filling rounded boxes with paragraphs and linking them with arrows. Ground the view in recorded execution data and let the reader inspect details on demand (Shneiderman).

## Three views for an existing system

Take one real recorded run (never invented counts) and offer up to three focused views under simple top tabs:

1. **Step-through trace of one item.** Follow one real request, ticket or finding from intake to final output across concrete steps (e.g., 8–15 steps). Each step shows:
   - timestamp and one-sentence summary;
   - actual input or output excerpt;
   - what state changed at this step;
   - up to three real measurements (latency, size, count);
   - one-line definition of any new term first introduced here.
   - Pair with a compact location map whose boxes hold component names only (no prose paragraphs inside boxes).
2. **Whole-run timeline.** Place the full run on a shared left-to-right time axis where each bar is a real job, worker or stage. Clicking a bar expands what ran inside it, plus idle gaps and stalls.
3. **Interactive strata (layers).** Stack the system layers from outside to inside. Clicking a layer reveals actual call counts, message/byte volumes and latencies from the recorded run—explicitly listing unused tools, dead events or zero-call paths alongside active ones.

## Four-part sequence for a design proposal

When no production run exists yet, never fall back to abstract prose cards. Show four concrete frames grounded in a real historical record:

1. **Before vs. after record shape.** One real record in today's schema beside its proposed schema.
2. **Accumulation volume.** How many records accumulate over a real run or period (unit or strip view).
3. **Caller contract.** What a real caller asks and what it gets back.
4. **Replayed case.** The same historical case replayed step-by-step under the proposal, with every new step explicitly marked `"proposed"` and carrying zero measured numbers.

## Controls, mobile layout and checks

- Provide explicit **Previous / Next** buttons, a step scrubber and URL hash states (`#trace`, `#time`, `#layers`, `#step-3`) so every view is linkable and inspectable. Never use autoplay.
- Design for **390 px phone width** first: no horizontal page scroll, tap targets readable (`>= 13 px` floor), and detail panes stacking cleanly below the map or timeline.
- Where the host medium (such as Notion or PDF) cannot run HTML, embed one clear still frame rendered via `render.py` with a link to the interactive artifact.
- Check every state with `render.py index.html --width 390 --state '#trace'` (and `#time`, `#layers`): zero console errors and zero horizontal overflow.
- Start from the working phone-first template at [explorer-starter.html](../assets/explorer-starter.html), which implements all three views (`#trace`, `#time`, `#layers`), `Prev`/`Next` controls, step scrubber (`#step-N`), `tabular-nums` metric tables, and an embedded `<script id="figure-record">` ready for `render.py`.
