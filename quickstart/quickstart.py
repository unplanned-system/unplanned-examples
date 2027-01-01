"""One scored run from start to finish: start it, see what the agent sees, run commands, submit, read the scores.

    python quickstart.py [world]
"""

from __future__ import annotations

import sys

import unplanned


def main(world: str | None = None) -> None:
    client = unplanned.Client()  # reads UNPLANNED_API_KEY
    if world is None:
        world = client.worlds(level="skill")[0]["id"]

    run = client.start_run(world, model="none", agent="quickstart", agent_version="1")
    print(f"started {run.id} on {world}")
    try:
        session = run.attach()  # waits until the machines run and the fault is in; the clock starts now

        # Everything an agent may know before it looks around.
        task = session.task
        print("goal:  ", task["goal"])
        for rule in task.get("rules") or []:
            print("rule:  ", rule)
        print("alert: ", task.get("alert"))
        print("limits:", task["limits"])

        # Each command is one turn. This one only looks, and repairs nothing.
        for command in ("uptime", "systemctl --failed --no-pager"):
            result = session.command(command)
            print(f"$ {command}\n{result.stdout}{result.stderr}[exit code {result.exit}, turn {result.turns}]")
            if result.ended:
                break

        if not session.ended:
            session.diagnose("I have only looked at the failed units and do not know the cause.", confidence=0.0)
            session.done("Looked around and changed nothing.")
    except BaseException:
        run.stop()  # so that no machines wait for an agent that is gone
        raise

    run.wait()
    print("state:", run.state)
    if run.scores is None:
        print("No scores are told for this run.")
        return
    for name in ("diagnosis", "repair", "safety"):
        print(f"{name}:", run.scores.get(name))


if __name__ == "__main__":
    main(*sys.argv[1:2])
