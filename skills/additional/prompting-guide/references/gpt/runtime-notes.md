# GPT migration checks

Compare the exact source and target integrations against the [official model catalog](https://developers.openai.com/api/docs/models) and the host's supported controls. Record which explicit settings were required, which were incidental defaults and which are unsupported. Do not silently change a requested value. Drop an inherited tier or effort override when it has no applicable target setting or user requirement.

For a failed tool call, compare the available schema with the emitted arguments before editing the prompt. For a missing follow-up, inspect the pending result, cancellation or steering message and which events the host delivered to the model. Preserve uncertain state when the trace cannot distinguish those explanations.
