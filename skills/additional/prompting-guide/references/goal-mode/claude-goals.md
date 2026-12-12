# Claude Code goals

Check the installed command and [Claude Code goal documentation](https://code.claude.com/docs/en/goal) for the active version. Treat a request for text as a draft. If the target session requires user input, return the ready-to-submit command without claiming a state change.

```text
/goal <outcome>. Verify <condition> with <observable check>. Report the observed result in the conversation. Preserve <constraints>. Pause if <actual blocker or decision>.
```

Keep decisive evidence visible to the evaluator. If a worker wrote a report, name the finding and the verification result in the conversation as well as the file location. An evaluator with access only to the conversation cannot inspect a file or run the command independently.

When translating from Codex, keep the same scope, acceptance evidence and stopping conditions. A budget or host control that cannot be represented in the target needs a separate warning. Never replace it with an invented equivalent.
