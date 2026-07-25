# run_llm4cad_eval.py

## What this script does

This script re-implements the prompting pipeline described in the **LLM4CAD paper** (Li et al., JCISE 2025), using the same local Ollama model (`qwen2.5-coder:14b`) and the same evaluation spreadsheet as `run_cad_eval.py`, so results between the two are directly comparable.

For each prompt in the Excel evaluation sheet, the script:

1. **Generates code (zero-shot)** — Sends the prompt to Ollama using the paper's exact system/user prompt wording, with no chain-of-thought instruction — it just asks for the code directly.
2. **Cleans the code** — Strips out any hardcoded `.stl` filenames, `cq.exporters.export()` calls, or hallucinated export methods (`.exportStl()`, `.save()`), then appends a controlled export line.
3. **Runs the code** — Executes the generated script as a subprocess.
4. **Iteratively debugs, up to 3 rounds** — If the script fails, the error is appended to the **same ongoing conversation** (not a fresh prompt) and sent back to the model, asking it to fix the code. This repeats up to 3 times, with the full back-and-forth history included each round, matching the paper's iterative debugging loop.
5. **Renders a screenshot** — If a valid `.stl` was produced, it's rendered to a `.png` with PyVista, same as the baseline.
6. **Records the result** — Writes `O` (success) or `X` (failure) into the "Evaluation" column of the output spreadsheet.

Output filenames use the same `prompt_NNN` convention as `run_cad_eval.py` — under `results/llm4cad/` rather than `results/baseline/` — so the two pipelines' code and renders line up prompt-by-prompt.

## Inputs and outputs

| | Path | Description |
|---|---|---|
| Input | `prompts/EvaluationPrompts(Reasoning).xlsx` | Same template as the baseline, sheet `Model 01`, `Prompts` column. |
| Output | `results/llm4cad/EvaluationPrompts_llm4cad.xlsx` | Copy of the template with the `Evaluation` (O/X) column filled in. |
| Output | `results/llm4cad/generated_scripts/prompt_XXX.py` | The final CadQuery script for each prompt. |
| Output | `results/llm4cad/capture/prompt_XXX.png` | Rendered screenshot of the resulting 3D model. |

## How to run it (beginner walkthrough)

**1. Make sure Ollama is installed, running, and has the model pulled:**

```bash
ollama pull qwen2.5-coder:14b
ollama serve
```

**2. Set up the Python environment** (Python 3.13):

```bash
python -m venv venv
./venv/bin/pip install -r requirements.txt
```

**3. Confirm `prompts/EvaluationPrompts(Reasoning).xlsx` is present** (it already is in this repo). Paths are anchored to the repo root, so the script can be launched from any directory.

**4. Run the script:**

```bash
python run_llm4cad_eval.py
```

**5. Watch the output.**
It prints each prompt as it's processed (e.g. `=== Prompt 012 ===`), and if a script fails, it prints which debug round it's on and a short version of the error. The spreadsheet is saved after every prompt.

**6. Check the results.**
- Open `results/llm4cad/EvaluationPrompts_llm4cad.xlsx` for pass/fail per prompt.
- `results/llm4cad/generated_scripts/` has the generated code.
- `results/llm4cad/capture/` has the rendered images.

> **Note:** earlier versions of both scripts shared one `generated_scripts/` and `capture/` folder at the repo root, so running one pipeline overwrote the other's artifacts. Each pipeline now writes only under its own `results/` subfolder, and the two can be run in either order.

## Configuration knobs

At the top of the file, under `# CONFIG`:

- `MODEL` — Ollama model to use.
- `TEMPLATE_XLSX` / `OUTPUT_XLSX` — input/output spreadsheet filenames.
- `MAX_DEBUG_ROUNDS` — how many debug/fix attempts to allow before giving up (default 3).

---

## How this differs from the `run_cad_eval.py` baseline

Both scripts test the same model against the same prompts and produce comparable O/X results, but they follow different prompting strategies:

| | `run_cad_eval.py` (baseline) | `run_llm4cad_eval.py` (paper pipeline) |
|---|---|---|
| **Prompting style** | Chain-of-thought — explicitly asks the model to "think step by step" before writing code | Zero-shot — asks directly for code, no reasoning step |
| **Ollama API used** | `/api/generate` (single-shot, stateless) | `/api/chat` (multi-turn, stateful conversation) |
| **Conversation memory** | None — each generation/retry is a brand-new prompt from scratch | Full history — every retry includes the entire prior conversation (original prompt, all previous code attempts, all previous errors) |
| **Retry behavior on failure** | 1 retry, with a fresh debug prompt containing only the last error | Up to 3 retries, each one building on the growing conversation history |
| **Reasoning captured** | Yes — the model's step-by-step reasoning text is saved to the spreadsheet's "LLM's Reasoning Process" column | No — the spreadsheet only gets the O/X evaluation column; no reasoning column is populated |
| **Prompt wording** | Custom wording written for this project | Uses the LLM4CAD paper's system/user prompt text as closely as possible, for reproducibility |
| **Purpose** | A simpler, faster baseline to compare against | Reproduces a published methodology, to see whether zero-shot + multi-turn debugging outperforms (or underperforms) CoT + single-shot retry |

**In short:** the baseline gives the model one chance to "think out loud" and one chance to fix itself with no memory of what it already tried. The LLM4CAD pipeline skips the thinking-out-loud step but gives the model up to three tries to fix its own code, each time remembering everything it already attempted — closer to how a person would actually debug interactively.
