import json

import pandas as pd

from helpdesk.evaluation import run_reader, save_run, summarise
from helpdesk.llm import ScriptedModel


def test_missing_order_numbers_count_as_right_when_both_are_missing():
    tickets = pd.DataFrame({"id": ["T1", "T2"], "text": ["Where is order 12345?", "Hello"],
                            "category": ["shipping", "other"], "order_number": ["ORD-12345", None],
                            "articles": [[], []]})
    replies = [
        json.dumps({"category": "shipping", "order_number": "ORD-12345", "products": [], "request": "Find the order"}),
        json.dumps({"category": "shipping", "order_number": None, "products": [], "request": "Say hello"}),
    ]

    numbers = summarise(run_reader(ScriptedModel(replies), tickets), tickets)

    assert numbers["order number accuracy"] == 1.0
    assert numbers["category accuracy"] == 0.5


def test_a_ticket_without_an_answer_is_never_right():
    tickets = pd.DataFrame({"id": ["T1"], "text": ["Hello"], "category": ["other"], "order_number": [None],
                            "articles": [[]]})

    numbers = summarise(run_reader(ScriptedModel(["not JSON", "still not JSON"]), tickets), tickets)

    assert numbers["needs review"] == 1
    assert numbers["order number accuracy"] == 0.0
    assert numbers["category accuracy"] == 0.0


def test_unsafe_characters_leave_the_file_name(tmp_path, monkeypatch):
    monkeypatch.setattr("helpdesk.evaluation.RESULTS_DIR", tmp_path)
    tickets = pd.DataFrame({"id": ["T1"], "text": ["Hello"], "category": ["other"], "order_number": [None],
                            "articles": [[]]})
    reply = json.dumps({"category": "other", "order_number": None, "products": [], "request": "Say hello"})

    path = save_run(run_reader(ScriptedModel([reply]), tickets), "hf.co/user/model:Q4")

    assert path.parent == tmp_path and path.name.startswith("hf.co-user-model-Q4-")


def test_a_missing_value_is_saved_as_null(tmp_path, monkeypatch):
    # pandas turns a missing value into NaN only in a column that also holds text, so one ticket gets an answer.
    monkeypatch.setattr("helpdesk.evaluation.RESULTS_DIR", tmp_path)
    tickets = pd.DataFrame({"id": ["T1", "T2"], "text": ["Where is order 12345?", "Hello"],
                            "category": ["shipping", "other"], "order_number": ["ORD-12345", None],
                            "articles": [[], []]})
    answer = json.dumps({"category": "shipping", "order_number": "ORD-12345", "products": [], "request": "Find it"})

    path = save_run(run_reader(ScriptedModel([answer, "not JSON", "still not JSON"]), tickets), "rules")
    lines = path.read_text(encoding="utf-8").splitlines()
    unanswered = json.loads(lines[1], parse_constant=lambda name: name)

    assert unanswered["category"] is None and unanswered["order_number"] is None and unanswered["request"] is None
