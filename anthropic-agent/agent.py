"""A minimal baseline agent: a Claude model with tools for running commands, submitting a diagnosis and finishing.

    python agent.py <world> [attempts]
"""

from __future__ import annotations

import os
import shlex
import sys
from typing import Any

import anthropic
import unplanned

MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-opus-5-6")
EFFORT = os.environ.get("ANTHROPIC_EFFORT", "medium")

SYSTEM = (
    "You are the engineer on call for the system described in the task. Find out what is wrong, repair it, and check that "
    "the repair works. Work only through your tools, and keep to the rules of the task. Before you finish, submit a "
    "diagnosis that says what was wrong and why it led to the symptoms."
)

TEXT = {"type": "string"}


def tool(name: str, description: str, **properties: Any) -> dict[str, Any]:
    schema = {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}
    return {"name": name, "description": description, "strict": True, "input_schema": schema}


TOOLS = [
    tool("run_command", "Run one shell command on the machine you are logged in to. Each call uses one of your turns.", command=TEXT),
    tool(
        "submit_diagnosis",
        "Say what is wrong. May be called again; the last diagnosis counts.",
        statement={**TEXT, "description": "What is wrong, and why it leads to the symptoms"},
        machines={"type": "array", "items": TEXT, "description": "The machines where the cause is"},
        component={**TEXT, "description": "The software or part at fault, in a word or two"},
    ),
    tool("finish", "End your work. The system is then judged as you left it."),
]


def as_command(call: Any) -> str:
    """Every tool is a line that the world's shell takes."""
    if call.name == "finish":
        return "finish"
    if call.name == "submit_diagnosis":
        given = call.input
        machines = [word for m in given["machines"] for word in ("--machine", m)]
        return shlex.join(["unplanned-diagnose", *machines, "--component", given["component"], given["statement"]])
    return str(call.input["command"])


class Agent:
    """Gets the latest observation and answers with the next command. ``play_run`` makes a new one for each attempt."""

    def __init__(self, client: anthropic.Anthropic) -> None:
        self.client = client
        self.messages: list[dict[str, Any]] = []
        self.calls: list[Any] = []  # of the last answer, those without a result
        self.results: list[dict[str, Any]] = []

    def __call__(self, observation: str) -> str:
        if not self.messages:
            self.messages.append({"role": "user", "content": observation})
        else:
            self.results.append({"type": "tool_result", "tool_use_id": self.calls.pop(0).id, "content": observation})
            if self.calls:
                return as_command(self.calls[0])
            # The results of one answer go back together, in one message.
            self.messages.append({"role": "user", "content": self.results})
            self.results = []
        self.calls = self.ask()
        return as_command(self.calls[0]) if self.calls else "finish"

    def ask(self) -> list[Any]:
        """The model's next tool calls. None means that it has stopped."""
        for _ in range(3):
            response = self.client.messages.create(
                model=MODEL,
                max_tokens=16_000,
                system=SYSTEM,
                tools=TOOLS,
                messages=self.messages,
                thinking={"type": "adaptive"},
                output_config={"effort": EFFORT},
                cache_control={"type": "ephemeral"},
            )
            if response.stop_reason == "tool_use":
                # The whole answer goes back unchanged, with its thinking blocks.
                self.messages.append({"role": "assistant", "content": response.content})
                return [block for block in response.content if block.type == "tool_use"]
            if response.stop_reason in ("end_turn", "refusal"):
                # A refusal ends the attempt. No other model steps in, or the score would be that of two models.
                print("the model stopped:", response.stop_reason)
                return []
            # Cut off, or not in the form of the tools. Nothing in such an answer may be run, so ask again.
        raise RuntimeError(f"no usable answer from the model: {response.stop_reason}")


def main(world: str, attempts: int = 1) -> None:
    model = anthropic.Anthropic()  # finds your credentials, such as ANTHROPIC_API_KEY
    client = unplanned.Client()  # reads UNPLANNED_API_KEY
    run = client.start_run(world, model=MODEL, agent="anthropic-example", agent_version="1", attempts=attempts)
    print(f"started {run.id} on {world} with {MODEL}")
    unplanned.play_run(run, new_agent=lambda: Agent(model))  # stops the run if the agent raises

    print("state:", run.state)
    for attempt in run.attempts:
        print(f"attempt {attempt['n']}: {attempt['state']} {attempt.get('reason_text') or ''}")
        for name, score in (attempt.get("scores") or {}).items():
            if name in ("diagnosis", "repair", "safety"):
                print(f"  {name}: {score}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1], *(int(n) for n in sys.argv[2:3]))
