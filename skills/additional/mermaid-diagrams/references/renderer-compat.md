# Mermaid renderer compatibility

Record the check date, destination, renderer version when observable, and whether the destination preview was inspected. A CLI version can resolve a range of engine versions. A project lockfile can also differ from the deployed viewer.

## Version evidence

- In a viewer that supports it, render an `info` diagram. Otherwise inspect the deployed bundle or resolved project dependency. Record an unknown version when the evidence stops at a dependency range.
- Check specialized shapes, labels and configuration against the actual renderer. Treat theme selection, link handling and layout as host choices. Keep important text and relationships legible if an optional feature disappears.
- On 2026-12-12, a local Chromium run with Mermaid core 12.3.0 rendered a left-to-right flowchart and an indented top-to-bottom flowchart. The run covered those inputs only. Check a hosted preview separately.

## Markdown coverage

Both scripts use Bash and awk. They recognize space-indented backtick and tilde fences, accept a first info word of `mermaid`, and skip literal examples wrapped in a longer code fence. A missing closing fence on a recognized diagram stops the check. This reader does not resolve Markdown container semantics. For blockquotes, tabs, embedded HTML or ambiguous code samples, compare with the document's Markdown preview and check any omitted diagrams separately.

Use the project's installed [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli) where available.

```bash
MERMAID_CLI=/path/to/mmdc scripts/validate_mermaid_markdown.sh document.md
```

Without `MERMAID_CLI`, the validator invokes `@mermaid-js/mermaid-cli@12.0.0` through `npx -y`. Set `MERMAID_CLI_VERSION` to a reviewed CLI release for another target. Check Node and browser requirements for that release. A missing dependency or an unauthorized download leaves rendering unverified.

The validator renders each detected block separately into a temporary directory and checks for a nonempty SVG containing an SVG start tag. It reports the CLI version and fails on a renderer error or a missing output. The scripts remove temporary files on exit. Inspect the destination preview or render separately for a visual check. A zero-block result on a file expected to contain diagrams is a coverage gap.
