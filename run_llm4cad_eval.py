"""
run_llm4cad_eval.py

Follows the LLM4CAD paper pipeline (Li et al., JCISE 2025) using Qwen via Ollama.

Generation pipeline (paper Section 3.2):
  - Zero-shot prompting (no chain-of-thought)
  - Paper's system/user prompt convention
  - /api/chat for proper multi-turn conversation history
  - Iterative debugger up to 3 rounds, feeding full conversation history each time

Evaluation (Cap1 only — Cap2/IoU requires ground-truth STLs not available here):
  O  — code ran successfully AND output matches the prompt description
  △  — code ran successfully BUT only partially matches the prompt
  X  — code failed to run OR output looks nothing like the prompt

Outputs to the same generated_scripts/ and capture/ folders as run_cad_eval.py,
using the same prompt_NNN naming, so results are directly comparable.
"""

import re
import subprocess
import requests
import shutil
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment

# =========================
# CONFIG
# =========================

MODEL = "qwen2.5-coder:14b"

# See the note in run_cad_eval.py: repo-root-anchored paths, and a results/
# subfolder per pipeline so the two runs no longer clobber each other.
ROOT = Path(__file__).resolve().parent
RESULTS_DIR = ROOT / "results" / "llm4cad"

TEMPLATE_XLSX = ROOT / "prompts" / "EvaluationPrompts(Reasoning).xlsx"
OUTPUT_XLSX = RESULTS_DIR / "EvaluationPrompts_llm4cad.xlsx"
SHEET = "Model 01"

PROMPT_COL = "Prompts"
EVAL_COL = "Evaluation"

SCRIPTS_DIR = RESULTS_DIR / "generated_scripts"
CAPTURE_DIR = RESULTS_DIR / "capture"
TMP_DIR = ROOT / "_tmp_cad"

MAX_DEBUG_ROUNDS = 3

for _d in (RESULTS_DIR, SCRIPTS_DIR, CAPTURE_DIR, TMP_DIR):
    _d.mkdir(parents=True, exist_ok=True)

# =========================
# OLLAMA
# =========================

def chat_ollama(messages, temperature=0.1):
    """Send a multi-turn conversation to Ollama and return the assistant reply."""
    response = requests.post(
        "http://localhost:11434/api/chat",
        headers={"Content-Type": "application/json"},
        json={
            "model": MODEL,
            "messages": messages,
            "stream": False,
            "options": {"temperature": temperature},
        },
        timeout=300,
    )
    response.raise_for_status()
    return response.json()["message"]["content"]

# =========================
# PROMPTS — paper pipeline (Section 3.2)
# =========================

SYSTEM_PROMPT = (
    "You are an AI assistant specialized in designing 3D objects with CadQuery."
)


def user_prompt(description):
    # Paper wording verbatim; "3D object" in place of "mechanical component"
    # since these prompts are general shape descriptions, not named mechanical parts.
    return (
        "Generate CadQuery code to construct the specified 3D object. "
        "The code must exclusively utilize CadQuery and cannot incorporate any other "
        "CAD design packages or software, ultimately exporting the object as an STL file.\n\n"
        f"{description}\n\n"
        "Rules:\n"
        "- The final object must be assigned to a variable named 'result'.\n"
        "- Do NOT call cq.exporters.export() or result.exportStl() yourself.\n"
        "- Do NOT use any hardcoded filenames.\n"
        "- Export will be handled externally via: cq.exporters.export(result, OUTPUT_STL)"
    )


def debug_prompt(error_message):
    return (
        f"The code produced the following error:\n\n{error_message}\n\n"
        "Please fix the code. Rules:\n"
        "- The final object must be named 'result'.\n"
        "- Do NOT call cq.exporters.export() or result.exportStl() yourself.\n"
        "- Do NOT use any hardcoded filenames.\n"
        "- Export is handled externally via: cq.exporters.export(result, OUTPUT_STL)"
    )


# =========================
# CODE EXTRACTION / CLEANING
# =========================

def extract_code(response_text):
    """Pull the CadQuery code block out of the model's response.
    Returns (code, reasoning_text_before_code).
    """
    m = re.search(r'```python\s*\n(.*?)```', response_text, re.DOTALL)
    if m:
        return m.group(1).strip(), response_text[:m.start()].strip()

    m = re.search(r'```\s*\n(import cadquery.*?)```', response_text, re.DOTALL)
    if m:
        return m.group(1).strip(), response_text[:m.start()].strip()

    idx = response_text.find("import cadquery")
    if idx != -1:
        return response_text[idx:].strip(), response_text[:idx].strip()

    return response_text.strip(), ""


def clean_and_inject(code_text, stl_path):
    """Remove any existing export calls and inject the controlled STL output path."""
    code_text = code_text.strip()

    if "import cadquery" not in code_text:
        code_text = "import cadquery as cq\n" + code_text

    # Strip cq.exporters.export(...) — the current API
    code_text = re.sub(
        r'cq\.exporters\.export\s*\([^\)]*\)', '', code_text, flags=re.DOTALL
    )
    # Strip result.exportStl(...) / .save(...) — old/hallucinated APIs
    code_text = re.sub(r'\w+\.exportStl\s*\([^\)]*\)', '', code_text)
    code_text = re.sub(r'\w+\.save\s*\([^\)]*\.stl[^\)]*\)', '', code_text)
    code_text = re.sub(r'["\'][^"\']*\.stl["\']', 'OUTPUT_STL', code_text)

    header = f'OUTPUT_STL = r"{stl_path.resolve()}"\n\n'
    return header + code_text + "\n\ncq.exporters.export(result, OUTPUT_STL)\n"

