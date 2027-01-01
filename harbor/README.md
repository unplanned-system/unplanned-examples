# Harbor

Runs a world as a [Harbor](https://github.com/harbor-framework/harbor) task. Unplanned supplies a task folder for each
world that your organisation may hold. The folder has the task's text and limits. The machines stay on Unplanned's hosts,
and no container starts on yours.

```sh
pip install "unplanned[harbor] @ git+https://github.com/unplanned-system/unplanned-python@v0.1.0"
export UNPLANNED_API_KEY=...

PYTHONPATH=. harbor run -p tasks/T-EXAMPLE -a agent:LookingAgent \
  --env unplanned.adapters.harbor:UnplannedEnvironment \
  --verifier unplanned.adapters.harbor:UnplannedVerifier
```

To let a model work without an agent of your own, use the one in the package:

```sh
harbor run -p tasks/T-EXAMPLE -a unplanned.adapters.harbor:ShellAgent -m openai/your-model \
  --env unplanned.adapters.harbor:UnplannedEnvironment \
  --verifier unplanned.adapters.harbor:UnplannedVerifier
```

- Both options are needed: the environment connects to the world, and the verifier waits for the grade. The folder's own
  test always fails, so a task cannot pass without them.
- `--environment-kwarg mode=training` plays an episode in a training copy instead of a scored run. Set `copies=` to the
  number of trials that run at once.
- An agent has to run on your side and send plain commands. Agents that Harbor installs in the environment do not fit,
  because a world has no internet access and takes no uploads.
- The details of a verdict are in `verifier/unplanned.json` of the trial.

Harbor sends usage data to its makers unless `HARBOR_TELEMETRY=off` is set. Needs Python 3.12 or newer.
