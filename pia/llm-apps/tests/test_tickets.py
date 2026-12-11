import re

import pandas as pd

from helpdesk.articles import load_articles
from helpdesk.generate_tickets import generate_tickets
from helpdesk.tickets import CATEGORIES, load_tickets, planted_label_errors


def test_the_generator_still_writes_the_saved_tickets():
    generated = generate_tickets()
    tickets = pd.DataFrame([{key: value for key, value in ticket.items() if key != "true_category"}
                            for ticket in generated])
    errors = [(ticket["id"], ticket["category"], ticket["true_category"])
              for ticket in generated if ticket["category"] != ticket["true_category"]]

    assert load_tickets().equals(tickets)
    assert list(planted_label_errors().itertuples(index=False, name=None)) == errors


def test_every_label_is_well_formed():
    tickets = load_tickets()
    article_ids = set(load_articles()["id"])

    assert len(tickets) == 60 and tickets["id"].is_unique
    assert set(tickets["category"]) <= set(CATEGORIES)
    assert all(re.fullmatch(r"ORD-\d{5}", number) for number in tickets["order_number"].dropna())
    assert all(set(articles) <= article_ids for articles in tickets["articles"])


def test_every_order_number_label_appears_in_its_ticket():
    tickets = load_tickets().dropna(subset=["order_number"])

    for text, number in zip(tickets["text"], tickets["order_number"]):
        assert number.removeprefix("ORD-") in text


def test_the_planted_label_errors_are_wrong_labels():
    errors = planted_label_errors()
    tickets = load_tickets().set_index("id")

    assert len(errors) == 4
    assert set(errors["correct_category"]) <= set(CATEGORIES)
    assert (errors["label"] != errors["correct_category"]).all()
    assert (tickets.loc[errors["id"], "category"].to_numpy() == errors["label"].to_numpy()).all()
