# """Tests of get_score and its contract (part 3).
# 
# These tests never call the real endpoint. `answer` below makes a stand-in response, so each test
# decides exactly what the endpoint "says". The first test is written for you; write the other four
# the same way. Cell 9 runs every function whose name starts with test_.
# 
# How a test works: inside the `with` block, mock.patch.object(requests, "post", ...) swaps the real call for a
# stand-in, so get_score gets the answer you choose. answer(401) is a response with status 401. Each test is
# setup_module(), one `with` line, and one `assert` indented under it. Line `with` up under setup_module();
# IndentationError means a line is too far in or out.
# """
from unittest import mock

import requests

import scoring

FIELDS = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income", "agi_amt",
          "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt", "tax_to_agi", "deduction_to_agi"]
ONE_RETURN = [2, 33840, 1470, 22860, 58170, 56430, 25900, 0, 3969, 4230, 0.0703, 0.459]  # made up

def answer(status, body=None):
    r = mock.Mock(status_code=status)
    r.json.return_value = body if body is not None else {}
    return r

def setup_module(module=None):
    scoring.ENDPOINT_URL = "https://example.invalid/serving-endpoints/stand-in/invocations"
    scoring.token = "stand-in-token"
    scoring.COLUMNS = list(FIELDS)

def test_a_score_comes_back():
    setup_module()
    with mock.patch.object(requests, "post", return_value=answer(200, {"predictions": ["yes"]})):
        assert scoring.get_score(ONE_RETURN) == "yes"

def test_a_refused_call_gives_no_score_now():
    setup_module()
    with mock.patch.object(requests, "post", return_value=answer(401)):
        assert scoring.get_score(ONE_RETURN) == scoring.NO_SCORE

def test_a_bad_request_gives_no_score_now():
    setup_module()
    with mock.patch.object(requests, "post", return_value=answer(400)):
        assert scoring.get_score(ONE_RETURN) == scoring.NO_SCORE

def test_no_answer_in_time_gives_no_score_now():
    setup_module()
    with mock.patch.object(requests, "post", side_effect=requests.exceptions.Timeout):
        assert scoring.get_score(ONE_RETURN) == scoring.NO_SCORE

def test_the_call_keeps_its_contract():
    """Yours: check what get_score SENDS, as contract.md says.
    1) Capture the call: with mock.patch.object(requests, "post", return_value=answer(200, {"predictions": ["no"]}))
       as post:, and call get_score(ONE_RETURN) under it.
    2) After the `with`, post.call_args.kwargs holds what get_score passed to requests.post: its "json", "timeout"
       and "headers".
    3) Assert three things: the columns inside json's "dataframe_split" equal FIELDS; a timeout is set (any value);
       headers' "Authorization" starts with "Bearer "."""
    setup_module()
    with mock.patch.object(requests, "post", return_value=answer(200, {"predictions": ["no"]})) as post:
        scoring.get_score(ONE_RETURN)
    kw = post.call_args.kwargs
    assert kw["json"]["dataframe_split"]["columns"] == FIELDS
    assert kw["timeout"]
    assert kw["headers"]["Authorization"].startswith("Bearer ")
