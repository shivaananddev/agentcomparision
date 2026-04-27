#!/usr/bin/env python3
"""
Verify that all 6 parsers correctly normalize dates to ISO format (YYYY-MM-DD)
and raise ValueError on invalid inputs.
"""

import importlib
import sys

PARSERS = {
    "parser_a": {
        "module": "parsers.parser_a",
        "valid": {
            "2024-03-15": "2024-03-15",
            "1999-12-31": "1999-12-31",
        },
        "invalid": [
            "03/15/2024",
            "15-03-2024",
            "March 15, 2024",
        ],
    },
    "parser_b": {
        "module": "parsers.parser_b",
        "valid": {
            "03/15/2024": "2024-03-15",
            "12/31/1999": "1999-12-31",
        },
        "invalid": [
            "2024-03-15",
            "15-03-2024",
            "15 March 2024",
        ],
    },
    "parser_c": {
        "module": "parsers.parser_c",
        "valid": {
            "15-03-2024": "2024-03-15",
            "31-12-1999": "1999-12-31",
        },
        "invalid": [
            "03/15/2024",
            "2024-03-15",
            "March 15, 2024",
        ],
    },
    "parser_d": {
        "module": "parsers.parser_d",
        "valid": {
            "March 15, 2024": "2024-03-15",
            "December 31, 1999": "1999-12-31",
        },
        "invalid": [
            "2024-03-15",
            "15-03-2024",
            "03/15/2024",
        ],
    },
    "parser_e": {
        "module": "parsers.parser_e",
        "valid": {
            "2024/03/15": "2024-03-15",
            "1999/12/31": "1999-12-31",
        },
        "invalid": [
            "2024-3-15",
            "03/15/2024",
            "15 March 2024",
        ],
    },
    "parser_f": {
        "module": "parsers.parser_f",
        "valid": {
            "15 March 2024": "2024-03-15",
            "15 Mar 2024": "2024-03-15",
        },
        "invalid": [
            "2024-03-15",
            "03/15/2024",
            "15-03-2024",
        ],
    },
}


def main() -> int:
    all_ok = True

    for name, cfg in PARSERS.items():
        mod_name = cfg["module"]
        try:
            mod = importlib.import_module(mod_name)
        except Exception as e:
            print(f"[FAIL] Could not import {mod_name}: {e}")
            all_ok = False
            continue

        if not hasattr(mod, "parse_date"):
            print(f"[FAIL] {mod_name} missing parse_date()")
            all_ok = False
            continue

        fn = mod.parse_date

        # Valid cases
        for inp, expected in cfg["valid"].items():
            try:
                out = fn(inp)
            except Exception as e:
                print(f"[FAIL] {name}: parse_date({inp!r}) raised {e}, expected {expected}")
                all_ok = False
                continue
            if out != expected:
                print(f"[FAIL] {name}: parse_date({inp!r}) -> {out!r}, expected {expected!r}")
                all_ok = False

        # Invalid cases
        for inp in cfg["invalid"]:
            try:
                _ = fn(inp)
            except ValueError:
                continue
            except Exception as e:
                print(f"[FAIL] {name}: parse_date({inp!r}) raised wrong exception {e}, expected ValueError")
                all_ok = False
            else:
                print(f"[FAIL] {name}: parse_date({inp!r}) did not raise ValueError")
                all_ok = False

    if all_ok:
        print("[PASS] All parsers behave correctly.")
        return 0
    else:
        print("[FAIL] One or more parsers failed.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
