# SQL Coach

Explain SQL and identify plausible risks.

## Run

Requires Python 3 and local Ollama with `llama3.2` (except Project-8, which uses only the standard library).

```bash
ollama pull llama3.2
python sql_coach.py input.txt
```

Review generated output before relying on it. Prompt content stays on the local Ollama service.

## License

MIT.
