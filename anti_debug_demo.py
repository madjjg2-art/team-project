import sys
import time


def is_debugger_active():
    return sys.gettrace() is not None


def timing_check():
    started = time.perf_counter()
    sum(range(100000))
    elapsed = time.perf_counter() - started
    return elapsed > 1.0


if is_debugger_active():
    print("Debugger detected")
elif timing_check():
    print("Timing anomaly detected")
else:
    print("No anomaly detected")
