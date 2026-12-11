# Settings and Secrets

A program often needs values that are not part of its code: the address of a server, the name of a model, a password, an API key. They change from one computer to another while the code stays the same, and a secret must never be in the code, because code is shared, copied and committed to Git. Programs read them from **environment variables**, and during development usually from a file named `.env`.

## Environment Variables

Every running program, a **process**, has a set of named text values, its environment. A process receives a copy of the environment of the one that started it: a terminal passes its environment to the commands you run in it, and an editor to the programs it starts. A change a process makes affects only itself and the processes it starts afterwards, never the one that started it.

Setting a variable for one terminal, and reading it back:

```bash
# Linux and macOS (bash, zsh)
export LLM_MODEL=qwen3.5:2b
echo $LLM_MODEL
```

```powershell
# Windows (PowerShell)
$env:LLM_MODEL = "qwen3.5:2b"
$env:LLM_MODEL
```

The variable lasts until that terminal is closed, and only programs started from it see it. In bash, a variable can also be given to a single command: `LLM_MODEL=gemma3:1b python script.py`.

Python reads the environment through `os.environ`, a dictionary of texts:

```python
import os

model = os.environ.get("LLM_MODEL", "qwen3.5:2b")   # a default when it isn't set
api_key = os.environ["LLM_API_KEY"]                 # KeyError when it isn't set: for settings with no sensible default
timeout = int(os.environ.get("LLM_TIMEOUT_SECONDS", "120"))   # every value is a text: convert it
```

A Jupyter kernel is a process too: it receives the environment of the editor that started it, as it was when the editor started. A variable exported later in a terminal doesn't reach it, and neither does restarting the kernel. That is one reason why a file of settings is more convenient during development.

## `.env` Files

A `.env` file holds one setting per line, and lines that start with `#` are comments:

```text
# The model the notebooks call
LLM_MODEL=qwen3.5:2b
LLM_API_KEY=your-key
```

The library `python-dotenv` copies these settings into `os.environ`, so that the rest of the program reads them as environment variables:

```python
from dotenv import find_dotenv, load_dotenv

load_dotenv()
find_dotenv() or "no .env found"
```

`load_dotenv()` looks for a file named exactly `.env`: in a script, in the script's folder and then in each folder above it; in a notebook, the same from the kernel's working folder, which editors set to the notebook's own. `find_dotenv()` returns the path of the file it finds, and an empty text if there is none. A file that isn't read is usually misnamed (`env`, or `.env.txt` on a Windows that hides file extensions) or in another folder.

Two behaviours explain most surprises:

- **The environment wins.** `load_dotenv()` doesn't change a variable that is already set. A variable exported in the terminal, or set by an earlier `load_dotenv()` in the same process, hides the value written in the file.
- **A change to `.env` needs a restart.** In a notebook, running `load_dotenv()` again doesn't replace the values that the first run set: restart the kernel, so that the new process reads the file from scratch.

## Keeping Secrets out of Git

`.env` is listed in the repository's `.gitignore`, so that Git never records it. What the repository records instead is an example, often `.env.example`, with every setting the program reads, a comment on each, and placeholders instead of secrets. Whoever clones the repository copies it to `.env` and fills it in.

A key that reaches a commit, even for a minute, is no longer secret: revoke it at the provider and create a new one. Deleting it in a later commit isn't enough, because the history keeps it, and so does every clone and fork.

## In Larger Programs

A program with many settings reads them in one place, checks them and converts them when it starts, so that a missing or wrong value stops it at once with a clear message, instead of failing later in the middle of a task. The library `pydantic-settings` does it with a class whose fields are the settings: it reads each one from an environment variable or from `.env`, and validates and converts it as Pydantic does with any model:

```python
from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="LLM_", env_file=".env", extra="ignore")

    base_url: str = "http://localhost:11434/v1"
    model: str = "qwen3.5:2b"
    api_key: SecretStr
    timeout_seconds: float = Field(default=120, gt=0)


settings = Settings()
```

- Each field is read from the variable named after it with the prefix, in capitals or not: `model` from `LLM_MODEL`, `api_key` from `LLM_API_KEY`. The prefix keeps the program's variables apart from those of other programs in the same environment.
- A field with a default is optional. One without, `api_key` here, is required: when it isn't set, `Settings()` raises a `ValidationError` that names it.
- Every value arrives as text and is converted to the field's type: `LLM_TIMEOUT_SECONDS=30` becomes the number 30.0, while `LLM_TIMEOUT_SECONDS=soon`, or `0`, which `gt=0` rejects, stops the program at `Settings()`, with a message that names the setting and the value.
- `SecretStr` keeps the key out of what is printed or logged: printing it, or the whole `settings`, shows `**********`, and `settings.api_key.get_secret_value()` returns the text, where the client needs it.
- The order is the one of `load_dotenv`: an environment variable wins over `.env`, and `.env` over the default. Values passed to the class, as in `Settings(model="gemma3:1b")`, win over all of them, which is how a test sets the values it needs. `extra="ignore"` lets `.env` hold settings that other parts of the program read.
- `env_file=".env"` is relative to the folder the program runs from. A program that can be started from anywhere anchors it to its own folder, with `Path(__file__).parent / ".env"`.

The rest of the program receives `settings`, or the objects built from it, and never reads the environment itself: a change of model, of server or of key is a change of settings, not of code. The worked example [ai-chat-guardrails](https://github.com/avidaldo/ai-chat-guardrails) reads its settings this way, in `chatbot/config.py`.

Containers and hosting platforms hand settings to a program the same way, as environment variables: `docker run --env-file .env image` passes the settings of a `.env` file to a container, and a platform's page of secrets passes each one as a variable. A program that reads its settings from the environment runs unchanged on a laptop, in a container and on a server.

## References

- [python-dotenv](https://github.com/theskumar/python-dotenv)
- [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/), and [secret types](https://docs.pydantic.dev/latest/api/types/#pydantic.types.SecretStr)
- *The Twelve-Factor App*: [store config in the environment](https://12factor.net/config)
