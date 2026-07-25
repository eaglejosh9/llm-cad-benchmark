import re
import subprocess
import requests
import shutil
from pathlib import Path
import openpyxl
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, PatternFill, Side, Border
from copy import copy

# =========================
# CONFIG
# =========================

MODEL = "qwen2.5-coder:14b"

# Paths are anchored to the repo root, not the working directory, so the script
# can be launched from anywhere. Each pipeline writes under its own results/
# subfolder — the two used to share generated_scripts/ and capture/, which meant
# whichever ran last silently overwrote the other's artifacts.
ROOT = Path(__file__).resolve().parent
RESULTS_DIR = ROOT / "results" / "baseline"

TEMPLATE_XLSX = ROOT / "prompts" / "EvaluationPrompts(Reasoning).xlsx"
OUTPUT_XLSX = RESULTS_DIR / "EvaluationPrompts_filled.xlsx"
SHEET = "Model 01"

PROMPT_COL = "Prompts"
REASONING_COL = "LLM's Reasoning Process"
EVAL_COL = "Evaluation"

SCRIPTS_DIR = RESULTS_DIR / "generated_scripts"
CAPTURE_DIR = RESULTS_DIR / "capture"
TMP_DIR = ROOT / "_tmp_cad"

for _d in (RESULTS_DIR, SCRIPTS_DIR, CAPTURE_DIR, TMP_DIR):
    _d.mkdir(parents=True, exist_ok=True)

# =========================
# OLLAMA
# =========================

def ask_ollama(messages, temperature=0.1):
    prompt = ""
    for m in messages:
        prompt += f"{m['role'].upper()}:\n{m['content']}\n\n"

    response = requests.post(
        "http://localhost:11434/api/generate",
        headers={"Content-Type": "application/json"},
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": temperature},
        },
        timeout=300,
    )

    if response.status_code != 200:
        print("OLLAMA ERROR:", response.text)

    response.raise_for_status()
    return response.json()["response"]

# =========================
# LLM PROMPTS (with CoT)
# =========================

def split_response(raw_response):
    """Return (reasoning, code_only) from a raw LLM response."""
    # Prefer an explicit ```python ... ``` block
    fence_match = re.search(r'```python\s*\n(.*?)```', raw_response, re.DOTALL)
    if fence_match:
        code_start = fence_match.start()
        code_only = fence_match.group(1).strip()
        reasoning = raw_response[:code_start].strip()
        return reasoning, code_only

    # Bare ``` block
    fence_match = re.search(r'```\s*\n(import cadquery.*?)```', raw_response, re.DOTALL)
    if fence_match:
        code_start = fence_match.start()
        code_only = fence_match.group(1).strip()
        reasoning = raw_response[:code_start].strip()
        return reasoning, code_only

    # No fences — split at the first 'import cadquery'
    import_idx = raw_response.find("import cadquery")
    if import_idx != -1:
        reasoning = raw_response[:import_idx].strip()
        code_only = raw_response[import_idx:].strip()
        return reasoning, code_only

    # Fallback: treat everything as code
    return "", raw_response.strip()


def generate_cadquery(prompt_text):
    messages = [
        {
            "role": "system",
            "content": (
                "You are an expert CadQuery 2.7 CAD generator. "
                "First, think through your approach step by step in plain text. "
                "Then provide the complete executable Python code. "
                "Use only real CadQuery APIs. Do not invent helper functions. "
                "Use import cadquery as cq. "
                "The final object must be named result. "
                "Do NOT export to a hardcoded filename."
            ),
        },
        {
            "role": "user",
            "content": (
                f"Generate a CadQuery Python script for this object:\n\n"
                f"{prompt_text}\n\n"
                f"Let's think step by step.\n\n"
                f"Rules:\n"
                f"- Use only CadQuery.\n"
                f"- Final object must be named `result`.\n"
                f"- Do not call cq.exporters.export yourself.\n"
                f"- Do not use hardcoded .stl filenames."
            ),
        },
    ]
    raw = ask_ollama(messages)
    return split_response(raw)


