System Health Monitor — v1.0

Overview
This is a lightweight Python tool that samples CPU, memory, and disk usage and writes timestamped logs to system_health.log. It prints a line to stdout each sample and marks warnings when configured thresholds are exceeded.

Why this is useful
- Demonstrates system automation skills
- Shows you can use Python for monitoring & logging
- Practical tool for small servers, VMs, and local testing

How to run
1. Install Python 3.8+ and pip.
2. (Optional, recommended) create a venv:
   python -m venv venv
   source venv/bin/activate     # on Windows: venv\Scripts\activate
3. Install requirements:
   pip install -r requirements.txt
4. Run:
   python monitor.py --interval 5 --iterations 12

The script will append logs to system_health.log in the same folder.

Options
--interval  : seconds between samples (default 5)
--iterations: number of samples before exiting (default infinite)
--cpu-warn  : CPU threshold percent (default 85)
--mem-warn  : Memory threshold percent (default 85)
--disk-warn : Disk threshold percent (default 90)

Notes
- Works cross-platform; disk usage checks root '/'. On Windows change disk path if needed.
- For demo, set --iterations to a small number to generate a log quickly.
