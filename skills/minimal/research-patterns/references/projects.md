# Project Bindings

Keep project-specific corpus paths, local search commands, and coded survey files inside each project repository (for example, `docs/research-patterns.md` or `STATE.md`), never inside this shared skill package.

Before collecting new papers, look for an existing project binding with these five entries:

1. **Research library root:** Path to cached papers, notes, and any local search helper.
2. **Pattern entry point:** Existing synthesis memo and denominators already coded.
3. **Coded survey rows:** Path to JSONL/CSV rows, independent recode subset, and inter-annotator agreement summary.
4. **Project continuity skill or guide:** Any repo-local paper or benchmark guide that governs writing or claims.
5. **Output path & rebuild command:** Where new studies belong and which index or validation command to run after adding them.

When no binding exists in the current repository, ask or establish one directory under the project's research folder for corpora and coded rows, keeping them out of production source trees.
