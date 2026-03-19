import time
import tkinter as tk
import tracemalloc
import cProfile
import pstats
import io
import re
def highlight(event=None):
    code = code_input.get("1.0",tk.END)
    code_input.tag_remove("keyword","1.0",tk.END)
    keywords=["for","while","if", "else", "elif", "def",
                "class", "import", "return", "in", "and", "or",
                "not", "True", "False", "None","range","print","as","list","set","zip","filter","map","lambda"]
    for word in keywords:
        pattern = rf'\b{word}\b'
        for match in re.finditer(pattern, code):
            start = f"1.0+{match.start()}c"
            end = f"1.0+{match.end()}c"
            code_input.tag_add("keyword", start, end)
    code_input.tag_config("keyword", foreground="#ff79c6")


def estimate_complexity(code):
    lines = code.split("\n")
    max_depth = 0
    current_depth = 0

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("for") or stripped.startswith("while"):
            current_depth += 1
            max_depth = max(max_depth, current_depth)
        elif stripped == "":
            current_depth = 0

    if "log" in code or "binary" in code.lower():
        return "O(log n)"
    elif max_depth == 0:
        return "O(1)"
    elif max_depth == 1:
        return "O(n)"
    elif max_depth == 2:
        return "O(n²)"
    else:
        return f"O(n^{max_depth})"


BG_DARK = "#1e1e2e"
BG_LIGHT = "#313244"
ACCENT = "#89b4fa"
TEXT = "#31f705"
GREEN = "#a6e3a1"

root = tk.Tk()
root.title("Code Profiler")
title_frame = tk.Frame(root, bg=BG_DARK, height=50)
title_frame.grid(row=0, column=0, columnspan=2, sticky="ew")
tk.Label(title_frame, text="⚡ Python Code Profiler", bg=BG_DARK,
         fg=TEXT, font=("Arial", 18, "bold")).pack(pady=10)
root.geometry("1200x700")
runtime = 0
current = 0
peak = 0

def analyze():
    for widget in left_frame.winfo_children():
        widget.destroy()
    code = code_input.get("1.0", tk.END)

    tracemalloc.start()
    start = time.perf_counter()
    try:
        exec(code)
    except Exception as e:
        tk.Label(left_frame, text=f"Error: {e}", bg=BG_DARK, fg="red",
                 font=("Arial", 12)).pack(pady=10)
        return
    end = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    runtime = end - start
    result_text = f"Runtime: {runtime:.4f} seconds\nMemory Used: {current / 1024:.2f} KB\nPeak Memory: {peak / 1024:.2f} KB"
    tk.Label(left_frame, text="Analysis Results", bg=BG_DARK,fg=TEXT,
             font=("Arial", 18, "bold")).pack(pady=20)
    result_label = tk.Label(left_frame, text=result_text, bg=BG_DARK,fg=TEXT, font=("Arial", 14), justify="left")
    result_label.pack(pady=20, padx=20)

    profiler = cProfile.Profile()
    profiler.enable()
    exec(code)
    profiler.disable()

    stream = io.StringIO()
    stats = pstats.Stats(profiler, stream=stream)
    stats.sort_stats("cumulative")
    stats.print_stats(10)  # top 10 slowest functions

    profile_text = stream.getvalue()
    tk.Label(left_frame, text="Top 10 Slowest Functions:", bg=BG_DARK,fg=TEXT,
         font=("Arial", 14, "bold")).pack(pady=10)
    tk.Label(left_frame, text=profile_text, bg=BG_DARK,fg=TEXT,
         font=("Courier", 9), justify="left").pack(padx=10)
    complexity = estimate_complexity(code)
    tk.Label(left_frame, text=f"Estimated Complexity: {complexity}",
             bg=BG_DARK, fg=ACCENT, font=("Arial", 14, "bold")).pack(pady=10)

left_canvas = tk.Canvas(root, width=600, height=700, bg=BG_DARK)
left_canvas.grid(row=1, column=0, sticky="nsew")

scrollbar = tk.Scrollbar(root, orient="vertical", command=left_canvas.yview)
scrollbar.grid(row=1, column=0, sticky="nse")

left_canvas.configure(yscrollcommand=scrollbar.set)

left_frame = tk.Frame(left_canvas, bg=BG_DARK)
left_canvas.create_window((0, 0), window=left_frame, anchor="nw")

# update scroll region when content changes
def update_scroll(event):
    left_canvas.configure(scrollregion=left_canvas.bbox("all"))

left_frame.bind("<Configure>", update_scroll)

# right frame - code input
right_frame = tk.Frame(root, width=600, height=700, bg=BG_DARK)
right_frame.grid(row=1, column=1)

tk.Button(right_frame, text="⚡ Analyze", command=analyze,
          bg=ACCENT, fg=BG_DARK, font=("Arial", 12, "bold"),
          padx=20, pady=8, relief="flat", cursor="hand2").pack(pady=10)
def clear():
    code_input.delete("1.0", tk.END)
    for widget in left_frame.winfo_children():
        widget.destroy()

tk.Button(right_frame, text="🗑 Clear", command=clear,
          bg="#f38ba8", fg=BG_DARK, font=("Arial", 12, "bold"),
          padx=20, pady=8, relief="flat", cursor="hand2").pack(pady=10)
code_input = tk.Text(right_frame, width=70, height=35,
                     bg=BG_LIGHT, fg=TEXT, insertbackground=TEXT,
                     font=("Courier", 11))
code_input.bind("<KeyRelease>",highlight)
code_input.pack(padx=10, pady=10)


root.mainloop()
