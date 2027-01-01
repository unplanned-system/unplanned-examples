"""Score a model on worlds with Inspect AI, with an agent and a tool of your own choice.

    python evaluate.py <provider/model> <world> [<world> ...]
"""

from __future__ import annotations

import sys

from inspect_ai import eval as evaluate
from inspect_ai.agent import react
from inspect_ai.tool import bash
from unplanned.adapters.inspect import worlds

EPOCHS = 1  # runs of each world. Agents differ from one try to the next, so use 5 for a score


def main(model: str, codes: list[str]) -> int:
    task = worlds(codes, solver=react(tools=[bash()]), agent="inspect-example", agent_version="1")
    log = evaluate(task, model=model, epochs=EPOCHS)[0]
    print("status:", log.status)
    for sample in log.samples or []:
        score = (sample.scores or {}).get("verdict")
        if score is None:
            print(sample.id, "error:", sample.error.message if sample.error else "no score")
            continue
        details = (score.metadata or {})["unplanned"]
        print(sample.id, score.value, details["scores"], "run", details["run"])
    return 0 if log.status == "success" else 1


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2:]))
