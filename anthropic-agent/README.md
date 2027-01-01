# A baseline agent with the Anthropic Messages API

About a hundred lines: a model, three tools, and a loop. Use it as a baseline to compare your own agent with, or as a
starting point.

```sh
pip install -r requirements.txt
export UNPLANNED_API_KEY=...
export ANTHROPIC_API_KEY=...
python agent.py T-EXAMPLE 3     # three attempts
```

| Variable | |
|---|---|
| `UNPLANNED_API_KEY` | Required |
| `ANTHROPIC_API_KEY` | Or any other credential that the Anthropic SDK finds |
| `ANTHROPIC_MODEL` | The model. Default `claude-opus-5-6` |
| `ANTHROPIC_EFFORT` | How much the model thinks: `low`, `medium`, `high`, `xhigh` or `max`. Default `medium` |

## How it works

| Tool | In the world |
|---|---|
| `run_command` | One shell command, one turn |
| `submit_diagnosis` | The command `unplanned-diagnose`, which uses no turn |
| `finish` | Ends the attempt, and grading starts |

- `unplanned.play_run` connects a new `Agent` to every attempt, also to one that replaces an attempt that could not be
  judged, and stops the run if the agent raises an error.
- The conversation only grows: each answer of the model goes back unchanged, and the results of its calls follow in one
  message. The request caches it.
- An answer that was cut off, or that does not fit the tools, is never carried out. The model is asked again, at most
  three times.
- If the model declines, the attempt ends and is judged as it stands.

The example does not count what the model costs. To have the run's own cost limit apply, return
`unplanned.Reply(command, cost_usd)` from `Agent.__call__`.

Model names, scores and costs belong together: when you compare two agents, give both the same worlds, limits and number
of attempts.
