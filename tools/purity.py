"""Which functions of the original only read memory.

GCC (-O2, ipa-pure-const) marks such a function `pure` or, when it reads no
memory either, `const`, if it is defined in the file being compiled. Its
callers are then compiled differently: a pure call doesn't clobber memory, so
stores of the prologue may stay behind it and loads before it are still good
after it. Our stubs hide the body behind an asm, so they have to say it with
an attribute (lift.py's 'local' mark). This reads the fact from the code: no
store outside the stack frame, no trap or atomic, and calls only to other
such functions of the same file (a `bl` with no `nop` behind it).

    from purity import purity
    purity(0x45e48c)      # 'pure', 'const' or None

The answers for all functions are cached in build/purity.json."""
import json
import struct

from common import BUILD, Original, load_functions

STORES = {36, 37, 38, 39, 44, 45, 47, 52, 53, 54, 55, 62}
LOADS = {32, 33, 34, 35, 40, 41, 42, 43, 46, 48, 49, 50, 51, 58}
X_STORES = {151, 183, 215, 247, 407, 439, 149, 181, 661, 727, 663, 695, 983, 231, 487, 135, 167, 199, 150, 214, 918, 662, 532}
X_OTHER = {598, 854, 4, 68, 467, 86, 54, 1014, 246, 278, 982, 20, 84, 339, 371}   # sync, traps, moves to special registers, cache
X_LOADS = {23, 87, 279, 343, 21, 341, 535, 599, 55, 119, 311, 375, 53, 567, 631, 790, 534, 7, 39, 71, 103, 359, 6, 38}
_TABLE = None


def _one(address, functions, original, done):
    """'pure', 'const' or None for one function (recursive calls: None)."""
    if address in done:
        return done[address]
    done[address] = None
    size = functions.get(address)
    if not size:
        return None
    words = struct.unpack(f'>{size // 4}I', original.read(address, size // 4 * 4))
    reads = False
    for i, w in enumerate(words):
        op, base = w >> 26, w >> 16 & 31
        if op in STORES and base != 1:
            return None
        if op in LOADS and base not in (1, 2):
            reads = True
        if op in (2, 3):
            return None
        if op == 31:
            x = w >> 1 & 1023
            if x in X_STORES and base != 1:
                return None
            if x in X_OTHER and not (x == 467 and w >> 11 & 0x3ff in (0x100, 0x120)):   # mtlr, mtctr
                return None
            if x in X_LOADS and base != 1:
                reads = True
        if op == 19 and w & 1 or op == 16 and w & 1:
            return None
        if op == 18:
            to = w & 0x3fffffc
            to = address + 4 * i + (to - 0x4000000 if to & 0x2000000 else to)
            if w & 1:
                if i + 1 < len(words) and words[i + 1] in (0x60000000, 0xE8410028):
                    return None                              # defined elsewhere: GCC knows nothing
                of = _one(to, functions, original, done)
                if not of:
                    return None
                reads |= of == 'pure'
            elif not address <= to < address + size:
                return None
    done[address] = 'pure' if reads else 'const'
    return done[address]


def purity(address):
    global _TABLE
    if _TABLE is None:
        path = BUILD / 'purity.json'
        try:
            _TABLE = {int(k, 16): v for k, v in json.loads(path.read_text()).items()}
        except (OSError, ValueError):
            functions, original, done = load_functions(), Original(), {}
            for a in functions:
                _one(a, functions, original, done)
            _TABLE = {a: v for a, v in done.items() if v}
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = path.with_suffix('.tmp%d' % __import__('os').getpid())
            tmp.write_text(json.dumps({f'{a:08x}': v for a, v in _TABLE.items()}))
            tmp.replace(path)
    return _TABLE.get(address)
