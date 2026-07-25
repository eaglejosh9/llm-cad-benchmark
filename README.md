# Open-Source LLM CAD Benchmark

**Can a local, open-source coding model write correct CAD code from a plain-text
description — and does a more elaborate prompting strategy actually help?**

77 text prompts describing mechanical parts go to a local `qwen2.5-coder:14b`
(via Ollama). The model writes [CadQuery](https://cadquery.readthedocs.io)
Python, which is executed automatically; if it produces a valid STL, the STL is
rendered to a PNG for review. Two prompting pipelines are compared on the
identical prompt set, model, executor and renderer — the prompting strategy is
the only variable.

This is **Phase 1** of a two-part summer project. Its central finding — that
these models write *runnable* CAD code reliably but fail completely on prompts
requiring physical reasoning — is what motivated Phase 2:
[llm-physics-inverse-design](https://github.com/eaglejosh9/llm-physics-inverse-design).

---

## Results

| | Baseline (mine) | LLM4CAD (paper repro) |
|---|---|---|
| Prompting | Chain-of-thought, "think step by step" | Zero-shot, paper's exact wording |
| Ollama API | `/api/generate` — single-shot, stateless | `/api/chat` — multi-turn, stateful |
| Debug rounds | 1 retry | up to 3, with full conversation history |
| **Ran & rendered** | **55 / 77 = 71%** | **50 / 77 = 65%** |
| **Strict match** (human-reviewed) | not graded | **13 / 77 = 17%** |

The headline: **running is not the same as correct.** The extra machinery in the
LLM4CAD pipeline — conversation memory, three debug rounds — did not beat a much
simpler baseline on the execution bar. And once every render is compared against
its prompt by hand, 48% of runs turn out to have executed cleanly while building
the wrong shape (graded `△`), leaving only 17% actually correct.

### Where it breaks, by prompt category

Strict grade on the LLM4CAD run. A prompt can belong to several categories.

| Category | n | Correct (`O`) | Ran & rendered |
|---|---|---|---|
| Geometry description | 60 | 15% | 70% |
| Semantics | 34 | 15% | 47% |
| Optimization | 5 | 20% | 80% |
| Multi-part | 12 | 8% | 75% |
| **Geometry constraints** | 16 | **0%** | 62% |
| **Physics** | 13 | **0%** | 92% |

Note the last row: physics-tagged prompts have the *highest* execution rate and
the *lowest* correctness. The model reliably produces code that runs and looks
like a plausible part — it simply never satisfies the physical relationship the
prompt asked for. That gap is the finding this repo exists to document.

### Grading scale

| | Meaning |
|---|---|
| `O` | Code ran **and** the render matches the prompt description |
| `△` | Code ran, but the render only partially matches (LLM4CAD run only) |
| `X` | Code failed to run, or the output looks nothing like the prompt |

**Honest limitation:** the `O`/`△` distinction is one human rater (me) comparing
77 renders to their prompts, with no second reviewer and no computed
shape-similarity metric such as IoU against ground-truth CAD — which does not
exist for these prompts. The `ran & rendered` numbers, by contrast, are fully
automated and reproducible. The LLM4CAD paper's own fuller protocol requires that
ground truth; this is deliberately the lighter-weight half of it.

---

## Layout

```
run_cad_eval.py             Baseline pipeline: CoT prompt, 1 retry
run_llm4cad_eval.py         LLM4CAD repro: zero-shot, 3-round iterative debugger
prompts/
  EvaluationPrompts(Reasoning).xlsx    77 prompts + category tags (the input)
results/
  baseline/                 EvaluationPrompts_filled.xlsx  (graded O/X + model reasoning)
    cad_outputs/            per-prompt bundle: generated.py, output.stl, render.png, stderr.txt
  llm4cad/                  EvaluationPrompts_llm4cad.xlsx (graded O/△/X)
    generated_scripts/      final CadQuery script per prompt
    capture/                rendered PNG per prompt
docs/
  run_cad_eval.md           detailed walkthrough of the baseline pipeline
  run_llm4cad_eval.md       detailed walkthrough of the LLM4CAD repro
```

Both pipelines originally wrote to a shared `generated_scripts/` and `capture/`
at the repo root, so whichever ran last overwrote the other's artifacts. The
committed `results/llm4cad/capture/` therefore holds 67 PNGs rather than a clean
per-run set — a few are survivors of the earlier baseline run. **The
spreadsheets are the authoritative record of every grade**; the loose artifacts
are supporting evidence. The path constants in both scripts have since been
fixed so each pipeline writes only under its own `results/` subfolder.

---

## Running it

**1. Ollama, with the model pulled:**

```bash
ollama pull qwen2.5-coder:14b
ollama serve          # must answer on http://localhost:11434
```

**2. Python environment** (3.13):

```bash
python -m venv venv
./venv/bin/pip install -r requirements.txt
```

**3. Run either pipeline** — paths are anchored to the repo root, so you can
launch from anywhere:

```bash
./venv/bin/python run_cad_eval.py        # -> results/baseline/
./venv/bin/python run_llm4cad_eval.py    # -> results/llm4cad/
```

Each writes its graded spreadsheet incrementally, so a run can be interrupted
without losing completed prompts. Expect a few hours for 77 prompts, dominated
by generation time. Rendering needs a working OpenGL context; on a headless box
PyVista falls back to off-screen rendering, which is what these results used.

See [`docs/run_cad_eval.md`](docs/run_cad_eval.md) and
[`docs/run_llm4cad_eval.md`](docs/run_llm4cad_eval.md) for a step-by-step
account of what each stage does, including the code-cleaning and export-injection
logic that keeps the model from writing to arbitrary file paths.

---

## Reference

The second pipeline reproduces the generation half of:

> Li et al., *"LLM4CAD: Multi-Modal Large Language Models for Three-Dimensional
> Computer-Aided Design Generation"*, Journal of Computing and Information
> Science in Engineering, 2025.

Reproduced here as closely as the setup allows: the paper's system/user prompt
wording, no chain-of-thought, and up to three rounds of self-debugging over a
persistent conversation. The paper's Cap2/IoU evaluation against ground-truth
models is **not** reproduced — see the limitation noted above.
