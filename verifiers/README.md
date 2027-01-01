# verifiers

Plays worlds as a [verifiers](https://github.com/PrimeIntellect-ai/verifiers) environment. Each answer of the model is
one shell command, and each output is the next turn of the user.

```sh
pip install "unplanned[verifiers] @ git+https://github.com/unplanned-system/unplanned-python@v0.1.0"
export UNPLANNED_API_KEY=...
export MODEL_BASE_URL=https://models.example.com/v1 MODEL_API_KEY=...
python evaluate.py your-model T-EXAMPLE 3
```

The same from the command line:

```sh
vf-run unplanned-verifiers --env.taskset.worlds '["T-EXAMPLE"]' --env.taskset.mode scored \
  -m your-model --client.base-url "$MODEL_BASE_URL" --client.api-key-var MODEL_API_KEY
```

- `mode="scored"` makes one run for each episode. `mode="training"` plays in copies of one world: set `copies` to the
  number of episodes at once.
- The reward is the verdict of Unplanned's grader, or in training the sum of the episode's rewards.
- An episode of a world that does not report single results is dropped with the reason `unplanned_not_told`.
- The model answers in text. Harnesses that bring a shell of their own are refused, since they would not work in the
  world.

Needs Python 3.11 or newer.
