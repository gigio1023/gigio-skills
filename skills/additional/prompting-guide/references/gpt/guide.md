# GPT prompt editing

Consult the [OpenAI prompting guide](https://developers.openai.com/api/docs/guides/prompt-engineering/) for the intended model and integration. Use [runtime checks](runtime-notes.md) for migration and [instruction design](instruction-design.md) for repository instructions or skill discovery.

The [prompt template](../../assets/gpt/prompt.template.md) and [examples](prompt-patterns.md) cover task scope, tool use, delegation and verification. Adapt one decision at a time. A prompt that names the expected state and observable proof may replace a fixed sequence of steps, provided it still preserves any ordering dependencies and approval boundaries.
