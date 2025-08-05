# AI Code Critic & Mentor (Offline, No API) – Beautiful UI Version

import os
import ast
import tkinter as tk
from tkinter import filedialog, scrolledtext
from io import StringIO
import contextlib
import sys
from pylint.lint import Run as PylintRun

# === Linting Wrapper ===
def run_pylint(code_path):
    output = StringIO()
    saved_stdout = sys.stdout
    saved_stderr = sys.stderr
    sys.stdout = output
    sys.stderr = output
    try:
        PylintRun(args=[code_path])
    except SystemExit:
        pass
    finally:
        sys.stdout = saved_stdout
        sys.stderr = saved_stderr
    return output.getvalue()

# === AST-Based Code Complexity Analyzer ===
def analyze_code_complexity(code):
    try:
        tree = ast.parse(code)
        func_count = len([n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)])
        class_count = len([n for n in ast.walk(tree) if isinstance(n, ast.ClassDef)])
        loop_count = len([n for n in ast.walk(tree) if isinstance(n, (ast.For, ast.While))])
        return f"\nCode Structure Summary:\n- Functions: {func_count}\n- Classes: {class_count}\n- Loops: {loop_count}\n"
    except Exception as e:
        return f"\n[ERROR] Unable to parse code: {e}"

# === GUI ===
root = tk.Tk()
root.title("🧠 AI Code Critic")
root.geometry("900x700")
root.configure(bg="#1e1e2f")

header = tk.Label(root, text="AI Code Critic & Mentor", font=("Helvetica", 18, "bold"), bg="#1e1e2f", fg="white")
header.pack(pady=10)

desc = tk.Label(root, text="Analyze Python code for structure and quality.", font=("Helvetica", 12), bg="#1e1e2f", fg="lightgray")
desc.pack()

btn = tk.Button(root, text="📂 Analyze Python File", command=lambda: analyze_file(),
                font=("Arial", 12), bg="#4CAF50", fg="white", padx=20, pady=10, bd=0, relief="ridge")
btn.pack(pady=15)

result_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Courier New", 10), bg="#2e2e3e", fg="white",
                                       insertbackground="white")
result_box.pack(expand=True, fill='both', padx=20, pady=10)

# === File Selector and Analysis ===
def analyze_file():
    result_box.delete("1.0", tk.END)
    file_path = filedialog.askopenfilename(filetypes=[("Python Files", "*.py")])
    if not file_path:
        return

    result_box.insert(tk.END, f"Analyzing: {file_path}\n\n")

    try:
        with open(file_path, 'r') as f:
            code = f.read()

        lint_output = run_pylint(file_path)
        result_box.insert(tk.END, "=== Pylint Feedback ===\n" + lint_output)

        structure_feedback = analyze_code_complexity(code)
        result_box.insert(tk.END, structure_feedback)

    except Exception as e:
        result_box.insert(tk.END, f"[ERROR] {str(e)}")

root.mainloop()