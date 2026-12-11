"""Talking to a language model: any server that speaks the chat-completions protocol, or a stand-in.

Ollama, llama.cpp's server, LM Studio and vLLM serve self-hosted models with this protocol, and many providers
offer it too, so one client covers both. make_model chooses the model in one place, from plain
arguments; a program that reads them from its environment does it as the setup note Settings and secrets shows.
"""

import time
from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol

import openai


class ModelUnavailable(Exception):
    """The model did not answer: the server is down, too slow, overloaded or out of quota."""


@dataclass
class ChatReply:
    content: str
    finish_reason: str
    input_tokens: int
    output_tokens: int
    seconds: float
    model: str


class ChatModel(Protocol):
    """What the rest of the code needs from a model: messages in, a reply out."""

    name: str

    def complete(self, messages: list[dict], schema: dict | None = None, max_tokens: int = 300) -> ChatReply: ...


class OpenAICompatibleModel:
    """A model behind a chat-completions endpoint, self-hosted or at a provider."""

    def __init__(self, base_url: str, model: str, api_key: str = "not-needed", reasoning_effort: str | None = None,
                 temperature: float | None = 0, timeout_seconds: float = 120):
        self.name = model
        self.reasoning_effort = reasoning_effort
        self.temperature = temperature
        self.client = openai.OpenAI(base_url=base_url, api_key=api_key, timeout=timeout_seconds)

    def complete(self, messages: list[dict], schema: dict | None = None, max_tokens: int = 300) -> ChatReply:
        options: dict = {"max_tokens": max_tokens}
        # Each setting is sent only when it has a value, so that the server's default applies otherwise.
        if self.temperature is not None:
            options["temperature"] = self.temperature
        if self.reasoning_effort:
            options["reasoning_effort"] = self.reasoning_effort
        if schema is not None:
            options["response_format"] = {
                "type": "json_schema", "json_schema": {"name": "answer", "schema": schema, "strict": True},
            }
        start = time.perf_counter()
        try:
            response = self.client.chat.completions.create(model=self.name, messages=messages, **options)
        except (openai.APIConnectionError, openai.RateLimitError, openai.InternalServerError) as error:
            # The client has already retried these twice. A wrong model name or a wrong key raises other errors,
            # which are not outages: they are bugs to fix, so they are not caught here.
            raise ModelUnavailable(f"{type(error).__name__}: {error}") from error
        choice = response.choices[0]
        return ChatReply(
            content=choice.message.content or "",
            finish_reason=choice.finish_reason,
            input_tokens=response.usage.prompt_tokens if response.usage else 0,
            output_tokens=response.usage.completion_tokens if response.usage else 0,
            seconds=time.perf_counter() - start,
            model=response.model,
        )


class ScriptedModel:
    """A stand-in for a model in tests: it returns prepared replies in order, and remembers what it was sent.

    A reply that is an exception is raised instead of returned, to imitate a model that doesn't answer.
    """

    def __init__(self, replies: list[str | Exception], name: str = "scripted"):
        self.name = name
        self.replies = list(replies)
        self.calls: list[list[dict]] = []

    def complete(self, messages: list[dict], schema: dict | None = None, max_tokens: int = 300) -> ChatReply:
        self.calls.append(messages)
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return ChatReply(content=reply, finish_reason="stop", input_tokens=0, output_tokens=0, seconds=0.0,
                         model=self.name)


class FunctionModel:
    """A stand-in whose reply is computed from the messages by a function: instant, free and repeatable."""

    def __init__(self, respond: Callable[[list[dict]], str], name: str):
        self.name = name
        self.respond = respond

    def complete(self, messages: list[dict], schema: dict | None = None, max_tokens: int = 300) -> ChatReply:
        start = time.perf_counter()
        content = self.respond(messages)
        return ChatReply(content=content, finish_reason="stop", input_tokens=0, output_tokens=0,
                         seconds=time.perf_counter() - start, model=self.name)


LOCAL_SERVER = "http://localhost:11434/v1"


def make_model(model: str = "qwen3.5:2b", base_url: str = LOCAL_SERVER, api_key: str = "not-needed",
               reasoning_effort: str | None = "none", temperature: float | None = 0,
               timeout_seconds: float = 120) -> ChatModel:
    """The model to use, chosen in one place.

    "rules" gives the keyword rules of helpdesk.rules, which need no model. Any other name is a model behind a
    chat-completions endpoint, by default Ollama on this computer, without thinking and at temperature 0. None for
    reasoning_effort or temperature sends nothing, so that the server's default for the model applies.
    """
    if model == "rules":
        from helpdesk.rules import rules_model
        return rules_model()
    return OpenAICompatibleModel(base_url, model, api_key, reasoning_effort, temperature, timeout_seconds)
