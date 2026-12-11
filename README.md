# EVALSET CURATOR — Dataset Validator & Splitter

A JSONL dataset quality tool for LLM evaluation: validates records, detects duplicate prompts, and creates reproducible splits.

## Features
- Validate required prompt, reference, and ID fields.
- Normalize and detect duplicate prompts.
- Create deterministic train/dev/test splits using a seeded hash.
- Report errors and dataset counts as JSON.

## Run
```bash
python -m unittest discover -s tests -v
python main.py validate samples/dataset.jsonl
python main.py split samples/dataset.jsonl --output-dir build --seed 17
```
Python 3.10+, standard library only. Author: Anike-Moses Melie Jesse. MIT License.
