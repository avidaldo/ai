"""The support inbox of a small online shop that sells outdoor gear: 60 synthetic tickets, with labels.

The tickets are in tickets.jsonl, one JSON object per line. They are invented: generate_tickets.py wrote them
from hand-written templates, with greetings, sign-offs, lowercase text and the odd typo added.

Every ticket has three labels, written as a person labelling the inbox would write them:

- category: one of CATEGORIES, following BORDERLINE_RULES;
- order_number: the order the ticket mentions, as ORD- and five digits, or None;
- articles: the help-centre articles (helpdesk/articles/) that answer it; empty when none does.

Like any labelled data, the labels contain mistakes: a few tickets carry a category that the definitions
don't support. planted_label_errors() says which, once you have looked for them yourself.
"""

import json
from pathlib import Path

import pandas as pd

HELPDESK_DIR = Path(__file__).resolve().parent
TICKETS_PATH = HELPDESK_DIR / "tickets.jsonl"
PLANTED_LABEL_ERRORS_PATH = HELPDESK_DIR / "planted_label_errors.jsonl"

CATEGORIES = {
    "shipping": "where an order is, delivery times, tracking, late, lost or misdelivered parcels, "
                "and changing or cancelling an order before it ships",
    "returns": "sending back or exchanging an item the customer has received, including items that don't fit "
               "or arrived damaged, faulty or wrong, and repairs under warranty",
    "billing": "payments, charges, invoices, discount codes, gift cards, and refunds that have not arrived",
    "product": "questions about a product when nothing is wrong with an order: which size to choose, materials, "
               "how to use or care for it, stock",
    "account": "logging in, passwords, the email address of the account, marketing emails, "
               "and deleting the account or personal data",
    "other": "anything else: compliments, job applications, offers from other companies, spam, "
             "or messages with no clear request",
}

BORDERLINE_RULES = [
    "A refund that has not arrived for an item already sent back is billing, not returns.",
    "An item that arrived damaged, faulty or wrong is returns, even if the customer asks for their money back.",
    "When a ticket contains several requests, the category is the one of the first request.",
]


def _read_jsonl(path: Path) -> pd.DataFrame:
    return pd.DataFrame([json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()])


def load_tickets() -> pd.DataFrame:
    """One row per ticket: id, text, and the three labels (category, order_number, articles)."""
    return _read_jsonl(TICKETS_PATH)


def planted_label_errors() -> pd.DataFrame:
    """The tickets whose category label contradicts the definitions: id, label and correct_category."""
    return _read_jsonl(PLANTED_LABEL_ERRORS_PATH)
