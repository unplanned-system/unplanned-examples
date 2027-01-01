"""The shape of a training loop where a slow command never holds up the other copies.

    python train_loop.py <world> [copies] [episodes]

``policy`` and ``learn`` stand for your own code.
"""

import sys

import unplanned


def policy(observations: list[str]) -> list[str]:
    """One command for each observation. Called with whichever copies are waiting."""
    return ["finish" for _ in observations]


def learn(episode: list[unplanned.StepResult]) -> None:
    """One whole episode, first observation to reward."""


def main(world: str, copies: int = 64, episodes: int = 1000) -> None:
    with unplanned.make(world, copies, autoreset="disabled", target=episodes) as env:
        running: dict[int, list[unplanned.StepResult]] = {}
        started = finished = 0
        # Every episode that is started is waited for. Stopping at the first 1000 to finish would
        # favour short episodes.
        for copy in range(min(copies, episodes)):
            env.send({copy: None})
            started += 1
        while finished < episodes:
            ready = env.recv()
            act_on = []
            for r in ready:
                if r.info.get("infra_error"):
                    running.pop(r.copy, None)  # not the policy's doing: play it again
                    env.send({r.copy: None})
                    continue
                running.setdefault(r.copy, []).append(r)
                if not (r.terminated or r.truncated):
                    act_on.append(r)
                    continue
                learn(running.pop(r.copy))
                finished += 1
                if started < episodes:
                    env.send({r.copy: None})
                    started += 1
            env.send(dict(zip([r.copy for r in act_on], policy([r.obs for r in act_on]), strict=True)))
        print(env.stats())


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1], *(int(n) for n in sys.argv[2:4]))
