# Local LLM coding benchmark (2026-11-30)

12 small coding tasks with unit tests (`tasks.py`, checked against `ref.py`). `bench.py MACHINE MODEL [--threads N] [--guard]`
runs one Ollama model (temperature 0, seed 42, thinking off, 4k context); `claude_bench.py haiku|sonnet` runs the same
prompts through `claude -p`. `run.sh` is the ThinkPad study (capped scope, pauses for other work). Raw results in
`results/`. Written up in `_posts/2026-12-02-local-llm-for-coding-tested.md`.
