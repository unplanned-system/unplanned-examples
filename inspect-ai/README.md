# Inspect AI

Scored runs as an [Inspect AI](https://inspect.aisi.org.uk) task. Each sample is one world, its sandbox is the world
itself, and the scorer reports the verdict of Unplanned's grader.

```sh
pip install "unplanned[inspect] @ git+https://github.com/unplanned-system/unplanned-python@v0.1.0"
pip install openai                          # the package of your model's provider
export UNPLANNED_API_KEY=...
python evaluate.py openai/your-model T-EXAMPLE
```

The same from the command line, over every world of one level:

```sh
inspect eval unplanned/worlds --model openai/your-model -T level=skill --epochs 5
```

- `solver=` takes any agent that works with tools which run plain commands, such as `bash()`. Tools that install something
  in the sandbox, such as `bash_session` and `text_editor`, do not work, and files cannot be copied in or out.
- A score is `C` or `I`. The run's id and the numbers of its scores are in the score's metadata, under `unplanned`.
- A world that does not report single results leaves its sample unscored. That is not a failure.
- The model's cost is not counted against the limit of the run. Use Inspect's own limits.

Needs Python 3.11 or newer.
