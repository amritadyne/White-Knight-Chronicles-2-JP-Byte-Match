"""Lift one function into a compilable file and show it against the original:
the starting point for matching a function by hand, or for finding which
source form a lifter pattern needs.

    python tools/lift_try.py 00010644         # writes build/try/f_00010644.cpp, prints the diff
    python tools/lift_try.py 00010644 -n 80   # more diff lines (default 60)

Edit build/try/f_<address>.cpp and rerun tools/try.py on it
(python tools/try.py build/try/f_<address>.cpp -d) until it says MATCH. Safe
to run while a pipeline runs: each compile uses its own job list.
"""
import struct
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import BUILD, ROOT, Original, load_functions
from lift import arity_finder, file_text, lift


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    address = int(sys.argv[1], 16)
    lines = int(sys.argv[sys.argv.index('-n') + 1]) if '-n' in sys.argv else 60
    orig, functions = Original(), load_functions()
    if address not in functions:
        sys.exit(f'{address:08x} is not a function start in config/functions.txt')
    size = functions[address]
    result = lift(address, struct.unpack(f'>{size // 4}I', orig.read(address, size)), arity_finder(orig, functions))
    if result is None:
        sys.exit(f'the lifter cannot lift {address:08x} (python tools/lift.py --one {address:08x} says why)')
    decls, code, calls = result
    path = BUILD / 'try' / f'f_{address:08x}.cpp'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(file_text([], calls, [(address, decls, code)]), encoding='utf-8', newline='\n')
    print(f'wrote {path.relative_to(ROOT).as_posix()}')
    out = subprocess.run([sys.executable, str(ROOT / 'tools' / 'try.py'), str(path), '-d'],
                         capture_output=True, text=True, cwd=ROOT)
    print('\n'.join((out.stdout + out.stderr).splitlines()[:lines]))


if __name__ == '__main__':
    main()
