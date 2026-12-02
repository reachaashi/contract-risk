import json

from jsonschema import Draft202012Validator

from .llm import ROOT, chat_json
from .skills import Skill

RULES = ("Output a single JSON object only, no prose. Any text you quote from the contract must be copied "
         "character for character from the contract text provided. Never invent text.")


def schema(name: str) -> dict:
    return json.loads((ROOT / "schemas" / f"{name}.schema.json").read_text(encoding="utf-8"))


def ask(agent: str, skill: Skill, task: str, max_tokens: int = 8000) -> dict:
    system = (f"You are the {agent} agent in a contract risk workflow. Follow the skill instructions exactly.\n"
              f"{RULES}\n\n{skill.prompt()}")
    return chat_json(system, task, max_tokens=max_tokens)


def check(obj: dict, schema_name: str) -> list[str]:
    v = Draft202012Validator(schema(schema_name))
    return [f"{'/'.join(map(str, e.path)) or '(root)'}: {e.message}" for e in v.iter_errors(obj)]
