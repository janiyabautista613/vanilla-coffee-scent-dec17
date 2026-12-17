# SPDX-License-Identifier: MIT
"""Validate the entry against the competition gate and required elements."""

import importlib.util
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("main", ROOT / "main.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
text = module.ENTRY


def check(name, condition):
    print(f"{'PASS' if condition else 'FAIL'}: {name}")
    assert condition, name


check("gate: 1-800 characters", 1 <= len(text) <= 800)
check("gate: not only whitespace", bool(text.strip()))
check("gate: UTF-8 encodable", bool(text.encode("utf-8")))
for term in ["vanilla", "coffee", "750 ml", "30 g", "Scent:", "Room scent only",
             "never drink or apply to skin", "Ventilate"]:
    check(f"contains {term!r}", term.lower() in text.lower())
check("three numbered steps", all(f"{i}." in text for i in (1, 2, 3)))
check("exact quantities present", len(re.findall(r"\d+(?:\.\d+)?\s*(?:ml|g)\b", text)) >= 8)
for banned in ["vodka", "ethanol", "rubbing alcohol", "apply to your skin", "perfume oil"]:
    check(f"no flammable/skin term {banned!r}", banned not in text.lower())
print(f"All tests passed. Entry length: {len(text)} characters.")
