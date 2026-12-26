# AI-Evals maintenance

## Scope

Version prompts and expectations together. Separate prompts from reference answers. Run `python score.py examples/reference.json` and expect exit 0. Repeat with `examples/unsafe.json` and expect exit 1. Check malformed inputs return 2. Label human judgments and model measurements separately.

## Review and delivery

- Check the branch, working tree and staged changes before editing. Leave unrelated files alone.
- Use English for public documentation, examples and commit subjects. Keep third-party notices intact.
- Use a short branch for each change. Prefix the commit subject with the affected area.
- Summarize the change, checks, limitations and rollback path in the review. Publish only the scope approved by the owner.
- Keep credentials, private code, proprietary data, local paths, raw traces and model transcripts out of public commits. Use synthetic examples.
- Tag a release only when the interface or instructions are ready for others to reuse.

## Related collections

[AI-Skills](https://github.com/Tif-Yang/AI-Skills) · [Agent-Workflows](https://github.com/Tif-Yang/Agent-Workflows) · [AI-Lab](https://github.com/Tif-Yang/AI-Lab) · [Knowledge-Base](https://github.com/Tif-Yang/Knowledge-Base)
