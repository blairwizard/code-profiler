# ⚡ Python Code Profiler
 
A real-time Python code analysis tool with a sleek dark-themed GUI. Paste any Python code and instantly get runtime, memory, complexity and line-by-line profiling results.
 
![Python](https://img.shields.io/badge/Python-3.13-blue) ![tkinter](https://img.shields.io/badge/GUI-tkinter-green) ![License](https://img.shields.io/badge/license-MIT-orange)
 
## Features
- **⏱ Runtime Measurement** — measures exact execution time using `time.perf_counter()`
- **💾 Memory Tracking** — tracks current and peak memory usage using `tracemalloc`
- **🔍 Line-by-Line Profiling** — shows the top 10 slowest functions using `cProfile`
- **📊 Complexity Estimator** — estimates Big O complexity by analyzing loop nesting
- **🎨 Syntax Highlighting** — highlights Python keywords in real time as you type
- **📜 Scrollable Results Panel** — cleanly displays all results in a scrollable dark panel
 
## How to Use
1. Paste your Python code into the right panel
2. Click **⚡ Analyze** to run the profiler
3. View results on the left panel:
   - Runtime and memory usage
   - Estimated time complexity
   - Top 10 slowest functions
4. Click **🗑 Clear** to reset and analyze new code
 
## Setup
 
### Prerequisites
- Python 3.x
- tkinter (bundled with Python)
 
### Run
```
python profiler.py
```
No additional installations needed!
 
## Example Output
Paste this code to try it out:
```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
 
bubble_sort(list(range(500, 0, -1)))
```
 
Expected output:
- Runtime: ~0.05 seconds
- Estimated Complexity: O(n²)
- Memory: minimal
 
## Concepts Used
- `time.perf_counter()` for precise runtime measurement
- `tracemalloc` for memory profiling
- `cProfile` and `pstats` for function level profiling
- `re` (regular expressions) for syntax highlighting
- `tkinter` Canvas and Scrollbar for scrollable UI
- Big O complexity estimation via loop depth analysis
