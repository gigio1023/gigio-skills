<!--
Skeleton for a GitHub private vulnerability report. Replace every <...> and delete every comment.
The form has a title and four Markdown fields: Summary, Details, Proof of concept, Impact. Each
`### ` section below is pasted into the field of the same name; nothing else goes into the form.
There is no file attachment control, so the PoC script and any patch are embedded under
`#### <filename>` headings and everything else is offered on request. Read the repository's
SECURITY.md, its reporting form, and its published advisories first, and sort those by voice:
copy a repository that publishes reporter text as-is; take only field conventions from one that
rewrites. Summary, Details, and Impact must read as advisory text that can be published unchanged.
Title field: <component> <does what wrong> when <condition>; under about 120 characters.
-->

### Summary

<!-- One to three sentences. Subject is the component or the affected application. For a variant,
open with the prior advisory ID and what its fix covered, then the missing axis. -->
<The component> <does what wrong> when <condition>, so <an actor with what access> can <demonstrated result>. <Minimum precondition, and whether the default configuration is affected.> <For a variant: prior ID, what it covered, the axis it missed.>

### Details

<!-- Tested version and environment first. Then root cause: symbol first, file:line pinned to the
commit, exact quoted lines with a comment at the missing check, and the sibling path that does
check. Then the layered affected range. Then the suggested fix with the patch embedded. -->
Tested: <package> `<version>` at commit `<sha>`, <OS, runtime, how it was run>.

`<symbol>` (`<path>` at `<sha>`, lines <a> to <b>):

```<language>
<exact quoted lines>   # <comment at the missing check>
```

`<sibling symbol>` (`<path>`, lines <c> to <d>) <does perform the check>:

```<language>
<exact quoted lines>
```

<Why this produces the flaw, in two or three sentences.>

Affected versions, reporter's estimate for the maintainers to confirm:

- Executed: `<version>` at `<sha>`.
- Source-compared, not executed: <tags where the code is unchanged, and how checked>.
- Unknown: <bound not established>.
- Proposed range: `>= <low>, <= <high>` <per release line>.

Suggested fix, a proposal: <root fix in one or two sentences>; <defense in depth, if any>. The patch below is against `<sha>` and <how it was tested: the PoC against the patched tree, the existing tests that pass>. <Design choice left to the maintainers.>

#### <fix-name>.patch

```diff
<patch>
```

### Proof of concept

<!-- Setup uses legitimate access; attack uses only the attacker's. Name the identity at each
step. Expected and observed for the attack; controls on the same build; the fixed build. Then the
script, byte-identical to the one you ran. -->
Setup, as <identity>:

1. <step>
2. <step>

Attack, as <identity with attacker access only>:

3. <exact request or command>

   Expected: <what a correct system returns>.
   Observed: <what it returned>.

Controls on the same build:

4. <boundary holds through the normal path>: <observed>.
5. <no or wrong credential rejected>: <observed>.

Patched build (`git apply` of the diff above): step 3 returns <observed>; steps 4 and 5 unchanged.

`<script name>` below does steps 1 to 5 itself; run `<command>`.

#### <script name>

```<language>
<script>
```

### Impact

<!-- Demonstrated capability in the present tense. Preconditions: attacker privilege, configuration
and whether it is the default, how the attacker learns any identifier it needs and how hard that is,
victim action, deployment. Not affected, as a list. An undemonstrated chain in its own conditional
sentence. Severity only as the venue asks, as the reporter's estimate with its vector. Then
tooling, disclosure, credit, and the on-request line. -->
<Actor> can <demonstrated capability>.

Preconditions: <list>. <How the needed identifier is learned, and its cost.>

Not affected: <modes, transports, configurations, with the reason for each>.

<If X, then Y; not demonstrated.>

Severity, reporter's estimate: CVSS 3.1 `<vector>`; <one sentence per metric a reader could dispute>. <Your policy's rating table says ...; I leave the rating to you.>

Tooling: <tool or assistant> <located the issue, drafted the PoC, drafted the patch, drafted this text>. I <ran the PoC on the stated version, read the cited code and the patch>. <Who wrote this text.>

Disclosure: <timeline you follow or propose>; <known exploitation, or none known>; <who else has the details, or no one>. Credit: <handle>. The recorded runs, <test file>, and <recording, if one exists> are available on request.
