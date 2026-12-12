#!/usr/bin/env python3
"""Gate checks for the judged sentence, run against main.SENTENCE."""
import importlib.util
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("main_mod", HERE / "main.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
failures = []


def note(ok, label, detail):
    print(("PASS " if ok else "FAIL ") + label + ": " + detail)
    if not ok:
        failures.append(label)


text = mod.SENTENCE
note(1 <= len(text) <= 180, "characters in gate", str(len(text)))
note(text.strip() == text and "\n" not in text, "one trimmed line", "single line")
note(text.count(".") == 1, "exactly one full stop", str(text.count(".")))
try:
    raw = text.encode("ascii")
    note(True, "plain ascii bytes", str(len(raw)))
except UnicodeEncodeError:
    note(False, "plain ascii bytes", "non-ascii present")
note("invitation at noon" in text, "noon signature present", "parallel booking marker")
note(text.startswith("By 2027 humans ship better everyday apps"), "head-on opening", "side and year literal")
sys.exit(1 if failures else 0)
