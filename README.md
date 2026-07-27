# Open-Source LLM CAD Benchmark

**Can a free, locally-run coding model turn a written description of a mechanical
part into working CAD code?**

The setup in one paragraph: 77 short descriptions of mechanical parts are sent to
`qwen2.5-coder:14b`, a model running locally through [Ollama](https://ollama.com).
The model replies with Python code using [CadQuery](https://cadquery.readthedocs.io),
a library that builds 3D shapes in code. That code is run automatically. If it
produces a valid 3D model file (an STL), the model is rendered to a PNG image so a
human can look at it and judge whether it matches what was asked for.

The experiment compares **two ways of asking**, on the exact same 77 prompts, same
model, and same rendering setup — so the only thing that changes is the prompting
strategy:

- **Baseline** — asks the model to think step by step, and retries once if the code
  fails to run.
- **LLM4CAD** — a reproduction of the prompting method from a published paper, which
  uses the paper's exact wording and lets the model debug its own broken code across
  up to three rounds of conversation.

This is Phase 1 of a two-part project. Phase 2 is
[llm-physics-inverse-design](https://github.com/eaglejosh9/llm-physics-inverse-design).

---

## Results

| | Baseline | LLM4CAD (paper reproduction) |
|---|---|---|
| Prompting style | Think step by step | Zero-shot, paper's exact wording |
| Conversation | Single message, no memory | Multi-turn, remembers history |
| Retries on broken code | 1 | up to 3 |
| **Code ran and rendered** | **55 / 77 = 71%** | **50 / 77 = 65%** |
| **Actually matched the prompt** | not graded | **13 / 77 = 17%** |

Two things to take from this:

- **The more elaborate method did not win.** Conversation memory and three rounds of
  self-debugging scored slightly *worse* at producing code that runs (65% vs 71%).
- **Running is not the same as being correct.** Of the LLM4CAD outputs, 65% ran
  cleanly, but only 17% actually built the shape the prompt described. The rest
  executed fine while producing the wrong object.

That second gap is the point of the whole benchmark. It is easy to measure whether
code runs and easy to assume that means it worked. Here it mostly doesn't.

### How outputs were graded

| Grade | Meaning |
|---|---|
| `O` | The code ran **and** the rendered shape matches the description |
| `△` | The code ran, but the shape only partly matches (LLM4CAD run only) |
| `X` | The code failed to run, or the result looks nothing like the description |

**A limitation worth stating up front:** the `O` / `△` grades come from one person
(the author) eyeballing 77 renders against their prompts. There was no second
reviewer and no automated shape-comparison metric, because no ground-truth 3D models
exist for these prompts. The "code ran and rendered" numbers, by contrast, are fully
automated and anyone rerunning this should reproduce them.

---

## How to run

**1. Install Ollama and pull the model:**

```bash
ollama pull qwen2.5-coder:14b
ollama serve          # must be answering on http://localhost:11434
```

**2. Set up Python** (3.13):

```bash
python -m venv venv
./venv/bin/pip install -r requirements.txt
```

**3. Run either pipeline** — paths are anchored to the repo root, so it doesn't
matter which directory you launch from:

```bash
./venv/bin/python run_cad_eval.py        # -> results/baseline/
./venv/bin/python run_llm4cad_eval.py    # -> results/llm4cad/
```

Expect a few hours for all 77 prompts, almost all of it waiting on the model. Results
are written to the spreadsheet as they finish, so an interrupted run keeps everything
completed so far. Rendering needs OpenGL; on a machine with no display, PyVista
renders off-screen automatically, which is how these results were produced.

For a step-by-step account of what each stage does, see
[`docs/run_cad_eval.md`](docs/run_cad_eval.md) and
[`docs/run_llm4cad_eval.md`](docs/run_llm4cad_eval.md).

---

## Layout

```
run_cad_eval.py             Baseline pipeline: think-step-by-step prompt, 1 retry
run_llm4cad_eval.py         LLM4CAD reproduction: paper wording, 3-round self-debug

prompts/
  EvaluationPrompts(Reasoning).xlsx   The 77 prompts + category tags (the input)

results/
  baseline/                 Graded spreadsheet for the baseline run
    cad_outputs/            Per prompt: generated.py, output.stl, render.png, stderr.txt
  llm4cad/                  Graded spreadsheet for the LLM4CAD run
    generated_scripts/      Final CadQuery script per prompt
    capture/                Rendered PNG per prompt

docs/
  run_cad_eval.md           Walkthrough of the baseline pipeline
  run_llm4cad_eval.md       Walkthrough of the LLM4CAD reproduction
```

One caveat about the saved files: both pipelines originally wrote images to the same
folder, so whichever ran second overwrote some of the first one's output. A few PNGs
in `results/llm4cad/capture/` are leftovers from the baseline run. **The spreadsheets
are the authoritative record of every grade** — the loose image files are only
supporting evidence. The scripts have since been fixed so each pipeline writes only
into its own folder.

---

## Reference

The second pipeline reproduces the generation half of:

> Li et al., *"LLM4CAD: Multi-Modal Large Language Models for Three-Dimensional
> Computer-Aided Design Generation"*, Journal of Computing and Information Science
> in Engineering, 2025.

Reproduced as closely as this setup allows: the paper's prompt wording, no
chain-of-thought, and up to three rounds of self-debugging in a single conversation.
The paper's automated shape-similarity evaluation is **not** reproduced, since it
requires ground-truth 3D models that don't exist for these prompts.

Model — `qwen2.5-coder:14b` (Alibaba), run locally via Ollama.
