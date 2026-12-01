#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Smoke test for Franchetti Raw Converter Pro.

This is deliberately small and dependency-light. It checks the three things
that a refactor can break without anybody noticing:

1. main.py still compiles;
2. the window can be created and destroyed (GUI smoke test);
3. the conversion engine produces exactly the same pixels twice.

The last check uses the pixels, not the JPEG bytes: the file contains the
output filename in IPTC and an ICC timestamp, so two byte-identical
conversions of the same RAW are not expected. The decoded RGB buffer is.

Usage:
    python tools/smoke_test.py --raw "C:\\path\\sample.ARW"
    python tools/smoke_test.py --raw sample.ARW --expected-pixel-sha256 <hash>
    python tools/smoke_test.py --raw sample.ARW --skip-gui

Exit code 0 means every requested check passed.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
MAIN = PROJECT / "main.py"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def sha256_pixels(path: Path) -> str:
    from PIL import Image

    with Image.open(path) as image:
        rgb = image.convert("RGB")
        return hashlib.sha256(rgb.tobytes()).hexdigest()


def run(command: list[str], timeout: int = 300) -> subprocess.CompletedProcess:
    return subprocess.run(
        command,
        cwd=str(PROJECT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )


def check_compile() -> None:
    result = run([sys.executable, "-m", "py_compile", str(MAIN)], timeout=60)
    if result.returncode != 0:
        raise RuntimeError("main.py non compila:\n" + (result.stderr or result.stdout))


def check_gui() -> None:
    code = (
        "import main\n"
        "app = main.FranchettiApp()\n"
        "app.update_idletasks()\n"
        "app.update()\n"
        "print('GUI_OK', app.title())\n"
        "app.destroy()\n"
    )
    result = run([sys.executable, "-c", code], timeout=120)
    if result.returncode != 0 or "GUI_OK" not in result.stdout:
        raise RuntimeError(
            "la finestra non si apre o non si chiude:\n"
            + (result.stderr or result.stdout)
        )


def check_conversion(raw: Path, work: Path) -> tuple[str, str]:
    outputs = []
    for name in ("prima.jpg", "dopo.jpg"):
        output = work / name
        result = run(
            [sys.executable, str(MAIN), "--converti-test", str(raw), str(output)],
            timeout=600,
        )
        if result.returncode != 0:
            raise RuntimeError(
                f"conversione fallita ({name}, codice {result.returncode}):\n"
                + (result.stderr or result.stdout)
            )
        if not output.exists() or output.stat().st_size == 0:
            raise RuntimeError(f"conversione senza output: {output}")
        outputs.append(output)

    first, second = (sha256_pixels(path) for path in outputs)
    if first != second:
        raise RuntimeError(
            "due conversioni dello stesso RAW hanno pixel diversi:\n"
            f"  prima: {first}\n  dopo:  {second}"
        )
    return first, sha256_file(outputs[0])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", required=True, help="RAW di prova (ARW, CR2, NEF, ...)")
    parser.add_argument(
        "--expected-pixel-sha256",
        default="",
        help="hash RGB atteso; se indicato, il test fallisce quando cambia",
    )
    parser.add_argument("--skip-gui", action="store_true", help="salta la prova della finestra")
    parser.add_argument("--keep", action="store_true", help="non cancella la cartella temporanea")
    args = parser.parse_args()

    raw = Path(args.raw).expanduser().resolve()
    if not raw.is_file():
        print(f"ERRORE: RAW non trovato: {raw}", file=sys.stderr)
        return 2

    work = Path(tempfile.mkdtemp(prefix="frc-smoke-"))
    try:
        print(f"Progetto: {PROJECT}")
        print(f"RAW:      {raw} ({raw.stat().st_size} byte)")

        print("[1/3] compilazione ...", end=" ", flush=True)
        check_compile()
        print("OK")

        if args.skip_gui:
            print("[2/3] finestra ... saltata")
        else:
            print("[2/3] finestra ...", end=" ", flush=True)
            check_gui()
            print("OK")

        print("[3/3] conversione due volte ...", end=" ", flush=True)
        pixel_hash, file_hash = check_conversion(raw, work)
        print("OK")
        print(f"      pixel SHA-256: {pixel_hash}")
        print(f"      file  SHA-256: {file_hash}")

        if args.expected_pixel_sha256:
            expected = args.expected_pixel_sha256.lower().strip()
            if pixel_hash != expected:
                raise RuntimeError(
                    "l'hash dei pixel non corrisponde al riferimento:\n"
                    f"  atteso:  {expected}\n  ottenuto: {pixel_hash}"
                )
            print("      hash atteso: corrisponde")

        print("\nPASS")
        return 0
    except Exception as error:
        print(f"\nFAIL: {error}", file=sys.stderr)
        return 1
    finally:
        if args.keep:
            print(f"Cartella temporanea conservata: {work}")
        else:
            shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