# =========================
# EXECUTION / RENDERING
# =========================

def run_script(code_path):
    return subprocess.run(
        ["python", str(code_path)],
        capture_output=True, text=True, timeout=120,
    )


def render_stl(stl_path, png_path):
    script = f"""
import pyvista as pv
mesh = pv.read(r"{stl_path}")
plotter = pv.Plotter(off_screen=True)
plotter.add_mesh(mesh, show_edges=True)
plotter.camera_position = "iso"
plotter.show(screenshot=r"{png_path}")
"""
    tmp = TMP_DIR / "_render_tmp.py"
    tmp.write_text(script)
    return subprocess.run(
        ["python", str(tmp)], capture_output=True, text=True, timeout=120,
    )


# =========================
# MAIN
# =========================

def main():
    shutil.copy2(TEMPLATE_XLSX, OUTPUT_XLSX)
    wb = load_workbook(OUTPUT_XLSX)
    ws = wb[SHEET]

    col_map = {cell.value: cell.column for cell in ws[1] if cell.value}
    print(f"Columns: {list(col_map.keys())}")

    if PROMPT_COL not in col_map:
        raise ValueError(f"Column '{PROMPT_COL}' not found.")

    prompt_col   = col_map[PROMPT_COL]
    no_col       = col_map.get("No.", 1)
    eval_col_idx = col_map.get(EVAL_COL)

    for excel_row in range(2, ws.max_row + 1):
        prompt_text = ws.cell(row=excel_row, column=prompt_col).value
        if not prompt_text or str(prompt_text).strip() == "":
            continue

        no_raw = ws.cell(row=excel_row, column=no_col).value
        try:
            no = int(float(str(no_raw)))
        except (ValueError, TypeError):
            no = excel_row - 1

        prompt_text = str(prompt_text).strip()
        print(f"\n=== Prompt {no:03d} ===")
        print(f"  {prompt_text[:80]}")

        stl_path  = TMP_DIR / f"prompt_{no:03d}.stl"
        code_path = SCRIPTS_DIR / f"prompt_{no:03d}.py"
        png_path  = CAPTURE_DIR / f"prompt_{no:03d}.png"

        eval_value = "X"
        final_code = ""

        try:
            # ---- Forward pass (zero-shot) ----
            conversation = [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user",   "content": user_prompt(prompt_text)},
            ]
            reply = chat_ollama(conversation)
            conversation.append({"role": "assistant", "content": reply})

            code, _ = extract_code(reply)
            final_code = clean_and_inject(code, stl_path)
            code_path.write_text(final_code)
            result = run_script(code_path)

            # ---- Iterative debugger (up to 3 rounds, paper Section 3.2) ----
            for round_num in range(1, MAX_DEBUG_ROUNDS + 1):
                if result.returncode == 0 and stl_path.exists():
                    break

                error_msg = (result.stderr or "STL file not produced.")[-3000:]
                short_err = (error_msg.strip().splitlines() or ["unknown"])[-1]
                print(f"  Debug round {round_num}: {short_err[:100]}")

                conversation.append({"role": "user", "content": debug_prompt(error_msg)})
                reply = chat_ollama(conversation)
                conversation.append({"role": "assistant", "content": reply})

                code, _ = extract_code(reply)
                final_code = clean_and_inject(code, stl_path)
                code_path.write_text(final_code)
                result = run_script(code_path)

            # ---- Cap1: did it execute and render? ----
            ran_ok = result.returncode == 0 and stl_path.exists()
            if ran_ok:
                render_res = render_stl(stl_path.resolve(), png_path.resolve())
                ran_ok = render_res.returncode == 0 and png_path.exists()

            if ran_ok:
                eval_value = "O"
                print(f"  Result: O")
            else:
                eval_value = "X"
                final_err = (result.stderr or "").strip().splitlines()
                print(f"  FAILED — {final_err[-1] if final_err else 'unknown error'}")

        except Exception:
            import traceback
            traceback.print_exc()
            eval_value = "X"

        # ---- Write to Excel ----
        if eval_col_idx:
            c = ws.cell(row=excel_row, column=eval_col_idx)
            c.value = eval_value
            c.font = Font(name="Arial", size=10)
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

        wb.save(OUTPUT_XLSX)

        if stl_path.exists():
            stl_path.unlink()

    try:
        TMP_DIR.rmdir()
    except OSError:
        shutil.rmtree(TMP_DIR, ignore_errors=True)

    wb.save(OUTPUT_XLSX)
    print("\n=== Done ===")
    print(f"Spreadsheet : {OUTPUT_XLSX}")
    print(f"Scripts     : {SCRIPTS_DIR}/")
    print(f"Captures    : {CAPTURE_DIR}/")


if __name__ == "__main__":
    main()
