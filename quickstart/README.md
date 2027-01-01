# Quickstart

Starts one scored run, prints what an agent sees, runs two commands, submits a diagnosis, and reads the three scores.
The program only looks around, so the repair fails. That is the expected result.

```sh
export UNPLANNED_API_KEY=...
python quickstart.py            # the first world of the level skill
python quickstart.py T-EXAMPLE  # or one of your choice
```

| Step | Call |
|---|---|
| Choose a world | `client.worlds(level="skill")` |
| Start a run | `client.start_run(world, model=..., agent=...)` |
| Connect | `run.attach()` returns a session, and the clock starts |
| Read the task | `session.task` has the goal, the rules, the alert and the limits |
| Work | `session.command("...")`, one turn each |
| Say what is wrong | `session.diagnose("...")`, as often as you like; the last one counts |
| Finish | `session.done("...")`, and grading starts |
| Read the result | `run.wait()`, then `run.scores` |

Give an agent the session and never the API key. Grading can take many minutes, because the checks are made again after
a while to see whether the repair lasts.
