#!/usr/bin/env python3
"""Tulis ulasan Yelp satu baris dari sudut pandang anjing ke berkas keluaran.

Program ini sengaja sangat kecil: satu teks tetap, satu berkas hasil.
Tidak ada jaringan, tidak ada acak, tidak ada jam dinding — keluaran
selalu sama persis setiap kali dijalankan.
"""

import os
import sys
from pathlib import Path

# Ulasan final: bintang lima karena tetes telinga yang dingin dibayar
# per goyangan kepala, jadi anjingnya sekarang menggoyang dengan sengaja.
REVIEW = (
    "★★★★★ Cold drops in both ears and I shook for an hour "
    "— she pays a cheese cube per shake, so now I shake on purpose."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    """Periksa teks memenuhi aturan satu baris; berhenti keras bila tidak."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"panjang teks {len(text)} di luar rentang {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("teks harus tepat satu baris")
    if not text.strip():
        raise ValueError("teks tidak boleh hanya berisi spasi")
    if text != text.strip():
        raise ValueError("teks tidak boleh diawali atau diakhiri spasi")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("teks tidak lolos bolak-balik UTF-8")


def output_dir() -> Path:
    """Tentukan direktori keluaran dari lingkungan, bawaan /output."""
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> int:
    validate(REVIEW)
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    # Tulis byte UTF-8 mentah: tanpa newline tambahan di akhir.
    target.write_bytes(REVIEW.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
