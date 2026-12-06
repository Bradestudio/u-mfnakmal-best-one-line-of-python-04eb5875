"""Best One Line of Python: a cryptarithm solver in a single line.

Solves SEND + MORE = MONEY by searching distinct-digit assignments
with itertools.permutations. The entry itself is ONE_LINE below; this
program writes it to /output/entry.txt (1-500 chars, UTF-8).
"""
import os

ONE_LINE = "import itertools; print([f'{s}{e}{n}{d}+{m}{o}{r}{e}={m}{o}{n}{e}{y}' for s,e,n,d,m,o,r,y in itertools.permutations(range(10),8) if s and m and s*1000+e*100+n*10+d+m*1000+o*100+r*10+e==m*10000+o*1000+n*100+e*10+y])"


def _verify():
    """Run the entry line in isolation and check the unique solution."""
    import io
    from contextlib import redirect_stdout

    buf = io.StringIO()
    with redirect_stdout(buf):
        exec(compile(ONE_LINE, "<entry>", "exec"), {})
    assert buf.getvalue().strip() == "['9567+1085=10652']", "entry does not solve SEND+MORE=MONEY"


def main():
    _verify()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ONE_LINE)


if __name__ == "__main__":
    main()
