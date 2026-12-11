"""A stand-in for the model made of keyword rules: it reads a ticket with no language model at all.

It answers instantly, always the same way, and always with valid fields, so that the code that builds its model
with make_model("rules") (run_reader.py, the tests) can run with no model; cells that call the server directly
still need one. It is also a baseline: a language model has to read tickets better than these few lines to be worth
its cost.
"""

import json
import re

from helpdesk.llm import FunctionModel
from helpdesk.generate_tickets import FABRIC_ITEMS, GARMENTS, ITEMS, WEARABLES

# Taken from the words of the category definitions (helpdesk.tickets.CATEGORIES), as someone would write them
# before reading any ticket. Checked in this order: the first category with a keyword in the ticket wins.
CATEGORY_KEYWORDS = [
    ("returns", ["send back", "return", "exchange", "don't fit", "damaged", "faulty", "wrong", "repair", "warranty"]),
    ("billing", ["pay", "charge", "invoice", "discount", "code", "gift card", "refund"]),
    ("account", ["log in", "login", "password", "email address", "marketing", "delete", "account", "personal data"]),
    ("shipping", ["where is", "delivery", "delivered", "tracking", "late", "lost", "parcel", "cancel", "ship"]),
    ("product", ["size", "material", "how to use", "care", "clean", "stock"]),
]
ORDER_NUMBER = re.compile(r"(?<!\d)\d{5}(?!\d)")
PRODUCTS = sorted(set(WEARABLES + GARMENTS + FABRIC_ITEMS + ITEMS), key=len, reverse=True)


def ticket_text(messages: list[dict]) -> str:
    return messages[-1]["content"].removeprefix("<ticket>\n").removesuffix("\n</ticket>")


def rules_category(text: str) -> str:
    lowered = text.lower()
    for category, keywords in CATEGORY_KEYWORDS:
        if any(keyword in lowered for keyword in keywords):
            return category
    return "other"


def rules_request(text: str) -> str:
    """The first question in the ticket, or its first sentence; the rules can't summarise or translate."""
    sentences = re.findall(r"[^.!?\n]+[.!?]?", text)
    questions = [sentence.strip() for sentence in sentences if sentence.strip().endswith("?")]
    request = questions[0] if questions else max(sentences, key=len, default=text).strip()
    return request[:150] if len(request) >= 3 else "No request"


def rules_reply(messages: list[dict]) -> str:
    text = ticket_text(messages)
    number = ORDER_NUMBER.search(text)
    fields = {
        "category": rules_category(text),
        "order_number": f"ORD-{number.group()}" if number else None,
        "products": [product for product in PRODUCTS if product.lower() in text.lower()][:5],
        "request": rules_request(text),
    }
    return json.dumps(fields)


def rules_model() -> FunctionModel:
    return FunctionModel(rules_reply, name="keyword-rules")
