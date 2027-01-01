"""Play one episode through an OpenEnv server that holds a world. Start the server first:

    python -m unplanned.adapters.openenv --world T-EXAMPLE --copies 8

    python client.py <world> [server]
"""

from __future__ import annotations

import asyncio
import sys

from openenv import GenericEnvClient


def policy(observation: str) -> str:
    """Your policy: one shell command for each observation, and finish at the end."""
    return "finish" if "[turn 1," in observation else "systemctl --failed --no-pager"


async def main(world: str, server: str = "http://127.0.0.1:8000") -> None:
    async with GenericEnvClient(base_url=server, message_timeout_s=900) as env:
        result = await env.reset(world=world)
        while not result.done:
            print(result.observation["text"])
            result = await env.step({"command": policy(result.observation["text"])})
        state = await env.state()
        print("passed:", state["passed"], "reward:", state["reward"], "ended by:", state["ended_by"])


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    asyncio.run(main(*sys.argv[1:3]))
