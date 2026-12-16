# Nebius Token Factory

Checked against the Token Factory documentation on 2026-12-02. Token Factory is the per-token inference API; its spend is separate from Nebius AI Cloud compute.

## Spend

- The documentation lists no usage or billing API; usage and transactions are console pages ([billing](https://docs.tokenfactory.nebius.com/other-capabilities/billing-new)). The user may not have access to them.
- Estimate from local records: every call's model, uncached input, cached input, and output tokens, priced with the catalog. Responses report cached tokens in `usage.prompt_tokens_details.cached_tokens` (chat completions) or `usage.input_tokens_details.cached_tokens` (Responses API); prompt tokens include the cached ones ([cached tokens](https://docs.tokenfactory.nebius.com/cached-tokens.md)).
- Prices: `GET {base_url}/models?verbose=true` with the API key returns a `pricing` object per model with `prompt`, `input_cache_read`, and `completion` in USD per token ([list models](https://docs.tokenfactory.nebius.com/api-reference/models/list-models.md)). Save the response with its date; prices change.
- Write the usage as JSONL (`model`, `input_tokens`, `cached_input_tokens`, `output_tokens`, optional `source`; set `input_includes_cached: true` when input counts both) and run `gpu_ledger.py tokens usage.jsonl --models models.json --by-source`. Pass `-` to read usage from stdin when converting another tool's records on the fly, so no intermediate file is needed. Map tool-specific model names to catalog ids in the profile's `token_factory.aliases`, and record in the profile where each tool keeps its per-call token counts once that layout is confirmed.
- Where a tool already logged a cost per call, compare it with the repriced figure; rows without a logged cost are estimates only.
- Calls made through OpenRouter or another gateway with Nebius as the provider bill to that gateway. Keep them out of this total.
- Every key on the same organization draws on one balance; local records cover only the user's own machines and tools.

## Model choice

- Agent loops resend their context, so most input is cached. Compare models on blended price at the workload's own mix of uncached input, cached input, and output, not on the headline input price. Observed: a model whose cached-input price was about 40 times another's made cached reads the largest share of its cost.
- Keep the user's chosen default models in the profile and use them unless the user asks for a comparison.

## Rate limits

- Limits adapt over rolling 15-minute windows: usage at 80% or more of the limit raises it by 20%, usage at 50% or less lowers it, up to four times the base ([rate limits](https://docs.tokenfactory.nebius.com/ai-models-inference/rate-limits.md)). A 429 with `x-ratelimit-remaining-requests` or `-tokens` headers means the window is exhausted.
- A permanent increase goes through the Enterprise contact form, not a self-service request. Plan parallel workers against the current RPM and TPM, and back off on 429 instead of adding workers.