def debug_cadquery(prompt_text, code, error_message):
    messages = [
        {
            "role": "system",
            "content": (
                "You are an expert CadQuery 2.7 debugging assistant. "
                "First, think through what went wrong step by step. "
                "Then provide the complete fixed executable Python code. "
                "Use only real CadQuery APIs. "
                "The final object must be named result. "
                "Do NOT call cq.exporters.export. "
                "Do NOT use hardcoded .stl filenames."
            ),
        },
        {
            "role": "user",
            "content": (
                f"Original object description:\n{prompt_text}\n\n"
                f"Broken code:\n{code}\n\n"
                f"Error:\n{error_message}\n\n"
                f"Let's think step by step.\n\n"
                f"Fix the code."
            ),
        },
    ]
    raw = ask_ollama(messages)
    return split_response(raw)

# =========================
# CLEAN / RUN / RENDER
# =========================

def clean_code(code_text):
    """Clean a code-only string (no reasoning, no trailing prose)."""
    code_text = code_text.strip()

    if "import cadquery" not in code_text:
        code_text = "import cadquery as cq\n" + code_text

    code_text = re.sub(
        r'cq\.exporters\.export\s*\([^\)]*\)',
        '',
        code_text,
        flags=re.DOTALL,
    )

    code_text = re.sub(
        r'["\'][^"\']*\.stl["\']',
        'OUTPUT_STL',
        code_text,
    )

    code_text += "\n\ncq.exporters.export(result, OUTPUT_STL)\n"

    return code_text


def run_python_script(code_path):
    return subprocess.run(
        ["python", str(code_path)],
        capture_output=True,
        text=True,
        timeout=120,
    )


def render_stl(stl_path, png_path):
    render_script = f"""
import pyvista as pv

mesh = pv.read(r"{stl_path}")
plotter = pv.Plotter(off_screen=True)
plotter.add_mesh(mesh, show_edges=True)
plotter.camera_position = "iso"
plotter.show(screenshot=r"{png_path}")
"""
    tmp_render = TMP_DIR / "_render_tmp.py"
    tmp_render.write_text(render_script)

    return subprocess.run(
        ["python", str(tmp_render)],
        capture_output=True,
        text=True,
        timeout=120,
    )

# =========================
# EXCEL (openpyxl, template-matched)
# =========================

def copy_cell_format(src_cell, dst_cell):
    dst_cell.font = copy(src_cell.font)
    dst_cell.alignment = copy(src_cell.alignment)
    dst_cell.fill = copy(src_cell.fill)
    dst_cell.border = copy(src_cell.border)
    dst_cell.number_format = src_cell.number_format


def build_output_workbook(template_path):
    """Load the template workbook as the base for output — preserves all formatting."""
    wb = load_workbook(template_path)
    return wb


def save_result(wb, row_idx, eval_value, reasoning_text, col_map):
    ws = wb[SHEET]
    excel_row = row_idx + 2  # row_idx is 0-based from data rows; row 1 is header

    eval_col = col_map[EVAL_COL]
    reasoning_col = col_map[REASONING_COL]

    eval_cell = ws.cell(row=excel_row, column=eval_col)
    eval_cell.value = eval_value

    reasoning_cell = ws.cell(row=excel_row, column=reasoning_col)
    reasoning_cell.value = reasoning_text

    # Apply data-row formatting to written cells
    eval_cell.font = Font(name="Arial", size=10)
    eval_cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    reasoning_cell.font = Font(name="Times New Roman", size=10)
    reasoning_cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

    wb.save(OUTPUT_XLSX)

# =========================
# MAIN
# =========================

