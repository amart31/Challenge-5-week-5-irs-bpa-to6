# Is the endpoint answering? (part 4)

Read these from **Serving > trainer-case-selection > Metrics**, with the time range set to cover your burst (cell 11 prints when it started and ended, in UTC: right after the burst, **Last 30 mins** covers it). Hover over a point to read its value. `calls.json`, written by cell 11, keeps your twenty calls and what came back.

The endpoint is shared and its charts may not show your broken calls: `calls.json` is the record of your own failures.

| Number | Value | Unit |
|---|---|---|
| Request rate (chart: Response rate) |0.017| per second |
| Error rate (chart: Response error rates; add the 4XX and 5XX lines) |0.017| per second |
| Latency P50 (chart: Latency, p50) |47| ms |
| Latency P99 (chart: Latency, p99) |69| ms |

Failures I caused on purpose: <!-- how many of your twenty calls were broken, and which -->
 3 of 20. Call 4 (wrong token, 401), call 11 (required field agi_amt left out, 400) and call 17 (timeout far too short, no answer in time) each returned "no score now".

Share of my unbroken calls that failed: 0%

Is the endpoint answering as it should, against the limits in README.md? Write yes or no after "Verdict:".

Verdict:Yes

Why: <!-- one or two sentences: which numbers decide it, and why your own broken calls don't count against the endpoint -->
none of my 17 unbroken calls failed (limit 15%), and P99 latency was 69 ms, well under 30,000 ms. The 3 failures were calls I broke on purpose, so they don't count against the endpoint.