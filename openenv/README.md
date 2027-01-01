# OpenEnv

Training through [OpenEnv](https://github.com/openenv/OpenEnv). A small server beside your trainer holds the API key
and the copies of the world. The trainer connects to it with any OpenEnv client.

```sh
pip install "unplanned[openenv] @ git+https://github.com/unplanned-system/unplanned-python@v0.1.0"
export UNPLANNED_API_KEY=...
python -m unplanned.adapters.openenv --world T-EXAMPLE --copies 8     # builds the world, then listens on port 8000
```

In another terminal:

```sh
python client.py T-EXAMPLE
```

- A session has one copy at a time, and the server allows as many sessions as it has copies.
- An action is a `command`, or a `tool` with `arguments`. The command `finish` ends the episode.
- An observation has only what the agent may see: the text, and the turns and time that are left. The verdict and the
  parts of the reward are in the state. Keep the state out of the model's context.
- Whoever can reach the server can use the worlds of your key. It listens on this computer only, unless you give `--host`.
- Stop it with Ctrl-C, and it closes its worlds.
