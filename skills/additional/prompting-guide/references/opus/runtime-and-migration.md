# Claude runtime migration

Check the exact target in [Claude's model documentation](https://platform.claude.com/docs/en/about-claude/models/overview) and the installed host. Reconcile supported request fields, tool results, context handling and stop states there. Do not copy old thinking controls, beta headers or effort defaults into another release without verification.

If a failure precedes the first model response, inspect the request error or host event before changing wording. If output is incomplete, distinguish interruption, tool continuation and terminal status. Honor refusals and approval boundaries. Never reinterpret a transport failure as a model judgment.
