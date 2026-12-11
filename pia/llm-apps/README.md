# Building with Language Models

How to use a language model from your own programs: calling it on your computer or through an API, what a call costs, what limits it and which settings change its answer, what a model needs to run on your own hardware, writing its instructions, getting answers your code can check, testing without a model, measuring whether it works, and finding the text it needs. The running example is the support inbox of a small online shop that sells outdoor gear, whose invented tickets and help centre are in `helpdesk/`.

## Path

### Using a model

| # | Tier | Item | Content |
| --- | --- | --- | --- |
| 1 | ★ core | [Calling a language model](calling_a_model.ipynb) | A model behind an API: server and client; a provider's model, its API key and Google's own library; a server on your computer, Ollama, and why, with its own library; OpenAI's own client and its Responses API; chat completions, the request that many servers accept, by hand and with the `openai` package; which way to use; the errors a call can raise |
| 2 | ★ core | [Tokens, time and cost](tokens_and_cost.ipynb) | Tokens and tokenizers; the tokens of a call; prompt caching; the time of an answer; the cost of a call; choosing a model; counting tokens before a call |
| 3 | ★ core | [Conversations and the context window](conversations_and_context.ipynb) | Roles; no memory between calls; how a conversation grows; the context window, and what the server does when a chat outgrows it; why a long context isn't free |
| | deep dive | [When the server keeps the conversation](complementary/conversations_on_the_server.ipynb) | Google's Interactions API and OpenAI's Responses API, which can keep a conversation on the provider's servers; why the model still reads, and the provider still charges, all of it; what the server stores, deleting it, and `store=False`; Ollama's partial Responses API, which ignores a stored conversation without an error; who should keep the conversation |
| 4 | ★ core | [Settings of the answer](answer_settings.ipynb) | Temperature; the length of the answer; thinking |
| 5 | standard | [Running open-weight models](running_open_weight_models.ipynb) | What a downloaded model is: parameters, quantisation, licence; the memory of the weights and of the context; graphics card or processor; other local servers; where to run a model, and when running it yourself pays off |

### A component that uses a model: the ticket reader

| # | Tier | Item | Content |
| --- | --- | --- | --- |
| 6 | ★ core | [Writing prompts](writing_prompts.ipynb) | Saying what you want; definitions and borderline rules in the system message; delimiters against prompt injection; examples in the prompt; prompts as code; trying prompts on other examples than the ones you measure with |
| 7 | ★ core | [Structured output](structured_output.ipynb) | A Pydantic model as the contract; JSON and JSON Schema; JSON asked for in the prompt against a schema the server enforces; what a schema guarantees and what it doesn't |
| 8 | ★ core | [Checking the model's answer](checking_the_answer.ipynb) | The `parse` helper; validating every answer and asking again with the error; what happens when an answer stays wrong or the model doesn't answer |
| 9 | ★ core | [Testing without a model](testing_without_a_model.ipynb) | The model behind an interface; dependency injection; a stand-in for the model; tests with pytest; choosing the model in one place |
| 10 | ★ core | [Measuring an LLM component](measuring_an_llm_component.ipynb) | Saved runs on labelled tickets; invalid output, accuracy and the confusion matrix; reading the disagreements and finding wrong labels; how far 60 examples can be trusted |
| 11 | ★ core | [Comparing runs](comparing_runs.ipynb) | Time and tokens per ticket; a baseline of keyword rules; thinking, measured; every run in one table |
| | ★ core | [Settings and secrets](../setup/settings_and_secrets.md), a setup note | Environment variables, `.env` files, keys out of Git, typed settings: how a program chooses its model without editing its code |
| | ★ core | [A chatbot with guardrails, on a local or a remote model](https://github.com/avidaldo/ai-chat-guardrails), a worked example: levels 0–2 | Usage limits, input and output guards and a model as a judge around a chat model, each a layer you can switch on and off, with tests that need no model |
| | deep dive | [The same worked example](https://github.com/avidaldo/ai-chat-guardrails): level 3 | A semantic guard, which finds blocked requests by meaning, with embeddings and a vector database |

### Finding the right text

| # | Tier | Item | Content |
| --- | --- | --- | --- |
| 12 | ★ core | [Finding the right text: keyword search](keyword_search.ipynb) | Why a model needs your documents; BM25 by intuition, with the `bm25s` library; the hit rate at k; where keyword search fails; stop words; why a high score is not an answer; the reader and the search together |
| | project | [Regulations assistant](https://github.com/avidaldo/fp-regulations-assistant), the project of PIA: steps 1–4 | Its reader on students' messages, after asking the model alone; prompt injection, on the attempts its inbox contains; keyword search over the norms; and the reader measured on labelled messages. Its steps and their weeks are in its [work plan](https://github.com/avidaldo/fp-regulations-assistant/blob/main/WORK_PLAN.md) |

## References

- Ollama: [the OpenAI-compatible API](https://docs.ollama.com/api/openai-compatibility), [structured outputs](https://docs.ollama.com/capabilities/structured-outputs) and [its Python library](https://github.com/ollama/ollama-python)
- [The `openai` Python library](https://github.com/openai/openai-python)
- Gemini: [its OpenAI-compatible endpoint](https://aistudio.google.com/docs/openai), [the Interactions API](https://aistudio.google.com/docs/interactions-overview) and [the Google Gen AI SDK for Python](https://github.com/googleapis/python-genai)
- Pydantic: [models](https://docs.pydantic.dev/latest/concepts/models/) and [JSON Schema](https://docs.pydantic.dev/latest/concepts/json_schema/)
- [Understanding JSON Schema](https://json-schema.org/understanding-json-schema)
- [bm25s](https://github.com/xhluca/bm25s)
