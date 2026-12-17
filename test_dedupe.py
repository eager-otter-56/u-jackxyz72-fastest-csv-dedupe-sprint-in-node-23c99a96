"""Extract entry.txt via main.py, run the Node program on samples, byte-check."""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

CASES = [
    ("duplicates+order", b"id,name\n1,ada\n2,bob\n1,ada\n3,cyd\n2,bob\n",
     b"id,name\n1,ada\n2,bob\n3,cyd\n"),
    ("header-only-newline", b"id,name\n", b"id,name\n"),
    ("header-only-no-newline", b"id,name", b"id,name\n"),
    ("trailing-empty-line", b"id,name\n1,ada\n1,ada\n\n", b"id,name\n1,ada\n"),
    ("no-trailing-newline", b"id,name\n1,ada\n2,bob\n1,ada",
     b"id,name\n1,ada\n2,bob\n"),
    ("empty", b"", b""),
    ("crlf", b"id,name\r\n1,ada\r\n1,ada\r\n2,bob\r\n",
     b"id,name\r\n1,ada\r\n2,bob\r\n"),
    ("crlf-trailing-empty", b"id,name\r\n1,ada\r\n\r\n", b"id,name\r\n1,ada\r\n"),
    ("data-row-equals-header", b"a,b\na,b\na,b\n", b"a,b\na,b\n"),
    ("near-duplicates-kept", b"a,b\n1,ada\n1,ada \n1,ada\n",
     b"a,b\n1,ada\n1,ada \n"),
    ("two-trailing-empties-one-kept", b"h\n1\n\n\n", b"h\n1\n\n"),
    ("quoted-commas-whole-line", b'id,note\n1,"x,y"\n1,"x,y"\n',
     b'id,note\n1,"x,y"\n'),
]


def main():
    with tempfile.TemporaryDirectory() as tmp:
        entry_dir = os.path.join(tmp, "entry")
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=entry_dir)
        subprocess.run([sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
                       check=True, env=env)
        entry = open(os.path.join(entry_dir, "entry.txt"), encoding="utf-8").read()
        print(f"entry.txt: {len(entry)} chars, {len(entry.encode())} bytes")
        assert 1 <= len(entry) <= 1000 and entry.strip()

        failures = 0
        for name, data, expected in CASES:
            case = os.path.join(tmp, name)
            in_dir, out_dir = os.path.join(case, "input"), os.path.join(case, "output")
            os.makedirs(in_dir)
            # Same program; only the /input and /output literals are relocated.
            program = entry.replace("/input", in_dir).replace("/output", out_dir)
            prog_path = os.path.join(case, "main.mjs")
            open(prog_path, "w", encoding="utf-8").write(program)
            open(os.path.join(in_dir, "case1.in"), "wb").write(data)
            subprocess.run(["node", prog_path], check=True)
            got = open(os.path.join(out_dir, "case1.out"), "rb").read()
            ok = got == expected
            failures += not ok
            print(f"{'PASS' if ok else 'FAIL'} {name}: got={got!r} expected={expected!r}")
        print(f"{len(CASES) - failures}/{len(CASES)} passed")
        return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