def main():
    # Copy template to output so we preserve all original formatting/data
    shutil.copy2(TEMPLATE_XLSX, OUTPUT_XLSX)
    wb = load_workbook(OUTPUT_XLSX)
    ws = wb[SHEET]

    # Build column index map from header row
    col_map = {}
    for cell in ws[1]:
        if cell.value:
            col_map[cell.value] = cell.column

    if PROMPT_COL not in col_map:
        raise ValueError(f"Column '{PROMPT_COL}' not found in template.")

    prompt_col = col_map[PROMPT_COL]
    no_col = col_map.get("No.", 1)

    print(f"Columns found: {list(col_map.keys())}")

    for excel_row in range(2, ws.max_row + 1):
        prompt_cell = ws.cell(row=excel_row, column=prompt_col)
        prompt_text = prompt_cell.value

        if not prompt_text or str(prompt_text).strip() == "":
            continue

        no_cell = ws.cell(row=excel_row, column=no_col)
        no_raw = no_cell.value
        try:
            no = int(float(str(no_raw)))
        except (ValueError, TypeError):
            no = excel_row - 1

        prompt_text = str(prompt_text).strip()
        print(f"\n=== Processing prompt {no} ===")

        stl_path = TMP_DIR / f"prompt_{no:03d}.stl"
        code_path = SCRIPTS_DIR / f"prompt_{no:03d}.py"
        png_path = CAPTURE_DIR / f"prompt_{no:03d}.png"

        success = False
        code = ""
        reasoning = ""

        try:
            # Generate code — reasoning is the LLM's pre-code thought process
            reasoning, raw_code = generate_cadquery(prompt_text)
            code = clean_code(raw_code)
            code = f'OUTPUT_STL = r"{stl_path.resolve()}"\n\n' + code
            code_path.write_text(code)

            # Run
            result = run_python_script(code_path)

            # Retry once if failed; use debug reasoning if it's more informative
            if result.returncode != 0:
                print(f"Prompt {no}: initial run failed, retrying with debugger...")
                first_error = result.stderr[-3000:]
                debug_reasoning, fixed_raw = debug_cadquery(prompt_text, code, first_error)
                if debug_reasoning:
                    reasoning = debug_reasoning
                code = clean_code(fixed_raw)
                code = f'OUTPUT_STL = r"{stl_path.resolve()}"\n\n' + code
                code_path.write_text(code)
                result = run_python_script(code_path)

            if result.returncode != 0:
                print(f"Prompt {no}: Failed (execution error)")
                success = False
            elif not stl_path.exists():
                print(f"Prompt {no}: Failed (STL not generated)")
                success = False
            else:
                # Render PNG
                render_result = render_stl(stl_path.resolve(), png_path.resolve())
                if render_result.returncode != 0 or not png_path.exists():
                    print(f"Prompt {no}: Failed (render failure)")
                    success = False
                else:
                    print(f"Prompt {no}: Success")
                    success = True

        except Exception:
            import traceback
            traceback.print_exc()
            success = False
            if not code:
                code = "# Code generation failed"
            if not reasoning:
                reasoning = "Code generation failed before reasoning could be captured."

        eval_value = "O" if success else "X"

        # Write into workbook and save
        eval_col_idx = col_map.get(EVAL_COL)
        reasoning_col_idx = col_map.get(REASONING_COL)

        if eval_col_idx:
            eval_cell = ws.cell(row=excel_row, column=eval_col_idx)
            eval_cell.value = eval_value
            eval_cell.font = Font(name="Arial", size=10)
            eval_cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

        if reasoning_col_idx:
            reasoning_cell = ws.cell(row=excel_row, column=reasoning_col_idx)
            reasoning_cell.value = reasoning
            reasoning_cell.font = Font(name="Times New Roman", size=10)
            reasoning_cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

        wb.save(OUTPUT_XLSX)

        # Clean up STL after saving (keep only scripts + PNGs)
        if stl_path.exists():
            stl_path.unlink()

    # Final cleanup: remove tmp dir if empty
    try:
        TMP_DIR.rmdir()
    except OSError:
        # Not empty (e.g. render tmp script still there), just remove contents
        shutil.rmtree(TMP_DIR, ignore_errors=True)

    wb.save(OUTPUT_XLSX)
    print("\nDone.")
    print(f"Spreadsheet: {OUTPUT_XLSX}")
    print(f"Scripts:     {SCRIPTS_DIR}/")
    print(f"Captures:    {CAPTURE_DIR}/")


if __name__ == "__main__":
    main()
