# run_cad_eval.py

## What this script does

This script is a baseline evaluation pipeline that tests how well a local LLM (via Ollama) can generate working CadQuery CAD models from plain-text prompts.

For each prompt in the Excel evaluation sheet, the script:

1. **Generates code** — Sends the prompt to a local Ollama model (`qwen2.5-coder:14b` by default) with a chain-of-thought (CoT) instruction: "think step by step, then give me the code." The model's reply is split into a *reasoning* section (its plain-text thinking) and a *code* section (the CadQuery script).
2. **Cleans the code** — Strips out any hardcoded `.stl` filenames or export calls the model tried to add, then appends a controlled export line so the script always saves to a predictable path.
3. **Runs the code** — Executes the generated Python script as a subprocess.
4. **Retries once if it fails** — If the script errors out, the error message is sent back to the model along with the original prompt and broken code, asking it to debug and fix it. This happens **at most once**.
5. **Renders a screenshot** — If the script produced a valid `.stl` file, it's loaded with PyVista and rendered to a `.png` image for visual inspection.
6. **Records the result** — Writes `O` (success) or `X` (failure) into the "Evaluation" column of the output spreadsheet, along with the model's reasoning text, preserving all original formatting.

The output is a filled-in copy of the evaluation spreadsheet, a folder of generated `.py` scripts (one per prompt), and a folder of rendered `.png` screenshots — all matched by prompt number so results can be reviewed side-by-side.

## Inputs and outputs

| | Path | Description |
|---|---|---|
| Input | `prompts/EvaluationPrompts(Reasoning).xlsx` | Template spreadsheet, sheet `Model 01`, with a `Prompts` column containing the text descriptions to generate CAD models from. |
| Output | `results/baseline/EvaluationPrompts_filled.xlsx` | Copy of the template with `Evaluation` (O/X) and `LLM's Reasoning Process` columns filled in. |
| Output | `results/baseline/generated_scripts/prompt_XXX.py` | The final CadQuery script generated for each prompt. |
| Output | `results/baseline/capture/prompt_XXX.png` | Rendered screenshot of the resulting 3D model (only if it ran successfully). |

## How to run it (beginner walkthrough)

**1. Make sure Ollama is installed and running**, and that the model is pulled:

```bash
ollama pull qwen2.5-coder:14b
ollama serve
```
(If `ollama serve` is already running in the background, you can skip that step — just make sure `http://localhost:11434` responds.)

**2. Set up a Python environment** (Python 3.13):

```bash
python -m venv venv
./venv/bin/pip install -r requirements.txt
```

Pinned versions are in `requirements.txt`; the `venv/` folder itself is not
committed.

**3. Confirm the template spreadsheet is present.**
`prompts/EvaluationPrompts(Reasoning).xlsx` must have a sheet named `Model 01` with a `Prompts` column. This repo already includes it. Paths are anchored to the repo root, so the script can be launched from any directory.

**4. Run the script:**

```bash
python run_cad_eval.py
```

**5. Watch the output.**
The script prints progress per prompt (e.g. `=== Processing prompt 12 ===`, `Prompt 12: Success`). It saves the spreadsheet after every single prompt, so if it crashes partway through, your progress up to that point is not lost.

**6. Check the results.**
- Open `results/baseline/EvaluationPrompts_filled.xlsx` to see pass/fail (`O`/`X`) and the model's reasoning for each prompt.
- Look in `results/baseline/generated_scripts/` for the actual CadQuery code that was generated.
- Look in `results/baseline/capture/` for rendered images of the successful models.

## Configuration knobs

All at the top of the file, under `# CONFIG`:

- `MODEL` — which Ollama model to use.
- `TEMPLATE_XLSX` / `OUTPUT_XLSX` — input/output spreadsheet filenames.
- `SHEET` — the worksheet tab name to read/write.
- `PROMPT_COL`, `REASONING_COL`, `EVAL_COL` — column headers the script looks for in row 1.

## Notes / gotchas

- Each generated script gets **one retry** if it fails to run — this is a simpler, faster baseline than the more thorough debugging loop used in `run_llm4cad_eval.py`.
- The script talks to Ollama's `/api/generate` endpoint, which is single-shot (no conversation memory) — each request (initial generation, or the one retry) is a fresh prompt built from scratch, not a continued conversation.
- A run failure at any prompt (bad code, no STL, render error) doesn't stop the script — it just marks that row `X` and moves to the next prompt.
