#!/usr/bin/env python3
"""
Hack assembler (Nand to Tetris capstone, Part B)
Student: Prachi | Roll no: 2501730084 | K = 84
Usage:  python assembler.py Prog.asm   -> writes Prog.hack and symbols.txt

Extra feature (K mod 3 = 0): every label and variable is saved with its
address in symbols.txt.
"""
import sys

COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010", "D": "0001100",
    "A": "0110000", "!D": "0001101", "!A": "0110001", "-D": "0001111",
    "-A": "0110011", "D+1": "0011111", "A+1": "0110111", "D-1": "0001110",
    "A-1": "0110010", "D+A": "0000010", "D-A": "0010011", "A-D": "0000111",
    "D&A": "0000000", "D|A": "0010101",
    "M": "1110000", "!M": "1110001", "-M": "1110011", "M+1": "1110111",
    "M-1": "1110010", "D+M": "1000010", "D-M": "1010011", "M-D": "1000111",
    "D&M": "1000000", "D|M": "1010101",
}
JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
        "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}


def predefined():
    t = {"SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
         "SCREEN": 16384, "KBD": 24576}
    t.update({"R%d" % i: i for i in range(16)})
    return t


def clean(line):
    return "".join(line.split("//")[0].split())


def dest_bits(d):
    return "".join("1" if c in d else "0" for c in "ADM")


def c_instruction(text):
    dest, jump = "", ""
    if "=" in text:
        dest, text = text.split("=", 1)
    if ";" in text:
        text, jump = text.split(";", 1)
    return "111" + COMP[text] + dest_bits(dest) + JUMP[jump]


def assemble(lines):
    symbols = predefined()
    labels, variables = {}, {}
    code = []
    # first reading: labels
    for raw in lines:
        t = clean(raw)
        if not t:
            continue
        if t[0] == "(":
            name = t[1:-1]
            symbols[name] = labels[name] = len(code)
        else:
            code.append(t)
    # second reading: translate
    out, nxt = [], 16
    for t in code:
        if t[0] == "@":
            s = t[1:]
            if s.isdigit():
                val = int(s)
            else:
                if s not in symbols:
                    symbols[s] = variables[s] = nxt
                    nxt += 1
                val = symbols[s]
            out.append(format(val, "016b"))
        else:
            out.append(c_instruction(t))
    return out, labels, variables


def main():
    if len(sys.argv) != 2 or not sys.argv[1].endswith(".asm"):
        print("Usage: python assembler.py <file.asm>")
        return 2
    path = sys.argv[1]
    with open(path) as f:
        out, labels, variables = assemble(f.read().splitlines())
    hack = path[:-4] + ".hack"
    with open(hack, "w", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    # extra feature (K mod 3 = 0)
    with open("symbols.txt", "w") as f:
        for n, a in labels.items():
            f.write("%-8s %-5d label\n" % (n, a))
        for n, a in variables.items():
            f.write("%-8s %-5d variable\n" % (n, a))
    print("OK: %d instructions -> %s" % (len(out), hack))
    return 0


if __name__ == "__main__":
    sys.exit(main())
