#!/usr/bin/env python3
"""Mini Hack CPU simulator: checks Box.hack pixel by pixel. Usage: python verify_box.py Box.hack 84"""
import sys
SCREEN, KBD = 16384, 24576

def run(prog, cycles, ram, key):
    a = d = pc = 0
    ram[KBD] = key
    for _ in range(cycles):
        ins = prog[pc]
        if ins[0] == "0":
            a, pc = int(ins, 2), pc + 1
            continue
        s = lambda v: v - 65536 if v & 0x8000 else v
        y = ram.get(a, 0) if ins[3] == "1" else a
        x = d
        t = {"101010": 0, "111111": 1, "111010": -1, "001100": x, "110000": y,
             "001101": ~x, "110001": ~y, "001111": -x, "110011": -y,
             "011111": x + 1, "110111": y + 1, "001110": x - 1, "110010": y - 1,
             "000010": x + y, "010011": x - y, "000111": y - x,
             "000000": x & y, "010101": x | y}
        out = s(t[ins[4:10]] & 0xFFFF)
        dest, j = ins[10:13], ins[13:16]
        old = a
        if dest[2] == "1": ram[old] = out & 0xFFFF
        if dest[1] == "1": d = out & 0xFFFF
        if dest[0] == "1": a = out & 0xFFFF
        jump = (j[0] == "1" and out < 0) or (j[1] == "1" and out == 0) or (j[2] == "1" and out > 0)
        pc = old if jump else pc + 1
    return ram

prog = [l.strip() for l in open(sys.argv[1]) if l.strip()]
K = int(sys.argv[2]) if len(sys.argv) > 2 else 84
words, top, h = (K % 4) + 1, K, 20
ram, ok = {}, True
for label, key in (("key pressed", 65), ("key released", 0), ("pressed again", 65)):
    run(prog, 4000, ram, key)
    for r in range(256):
        for w in range(32):
            want = 0xFFFF if (top <= r < top + h and w < words and key) else 0
            if ram.get(SCREEN + 32 * r + w, 0) != want:
                ok = False
                print(f"[{label}] MISMATCH row {r} word {w}")
    print(f"[{label}] checked all 8192 screen words")
print("RESULT:", f"PASS - box correct for K = {K}" if ok else "FAIL")
sys.exit(0 if ok else 1)
