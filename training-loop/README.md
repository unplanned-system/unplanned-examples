# A training loop

The shape of a loop in which a slow command in one copy never holds up the others. `policy` and `learn` stand for your
own code: as it is, the policy gives up at once and every reward is 0.

```sh
export UNPLANNED_API_KEY=...
python train_loop.py T-EXAMPLE 8 100    # 8 copies, 100 episodes
```

Without numbers it uses 64 copies and 1,000 episodes. Building the world takes minutes; a copy is then reset in seconds.

- `unplanned.make` builds one world and copies it. `env.send` hands a command to any copy and `env.recv` returns
  whichever copies have answered.
- Every episode that is started is waited for. Stopping at the first ones to finish would favour short episodes.
- An episode with `infra_error` failed on the platform's side. It is left out and played again.
- An episode that reaches a limit is graded too, so its reward is final. Do not bootstrap a value on `truncated`.
- Keep rewards and `info` out of what the policy reads. A policy that sees them can find the cause by trying things.

Training works on worlds whose `training` is true in `client.worlds()`.
