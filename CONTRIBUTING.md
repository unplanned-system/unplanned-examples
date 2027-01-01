# Contributing

Corrections and small new examples are welcome. An example is one folder with a README, runs as it is, and shows one thing.

Open an [issue](https://github.com/unplanned-system/unplanned-examples/issues) before you write a new one. Keep API keys
and the contents of worlds out of issues, code and output. Report a vulnerability as the
[security policy](https://github.com/unplanned-system/.github/blob/main/SECURITY.md) describes.

Check your change with:

```sh
python3 -m compileall -q .
python3 -m pip install ruff && ruff check .
```

Releases are built from Unplanned's main source tree. An accepted pull request is applied there and reaches this
repository with the next release.

By contributing you agree that your contribution is licensed under the [Apache License 2.0](LICENSE).
