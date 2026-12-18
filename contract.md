# The call's contract (part 3)

What `get_score`'s call to the endpoint promises. Fill each part in your own words, but write the field names exactly as `given/signature.json` lists them (the same file as Tuesday's). That file also says which fields are required.

## Fields in

`get_score` sends one return as `dataframe_split` (columns and one row of data), with the header `Authorization: Bearer <token from the secret>`, and waits at most 30 seconds (`TIMEOUT_SECONDS`). The twelve fields, in this order, are all numbers (double) and **all twelve are required**:

1. `filing_status` (required)
2. `wages_amt` (required)
3. `taxable_interest_amt` (required)
4. `other_income_amt` (required)
5. `total_income` (required)
6. `agi_amt` (required)
7. `deduction_amt` (required)
8. `deduction_missing` (required)
9. `total_tax_amt` (required)
10. `withholding_amt` (required)
11. `tax_to_agi` (required)
12. `deduction_to_agi` (required)

## Back on success

Status code `200`. The response body is JSON, and the score is the first value under `predictions` (`r.json()["predictions"][0]`): `yes` or `no`. The score is a relative risk indicator for training, never a finding about a taxpayer.

## Back on failure

`get_score` returns `no score now` and never hangs or shows a made-up score:

- **Refused:** status `401` or `403` (a missing or wrong token).
- **Bad request:** status `400` (for example, a required field left out).
- **No answer in time:** no status code; no response arrived within 30 seconds, so `requests` raised a timeout.
