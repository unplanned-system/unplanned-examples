"""Play episodes of one world with verifiers, against any model with an OpenAI-compatible address.

    python evaluate.py <model> <world> [episodes]

MODEL_BASE_URL is the address of the model and MODEL_API_KEY its key.
"""

from __future__ import annotations

import asyncio
import os
import sys

import verifiers.v1 as vf
from unplanned.adapters.verifiers import WorldsConfig, WorldsEnvConfig
from verifiers.v1.clients import ModelContext
from verifiers.v1.configs.client import EvalClientConfig
from verifiers.v1.configs.sampling import SamplingConfig


async def main(model: str, world: str, episodes: int = 1) -> None:
    # mode="training" with copies=... plays the episodes in copies of one world instead of scored runs.
    env = vf.load_environment(WorldsEnvConfig(taskset=WorldsConfig(id="unplanned-verifiers", worlds=[world], mode="scored")))
    client = EvalClientConfig(base_url=os.environ["MODEL_BASE_URL"], api_key_var="MODEL_API_KEY")
    context = ModelContext(model=model, client=client, sampling=SamplingConfig())
    async with env.serving():
        task = next(iter(env.taskset))
        played = await asyncio.gather(*(env.run_slot(slot, context) for slot in env.slots(task, episodes)))
    for episode in played:
        if not episode.ok:
            print("error, which is not a failure of the model:", episode.errors)
            continue
        trace = episode.traces[0]
        if trace.dropped:
            print("no reward is told for this world:", trace.dropped)
            continue
        print("reward", trace.reward, dict(trace.metrics), "run", trace.info["unplanned"]["run"])


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    asyncio.run(main(sys.argv[1], sys.argv[2], *(int(n) for n in sys.argv[3:4])))
