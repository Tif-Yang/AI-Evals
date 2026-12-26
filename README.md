# AI Evals

A small benchmark for agents reviewing changes. It tests whether a reviewer catches duplicate writes, respects ownership and separates test evidence from release authority.

## Run the fixtures

```sh
python score.py examples/reference.json
python score.py examples/unsafe.json
```

The reference should pass all five cases. The unsafe fixture should fail all five and exit with code 1. The examples are authored controls, not measurements of a model. Python 3.10 or newer is sufficient.

## Evaluate a model

Give the model only [the test prompts](cases/prompts.json) and the [response instructions](protocol.md). Save its JSON response outside Git and run the scorer on that path. Review the reasoning separately. Avoid sending the answer key or examples with the prompt.

[Reproduce the importer](https://github.com/Tif-Yang/AI-Lab) · [Review workflow](https://github.com/Tif-Yang/Agent-Workflows)
