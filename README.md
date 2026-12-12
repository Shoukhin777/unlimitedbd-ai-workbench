# UnlimitedBD AI Workbench

Created and owned by Shoukhin.

Maintain local versioned prompt drafts and compare revisions with bounded unified diffs and explicitly recorded review states.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use a new local database path. The synthetic example demonstrates the persisted workflow.

```sh
python tool.py example.json --db state.sqlite
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: A local SQLite database and batch operations for saving a prompt revision, reviewing it, listing revisions or comparing two revisions.

Output: Persisted immutable prompt revision text, review state and exact textual diffs.

Limitations: Prompt authoring workbench only. No model execution, source code execution, external services or inferred review approval. Operator supplies all text and decisions; stored prompts may be private.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#PromptEngineering #Workbench #Versioning #Sqlite #LocalAi #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
