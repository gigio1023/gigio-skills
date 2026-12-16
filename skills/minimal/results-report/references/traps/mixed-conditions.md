# Mixed Conditions

**Applies when:** compared rows differ in anything besides the factor under study.

**Compute and write in the trap ledger:** a conditions table with one row per compared row, and the list of fields that differ.

If the computed number shows the trap does not apply, write nothing about it.

## Rules

- The conditions table records model id, provider or route, effort, hardware, harness, judge, and date per compared row, taken from source records. Similar names are not the same model, and a file name is not a source record.
- Rows whose conditions differ are separated in the chart by facet or marker, and the difference is stated at the chart. [`insight-dashboard` ranking pattern]
- When several things changed at once, the difference belongs to the bundle; no single factor gets the credit. [Braintrust eval-report skill, as an idea]
- Unequal run counts appear as n and K per row, since a row with more runs has a narrower spread for that reason alone.
- A comparison across dates on shared infrastructure names what else may have changed: load from other tenants, a new engine build, a provider-side model update.

## Chart

Facet or mark by the differing condition before adding hues. A caption names the fields that differ.

See [sources](../sources.md).
