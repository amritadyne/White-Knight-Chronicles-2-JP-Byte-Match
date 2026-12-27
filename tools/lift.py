"""Write C for straight-line functions (no branches but the final return,
no indirect calls) by running them symbolically, into src/lift/<unit>.cpp.

Each register holds a C expression. Loads, stores, simple arithmetic and
direct calls become C; types come from how values are used (a value used
as a base address is a pointer, extsw marks an int, and so on). A callee's
argument count comes from the callee's own code: the argument registers it
reads before writing them. Each function is lifted twice, the second time
with the types the first pass found.

Nothing is trusted: check.py compares every function, and --prune drops
the ones that do not match.

    python tools/lift.py
    python tools/check.py -v > build/check.log
    python tools/lift.py --prune build/check.log
"""
import bisect
import os
from collections import Counter
import copy
import itertools
import re
import struct
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import JOBS
import vmath
from common import BUILD, CXA_CALL_UNEXPECTED, UNWIND_RESUME, ROOT, Original, load_functions, load_units, OPD

OUT = ROOT / 'src' / 'lift'
LOADS = {32: 'u32', 34: 'u8', 40: 'u16', 42: 's16', 48: 'float', 50: 'double'}
UPDATE = {33, 35, 41, 43, 49, 51, 37, 39, 45, 53, 55}   # lwzu lbzu lhzu lhau lfsu lfdu stwu stbu sthu stfsu stfdu
# X-form indexed accesses -> the matching D-form opcode
INDEXED = {23: 32, 87: 34, 279: 40, 343: 42, 535: 48, 599: 50, 151: 36, 215: 38, 407: 44, 663: 52, 727: 54}
STORES = {36: 'u32', 38: 'u8', 44: 'u16', 52: 'float', 54: 'double', 62: 'u64'}
CTYPES = {'ptr': 'void*', 'addr': 'void*', 'gaddr': 'void*', 'u32': 'u32', 'u8': 'u8', 'u16': 'u16',
          's16': 's16', 'u64': 'u64', 's64': 'long long', 'int': 'int', 'float': 'float', 'double': 'double', 'vec': 'vector float'}
BLR, NOP, TOC_RESTORE = 0x4E800020, 0x60000000, 0xE8410028
MAX_WORDS = 384


def choose_multiplier(d, precision=32):
    """GCC's multiplier and post-shift for unsigned division by d."""
    lgup = (d - 1).bit_length()
    sh = lgup
    mlow = (1 << (32 + lgup)) // d
    mhigh = ((1 << (32 + lgup)) + (1 << (32 + lgup - precision))) // d
    while sh > 0 and (mlow >> 1) < (mhigh >> 1):
        mlow, mhigh, sh = mlow >> 1, mhigh >> 1, sh - 1
    return mhigh, sh


def sdivisor(m, shift):
    """The positive divisor d whose signed division GCC writes as mulhw by
    m, srawi by shift, minus the sign. None if there is none."""
    if m >= 1 << 31:
        return None
    approx = (1 << (32 + shift)) // m
    for d in range(max(3, approx - 2), approx + 3):
        if d & (d - 1) and choose_multiplier(d, 31) == (m, shift):
            return d
    return None


def sdivisor64(m, shift):
    """sdivisor for a 64-bit value: mulhd by m, sradi by shift."""
    if not 1 << 61 <= m < 1 << 63:
        return None
    approx = (1 << (64 + shift)) // m
    return next((d for d in range(max(3, approx - 1), approx + 2)
                 if d & (d - 1) and (1 << (64 + shift)) // d + 1 == m), None)


def udivisor(m, shift):
    """The divisor d whose unsigned division GCC writes as mulhwu by m then
    a right shift by shift. None if there is none."""
    approx = (1 << (32 + shift)) // m
    for d in range(max(2, approx - 2), approx + 3):
        if d & (d - 1) and choose_multiplier(d) == (m, shift):
            return d
    return None


class Fail(Exception):
    pass


def s16(v):
    return v - 0x10000 if v & 0x8000 else v


def branch_target(address, word):
    off = word & 0x03FFFFFC
    if off & 0x02000000:
        off -= 0x04000000
    return address + off


def const64(n):
    """A 64-bit constant built from halves (lis, ori, sldi 32, oris, ori)."""
    v = Value(f'{n - (1 << 64) if n >> 63 else n}ll', 's64', 1 if n >> 63 else 0)
    v.const64 = n
    return v


class _Regs(dict):
    """The general registers; the Lifter (owner) remembers in pclob which
    were written on the current path (anything but their parameter value,
    or cleared by a call)."""
    owner = None

    def __setitem__(self, k, v):
        o = self.owner
        if o is not None and v is not o.args.get(k):
            o.pclob.add(k)                     # written or cleared on this path
        dict.__setitem__(self, k, v)


class Value:
    node = None              # a vector operation and its operands (tools/vmath.py)

    def __init__(self, text, ctype='int', prec=0, call=None, origin=None, vt=None):
        if len(text) > 4000:                 # nested copies of an expression can grow without end
            raise Fail('expression too large')
        self.text, self.ctype, self.prec, self.call = text, ctype, prec, call
        self.origin = origin       # for 'x + n': x, which is a pointer if the sum is used as one
        # Virtual dispatch: ('vptr', obj) the word at offset 0 of obj, ('slot', obj, k)
        # vtable entry k (a function descriptor), ('code', obj, k) its code address.
        self.vt = vt


def address_text(text):
    """(&x): an address, not a read (one parenthesised address-of)."""
    if not text.startswith('(&'):
        return False
    depth = 0
    for k, ch in enumerate(text):
        depth += (ch == '(') - (ch == ')')
        if depth == 0:
            return k == len(text) - 1
    return False


def paren(v):
    return v.text if v.prec == 0 else f'({v.text})'


_B, _SB, _H, _SH, _W = ('vector unsigned char', 'vector signed char', 'vector unsigned short', 'vector signed short',
                       'vector unsigned int')
VECTOR_INT = {0: ('vec_add', _B), 64: ('vec_add', _H), 1024: ('vec_sub', _B), 1088: ('vec_sub', _H),
              6: ('vec_cmpeq', _B), 70: ('vec_cmpeq', _H), 518: ('vec_cmpgt', _B), 582: ('vec_cmpgt', _H),
              774: ('vec_cmpgt', _SB), 838: ('vec_cmpgt', _SH), 12: ('vec_mergeh', _B), 76: ('vec_mergeh', _H),
              268: ('vec_mergel', _B), 332: ('vec_mergel', _H), 14: ('vec_pack', _H), 78: ('vec_pack', _W),
              512: ('vec_adds', _B), 576: ('vec_adds', _H), 832: ('vec_adds', _SH), 896: ('vec_adds', 'vector signed int'),
              1536: ('vec_subs', _B), 1600: ('vec_subs', _H), 1856: ('vec_subs', _SH),
              324: ('vec_sl', _H), 580: ('vec_sr', _H), 516: ('vec_sr', _B),
              130: ('vec_max', _W), 386: ('vec_max', 'vector signed int'), 642: ('vec_min', _W),
              898: ('vec_min', 'vector signed int')}
LOCALS = 112        # locals start after the linkage area (48) and the parameter save area (64)

SIZES = {'u8': 1, 'u16': 2, 's16': 2, 'u32': 4, 'float': 4, 'void*': 4, 'double': 8, 'u64': 8, 'vec': 16}


def tsize(t):
    """Size of a member type; ('union', types) is a slot read and written
    with several types (a local float set with an integer store of 0)."""
    return max(SIZES[x] for x in t[1]) if isinstance(t, tuple) else SIZES[t]


def member(ctype):
    return 'v_' + ctype.replace('*', 'p')


def struct_decl(tag, by_offset, ptrs=None):
    """struct tag { fields at their offsets }, or None if they overlap, are
    misaligned or lie before the start (negative offsets). ptrs: {offset:
    struct tag} for word fields that point to a known struct."""
    ptrs = ptrs or {}
    out, at = [f'struct {tag} {{'], 0
    for off in sorted(by_offset):
        t = by_offset[off]
        if off < at or off % tsize(t):
            return None
        if off > at:
            out.append(f'    char pad_{at:x}[{off - at}];')
        if isinstance(t, tuple):
            out.append(f'    union {{ {" ".join(f"{x} {member(x)};" for x in t[1])} }} f_{off:x};')
        else:
            out.append(f'    {ptrs[off] + "*" if off in ptrs else t} f_{off:x};')
        at = off + tsize(t)
    out.append('};')
    return '\n'.join(out)


def class_decl(tag, slots, fields, ptrs=None):
    """A class with virtual functions vf0..vfN (the used slots with their
    signatures, the rest as fillers) and its fields after the vtable pointer."""
    ptrs = ptrs or {}
    out = [f'struct {tag} {{']
    for k in range(max(slots) + 1):
        if k in slots:
            rtype, types = slots[k]
            out.append(f'    virtual {rtype} vf{k}({", ".join(types) if types else "void"});')
        else:
            out.append(f'    virtual void vf{k}();')
    at = 4
    for off in sorted(fields):
        t = fields[off]
        if off < at or off % SIZES[t]:
            return None
        if off > at:
            out.append(f'    char pad_{at:x}[{off - at}];')
        out.append(f'    {ptrs[off] + "*" if off in ptrs else t} f_{off:x};')
        at = off + SIZES[t]
    out.append('};')
    return '\n'.join(out)


FLOAT_CONDS = set()     # float comparisons made by condition(): their negation is !(...) (NaN)


def negate(cond):
    if cond.startswith('!(') and cond.endswith(')') and cond[2:-1] in FLOAT_CONDS:
        return cond[2:-1]
    if cond in FLOAT_CONDS and not (' == ' in cond or ' != ' in cond):
        return f'!({cond})'
    flip = {' < ': ' >= ', ' >= ': ' < ', ' > ': ' <= ', ' <= ': ' > ', ' == ': ' != ', ' != ': ' == '}
    for a, b in flip.items():
        if a in cond:
            return cond.replace(a, b, 1)
    return f'!({cond})'


def register_use(w):
    """(GPRs read, GPR written, FPRs read, FPR written, extra GPR written) by
    one instruction, or None if it is not known."""
    op = w >> 26
    rt, ra, rb = (w >> 21) & 31, (w >> 16) & 31, (w >> 11) & 31
    srcs, dst, fsrcs, fdst, extra = [], None, [], None, None
    if op in (8, 12, 13):                      # subfic addic addic.
        srcs, dst = [ra], rt
    elif op in (14, 15):
        srcs, dst = ([ra] if ra else []), rt
    elif op in (24, 25, 26, 27, 28, 29):        # ori oris xori xoris andi. andis.
        srcs, dst = [rt], ra
    elif op in (33, 35, 41, 43) or op == 58 and w & 3 == 1:               # loads with update
        srcs, dst = [ra], rt
        extra = ra
    elif op in (49, 51):
        srcs, fdst, extra = [ra], rt, ra
    elif op in (37, 39, 45, 53, 55):           # stores with update
        srcs = [rt, ra] if op in (37, 39, 45) else [ra]
        if op in (53, 55):
            fsrcs = [rt]
    elif op == 4:                              # vector arithmetic: no GPRs
        pass
    elif op in (32, 34, 40, 42, 58):
        srcs, dst = [ra], rt
    elif op in (48, 50):
        srcs, fdst = [ra], rt
    elif op in (36, 38, 44, 62):
        srcs = [rt, ra]
    elif op in (52, 54):
        srcs, fsrcs = [ra], [rt]
    elif op == 31:
        xo = (w >> 1) & 0x3FF
        if xo in (444, 28, 316, 124, 24, 536, 792, 60, 412, 27, 539, 794, 284, 476):   # or and xor nor slw srw sraw andc orc sld srd srad: rs, rb -> ra
            srcs, dst = [rt, rb], ra
        elif xo in (986, 922, 954, 26, 58, 824, 826, 827):               # extsw extsh extsb cntlzw srawi
            srcs, dst = [rt], ra
        elif xo in (266, 40, 235, 491, 459, 10, 8, 138, 136, 21, 73, 233, 457, 489, 9, 11, 75, 20, 84):
            srcs, dst = [ra, rb], rt
        elif xo in (104, 202, 234, 200, 232):  # neg addze addme subfze subfme
            srcs, dst = [ra], rt
        elif xo in (0, 32):                    # cmp / cmpl
            srcs = [ra, rb]
        elif xo in (339, 19, 371):             # mfspr / mfcr / mftb
            dst = rt
        elif xo in (23, 87, 279, 343, 534):         # indexed loads
            srcs, dst = [ra, rb], rt
        elif xo in (149, 151, 215, 407, 181, 662):            # indexed stores
            srcs = [rt, ra, rb]
        elif xo in (535, 599):                 # indexed float loads
            srcs, fdst = [ra, rb], rt
        elif xo in (663, 727, 983):            # indexed float stores
            srcs, fsrcs = [ra, rb], [rt]
        elif xo in (103, 231, 7, 39, 71, 135, 167, 359, 487, 519, 647, 775, 903, 199, 6, 38):   # vector loads/stores
            srcs = [ra, rb]
        elif xo in (278, 54, 86, 1014, 470, 982, 246):         # cache hints and flushes
            srcs = [ra, rb]
        elif xo in (598, 854):                 # sync, eieio
            pass
        elif xo in (4, 68):                    # tw td
            srcs = [ra, rb]
        elif xo in (150, 214):                 # stwcx. stdcx.
            srcs = [rt, ra, rb]
        elif xo in (467, 144):                 # mtctr / mtspr / mtcrf
            srcs = [rt]
        else:
            return None
    elif op in (21, 30):
        srcs, dst = [rt], ra
    elif op == 7:
        srcs, dst = [ra], rt
    elif op in (59, 63):
        fsrcs, fdst = [ra, rb, (w >> 6) & 31], rt
    elif op in (10, 11):                       # cmpli / cmpi
        srcs = [ra]
    elif op in (16, 18) or op == 19 and (w >> 1) & 0x3FF in (16, 528, 449, 193, 289, 417, 33, 129, 225, 257, 0, 150):
        pass                                   # branches, returns, CR logic: control flow only
    else:
        return None
    return srcs, dst, fsrcs, fdst, extra


def vector_use(w):
    """(AltiVec registers read, written) by one instruction; a call reads its
    vector arguments and may write v0-v19."""
    op, rt, ra, rb, rc, xo = w >> 26, (w >> 21) & 31, (w >> 16) & 31, (w >> 11) & 31, (w >> 6) & 31, (w >> 1) & 0x3FF
    if op == 18 and w & 1 or w == 0x4E800421:
        return set(range(2, 14)), set(range(20))
    if op == 31 and xo in (6, 38, 7, 39, 71, 103, 359, 519, 551, 775, 807):
        return set(), {rt}
    if op == 31 and xo in (135, 167, 199, 231, 487, 647, 679, 903, 935):
        return {rt}, set()
    if op != 4:
        return set(), set()
    x11 = w & 0x7FF
    if x11 in (780, 844, 908):                                       # vspltis*
        return set(), {rt}
    if x11 == 1220 and ra == rb:                                     # vxor v,v,v
        return set(), {rt}
    if w & 0x3F in (42, 43, 46, 47) or 32 <= w & 0x3F <= 43:
        return {ra, rb, rc}, {rt}
    if w & 0x3F == 44:
        return {ra, rb}, {rt}
    if x11 in (524, 588, 652, 10 | 0x140, 330, 266, 394, 458, 522, 586, 650, 714, 778, 842, 906, 970):
        return {rb}, {rt}
    return {ra, rb}, {rt}


def float_use(w):
    """(FPRs read, FPRs written) by one instruction other than a call."""
    op, t, a, b, c = w >> 26, (w >> 21) & 31, (w >> 16) & 31, (w >> 11) & 31, (w >> 6) & 31
    if op in (48, 49, 50, 51):
        return set(), {t}
    if op in (52, 53, 54, 55):
        return {t}, set()
    if op == 31:
        xo = (w >> 1) & 0x3FF
        return (set(), {t}) if xo in (535, 567, 599, 631) else ({t}, set()) if xo in (663, 695, 727, 759, 983) else (set(), set())
    if op in (59, 63):
        xo = (w >> 1) & 0x1F
        if xo in (18, 20, 21):
            return {a, b}, {t}
        if xo == 25:
            return {a, c}, {t}
        if xo in (23, 28, 29, 30, 31):
            return {a, b, c}, {t}
        if xo in (22, 24, 26):
            return {b}, {t}
        if (w >> 1) & 0x3FF in (0, 32):
            return {a, b}, set()
        return {b}, {t}
    return set(), set()


def live_gprs(words, i, through_calls=False):
    """GPRs the straight-line code from word i reads before writing,
    following unconditional branches and calls (a call reads the argument
    registers r3-r10 and clobbers the volatile ones), up to the first
    conditional branch or return."""
    live, written, seen = set(), set(), set()
    n = len(words)
    while 0 <= i < n and i not in seen:
        seen.add(i)
        w = words[i]
        op = w >> 26
        if op == 18 and w & 1:
            live |= set(range(3, 11)) - written
            if not through_calls:
                break
            written |= {0} | set(range(3, 13))         # a call clobbers these; r14-r31 live on
            i += 1
            continue
        if op == 18:
            i += branch_target(0, w) >> 2
            continue
        use = register_use(w)
        if use is None:
            break
        srcs, dst, _, _, extra = use
        live |= {r for r in srcs if r not in written}
        written |= {r for r in (dst, extra) if r is not None}
        if op in (16, 19):
            break
        i += 1
    return live


def result_read(words, i):
    """(r3, f1): whether some path from word i (the one after a call) reads
    the register before writing it, up to the next call or return; None if
    the code can't be followed. Tells an int result from a float one."""
    n, seen, todo, got = len(words), set(), [(i, True, True)], [False, False]
    while todo:
        i, r3, f1 = todo.pop()
        while 0 <= i < n and (r3 or f1) and (i, r3, f1) not in seen:
            seen.add((i, r3, f1))
            w = words[i]
            op = w >> 26
            if op == 18 and w & 1:
                break
            if op == 18:
                i += branch_target(0, w) >> 2
                continue
            use = register_use(w)
            if use is None:
                return None
            srcs, dst, fsrcs, fdst, extra = use
            got[0] |= r3 and 3 in srcs
            got[1] |= f1 and 1 in fsrcs
            r3 = r3 and 3 not in (dst, extra)
            f1 = f1 and fdst != 1
            if op == 16:
                todo.append((i + (s16(w & 0xFFFC) >> 2), r3, f1))
            if op == 19 and (w >> 1) & 0x3FF in (16, 528) and (w >> 21) & 0x14 == 0x14:
                break
            i += 1
    return tuple(got)


def stack_args(words):
    """Integer arguments past the eighth that a function reads from its
    caller's frame (loads at its own frame size + 112 and up), 0 if none."""
    frame = next((-s16(w & 0xFFFC) for w in words[:6] if w >> 26 == 62 and w & 3 == 1 and (w >> 16) & 31 == 1), 0)
    if not frame and any(w >> 26 in (37, 62) and (w >> 21) & 31 == 1 and (w >> 16) & 31 == 1 for w in words):
        return 0                                          # a frame made later or otherwise: not understood
    top = -1
    for w in words:
        op = w >> 26
        if (w >> 16) & 31 != 1:
            continue
        if op in (36, 38, 44, 62, 52, 54) and s16(w & 0xFFFC) >= frame + 112:
            return 0                                      # written: a local of a frame not understood
        if op in (32, 34, 40, 42):
            d = s16(w & 0xFFFF)
        elif op == 58:
            d = s16(w & 0xFFFC)
        else:
            continue
        if d >= frame + 112:
            top = max(top, (d - frame - 112) // 8)
    return top + 1


def outgoing(words):
    """How many arguments past the eighth the function passes on the stack:
    doublewords stored from 112(r1) up that it never reads back nor takes
    the address of (fn_00a548bc: std r4,112(r1) before a call through a
    pointer). 0 if none, or if a call does not follow each store."""
    frame = next((-s16(w & 0xFFFC) for w in words[:12] if w >> 26 == 62 and w & 3 == 1 and (w >> 16) & 31 == 1
                  and (w >> 21) & 31 == 1), 0)
    if not frame:
        return 0
    stores, touched = {}, set()
    for i, w in enumerate(words):
        op, ra = w >> 26, (w >> 16) & 31
        if op == 31 and 1 in (ra, (w >> 11) & 31) and (w >> 1) & 1023 not in (467, 339) and ((w >> 21) & 31) != 1:
            if (w >> 1) & 1023 not in (0, 32):
                touched.add(LOCALS)                         # an indexed access to the frame
        if ra != 1:
            continue
        if op == 62 and w & 3 == 0:
            stores.setdefault(s16(w & 0xFFFC), []).append(i)
        elif op == 62:
            continue
        elif op == 58:
            touched.add(s16(w & 0xFFFC))
        elif op in (14, 15, 24, 21, 30) or 32 <= op <= 55:
            touched.add(s16(w & 0xFFFF) // 8 * 8)
    k = 0
    low = min([d for d in touched if d >= LOCALS], default=frame)
    while LOCALS + 8 * k < min(low, frame) and LOCALS + 8 * k in stores:
        k += 1
    if not k:
        return 0
    calls = [i for i, w in enumerate(words) if w >> 26 == 18 and w & 3 == 1 or w == 0x4E800421]
    first = [stores[LOCALS + 8 * j] for j in range(k)]
    if not calls or any(i > calls[-1] for x in first for i in x) or any(len(x) > len(calls) for x in first):
        return 0
    if any(14 <= (words[i] >> 21) & 31 and i < 12 and not any(
            w >> 26 == 31 and (w >> 1) & 1023 == 444 and (w >> 16) & 31 == (words[i] >> 21) & 31 for w in words[:i])
            for x in first for i in x):
        return 0                                            # a register saved
    return k


class Reads(int):
    """An integer argument count that knows which registers are read: a
    position not read holds a float (fn_00bc36f0(float, int) reads f1, r4)."""
    def __new__(cls, n, regs):
        x = int.__new__(cls, n)
        x.regs = frozenset(regs)
        return x

    def __getnewargs__(self):
        return int(self), self.regs


def reads_before_writes(words):
    """(integer argument count, float argument count, complete) a function
    reads on entry: registers some path reads before writing them, up to the
    first call on that path (a call clobbers argument registers, so they are
    read or saved before it). complete: nothing unknown was met."""
    n = len(words)
    used, fused, seen = set(), set(), set()
    complete = True
    todo = [(0, frozenset(), frozenset())]
    while todo:
        i, written, fwritten = todo.pop()
        written, fwritten = set(written), set(fwritten)
        while 0 <= i < n and i not in seen:
            seen.add(i)
            w = words[i]
            use = register_use(w)
            if use is None:
                complete = False
                break
            srcs, dst, fsrcs, fdst, extra = use
            used |= {r for r in srcs if 3 <= r <= 10 and r not in written}
            fused |= {r for r in fsrcs if 1 <= r <= 13 and r not in fwritten}
            written |= {r for r in (dst, extra) if r is not None}
            if fdst is not None:
                fwritten.add(fdst)
            op = w >> 26
            if op == 18 and w & 1:                 # a call ends this path
                break
            if op == 18:                           # b: follow it
                i += branch_target(0, w) >> 2
                continue
            if op == 16:                           # bc: both ways
                todo.append((i + (s16(w & 0xFFFC) >> 2), frozenset(written), frozenset(fwritten)))
            if op == 19 and (w >> 1) & 0x3FF in (16, 528) and (w >> 21) & 0x14 == 0x14:
                break                              # an unconditional return or indirect jump
            i += 1
    return Reads(max(used) - 2 if used else 0, used), (max(fused) if fused else 0), complete


def returns_this(words, x):
    """Whether x (writing r3 before a return) is `mr r3,rS` of a register that
    only ever holds the incoming r3 (`mr rS,r3`; the epilogue's restore
    aside): a function returning its first argument, which callers that ignore
    the result see as void (fn_0042d104)."""
    if x >> 26 != 31 or (x >> 1) & 0x3FF != 444 or (x >> 21) & 31 != (x >> 11) & 31:
        return False
    rs = (x >> 21) & 31
    copies = 0
    for w in words:
        if w >> 26 == 31 and (w >> 1) & 0x3FF == 444 and (w >> 16) & 31 == rs:
            if (w >> 21) & 31 == 3 and (w >> 11) & 31 == 3:
                copies += 1
                continue
            return False
        if w & 0xFC00FFFF == 0x78000020 and (w >> 16) & 31 == rs and (w >> 21) & 31 == 3:
            copies += 1                                    # clrldi rS,r3,32: a pointer argument
            continue
        if w >> 26 == 58 and (w >> 16) & 31 == 1:          # ld rS,off(r1): a restore
            continue
        use = register_use(w)
        if use is not None and rs in (use[1], use[4]):
            return False
    return copies > 0


def returns_first(words):
    """Whether a leaf function copies its first argument (`mr rS,r3`) and
    then never touches r3 again: it returns that argument, which keeps r3
    live, so the body works on the copy (an operator= returning *this,
    fn_005c5460)."""
    copies = 0
    for w in words:
        if w >> 26 == 18 and w & 1:
            return False
        if w >> 26 == 31 and (w >> 1) & 0x3FF == 444 and (w >> 21) & 31 == 3 and (w >> 11) & 31 == 3:
            if (w >> 16) & 31 == 3:
                return False
            copies += 1
            continue
        use = register_use(w)
        if use is None:
            if w == BLR:
                continue
            return False
        if 3 in use[0] or 3 in (use[1], use[4]):
            return False
    return copies == 1


def varargs_named(words):
    """The named parameter count of a varargs function, None for another:
    its prologue stores the unnamed argument registers rK..r10 to their
    home slots in the caller's parameter area, 8 bytes apart."""
    homes = {}
    for w in words[:24]:
        if w >> 26 == 62 and not w & 3 and (w >> 16) & 31 == 1 and 3 <= (w >> 21) & 31 <= 10:
            homes[(w >> 21) & 31] = s16(w & 0xFFFC)
    if 10 not in homes:
        return None
    k = 10
    while k - 1 in homes and homes[k - 1] == homes[k] - 8:
        k -= 1
    return k - 3


def returns_value(words):
    """Whether a function returns an integer: on some return path r3 is
    written (and not read again) after the last call or branch before the
    blr. A void function leaves r3 alone there."""
    for b, w in enumerate(words):
        if w != BLR:
            continue
        i, read = b - 1, False
        while i >= 0:
            x = words[i]
            if x >> 26 in (16, 18) or x >> 26 == 19:
                break
            use = register_use(x)
            if use is None:
                break
            srcs, dst, _, _, extra = use
            if 3 in (dst, extra):
                if not read and not returns_this(words, x):
                    return True
                break
            if 3 in srcs:
                read = True
            i -= 1
    return False


VALUED_CALLEES = True
# A leaf that copies r3 and never touches it again returns its first
# argument (returns_first).
RETURN_FIRST = True
# A TOC slot loaded again after a call (rather than kept in a saved
# register) was a different symbol in the source: the linker merges TOC
# entries of symbols at one address (fn_00f45b24: a vtable passed to a
# registration call, then stored; 121 static initializers).
TOC_RELOAD_ALIAS = True


def toc_generations(words):
    """{index: n} for a word-sized TOC load (lwz rX,d(r2)) that loads
    its slot again after a call since the slot's previous load (n > 0)."""
    last, calls, out = {}, 0, {}
    for i, w in enumerate(words):
        if w >> 26 == 18 and w & 1:
            calls += 1
        elif w >> 26 == 32 and (w >> 16) & 31 == 2:
            d = w & 0xFFFF
            d -= (d & 0x8000) << 1
            if d in last:
                gen, seen = last[d]
                if seen != calls:
                    gen += 1
                    out[i] = gen
                elif gen:
                    out[i] = gen
                last[d] = (gen, calls)
            else:
                last[d] = (0, calls)
    return out
# A call of a varargs function passes the named arguments and the argument
# registers the caller set from r3 on without a gap: the callee reads all of
# r3-r10, so its count says nothing (fn_008f90e8, fn_00655494).
VARARGS_CALLS = True
VARARGS = {}
HOLD_ADDRESSES = True
# A value read from memory before an early return's branch and still used on
# the path that goes on is held in a variable before the `if`: GCC does not
# move loads above a branch at -O2, so the source read it there
# (fn_00921164).
HOLD_BEFORE_RETURN = True
# Values read from memory before a loop that calls are held before it: the
# call may change memory, so GCC cannot move the load out of the loop and the
# source read it before (fn_00b59db8, fn_006d695c).
HOLD_BEFORE_LOOPS = True
CR_STORED = True
# Calls with more than eight integer arguments: the ninth on are stored to
# the outgoing area at 112(r1), 120(r1), ... and the locals start after it
# (static initializers, fn_00f5c1ec).
OUTGOING = True                         # arguments past the eighth to a callee that does not show it reads them
STACK_ARGS = True
# The same for a member's address computed before a branch, and for any
# if (not only an early return): `T* p = &a0->m; if (g) { f(p); g(p + 8); }`
# (fn_00063038 and its group: a copy of a0 in r11, the address after it).
HOLD_ADDRESSES_BEFORE_BRANCH = True
# Values read from memory before an if's test and used only inside it were
# read before the if in the source (fn_0070d168: `v0 = a3->f_194;`).
HOLD_LOADS_BEFORE_IF = True


def loaded_address(v):
    """Whether v is a member address off a pointer read from memory
    (&a1->f_0->f_18): the original keeps it in a saved register across a call
    rather than reading the pointer again."""
    if v.ctype != 'addr' and not address_text(v.text):
        return False
    m = re.fullmatch(r'\(&\(?(.*?)\)?->f_\w+\)', v.text)
    return bool(m) and re.search(r'->|FIELD\(|\[', m.group(1)) is not None
RETURNS = None      # target -> whether the callee returns an integer (set by arity_finder)


# FLOAT_RESULT: lift every return as returning f1 (a parameter, a call's float
# result or a loaded value). For functions where some return path sets f1 but
# r3 looks like the result (fn_00317494, fn_00426f34): FLOAT_HINT says which
# addresses have such a path. forms.relifts asks for that version.
FLOAT_RESULT = False
FLOAT_HINT = {}


class Lifter:
    def __init__(self, address, words, arity, preset=None, layouts=None, poly=None):
        self.address, self.words, self.arity = address, words, arity
        self.vslots = vector_slots(address, words) if VECTOR_SLOTS else {}
        self.vconst = vector_constants(address, words) if VEC_LIB else {}
        self.vpairs = {}
        self.vslot = {}                                    # store index -> the vector or float stored
        self.visited = set()                               # blocks lifted (run checks that none was lost)
        self.stackvals = {}               # outgoing stack arguments: frame offset -> value
        self.preset = preset or {}
        self.layouts = layouts or {}      # access path -> {offset: type} (second pass)
        self.poly = poly or set()         # argument registers known (earlier pass) to be polymorphic
        # Offset-0 words are read as vtable pointers only where the function
        # makes an indirect call; elsewhere they are ordinary fields.
        self.virtual = 0x4E800421 in words
        self.returns_first = RETURN_FIRST and returns_first(words)
        self.toc_gens = toc_generations(words) if TOC_RELOAD_ALIAS else {}
        self.access = defaultdict(set)    # access path -> {(offset, type)} (first pass)
        self.addressed = defaultdict(set) # access path -> offsets whose address is taken
        self.static = {}                  # callees called without a TOC slot: static in this file
        self.pclob = set()
        self.vhomes = {}                  # home slots of vector parameters: offset -> name
        self.homes = set()                # parameter registers stored to their home slots
        self.byval = byval_groups(words)  # first register -> registers of a struct passed by value
        self.byval_of = {r: k for k, n in self.byval.items() for r in range(k, k + n)}
        self.bv_fields = {}               # struct passed by value: first register -> {offset: type}
        self.gpr = _Regs({r: None for r in range(32)})
        self.gpr.owner = self
        self.fpr = {r: None for r in range(32)}
        self.args, self.fargs = {}, {}
        self.read_args = set()            # integer parameter registers the code reads
        self.vr = {r: None for r in range(32)}   # AltiVec registers
        self.vargs = {}                   # vector parameters (v2, v3, ...)
        self.vfresh = set()               # vector registers written since the last call
        self.vsaves = set()               # frame offsets (as text) of saved vector registers
        self.crbits = {}                  # condition bit -> combined comparison (cror/crnor)
        self.outlined_ret = {}            # index of a b from an out-of-line loop block -> its target in the loop
        self.outlined_regions = {}        # loop header -> [(start, end)] of its out-of-line blocks
        self.stmts, self.calls, self.globals = [], {}, {}
        self.fresh = set()
        self.compared = set()             # argument registers last read by a compare (not arguments)
        self.goto_exits = set()           # blocks after a loop that jumps out of it reach (GOTOS)
        self.doms = None
        self.landed = {}
        self.gotos = {}                   # block: [(state, statements)] of the jumps there so far
        self.cr = {}                      # condition field -> (lhs, rhs, 'signed'|'unsigned'|'pointer')
        self.ctr = None                   # value moved to CTR (mtctr)
        self.bdz_counters = []            # counters of enclosing loops left by a bdz
        self._flive = None
        self.fgone = set()                # FPRs whose value was lost at a join or loop: no parameters
        self.ffresh = set()               # float argument registers written since the last call
        self.loops = {}                   # loop header index -> latch index (the last back edge)
        self.in_loop = []                 # headers of the loops being lifted
        self.loop_vars = []               # per loop: register -> its variable
        self.loop_exits = []              # per loop: how many break/continue/return statements
        self.latch_cond = None
        self.loop_broke = False
        self.while_entry = {}             # test block -> header, for loops entered by a jump to their test
        self.return_exits = set()
        self.back_returns = set()         # targets of backward branches that are not loops
        self.active_paths = set()         # return paths being lifted (guards against cycles)
        self.made_call = False            # a call has clobbered r3-r12 somewhere before
        self.bfresh = set()               # argument registers written since the last loop boundary
        self.local_refs = 0               # uses of the frame's locals (one struct l)
        self.tls = {}                     # thread-pointer offset -> name of a __thread variable
        self.tails = set()                # indexes of tail calls (b to another function)
        self.budget = 16 * len(words)     # instructions step() may execute in total
        self.noreturn = set()             # callees that never return (the function ends in a call)
        self.data = set()                 # word indexes holding jump tables
        self.switches = {}                # bctr index -> case targets (word indexes)
        self.switch_index = {}            # rlwinm index -> its switch's bctr: the switch value
        self.switch_values = {}           # bctr index -> the switch value
        self.switch_blocks = {}           # start of the block ending in a switch's bctr -> the bctr
        self.slots = {}                   # stack offset -> (kind, value): int/float conversions go through memory         # blocks outside a loop that only lead to a return
        self.polymorphic = set()          # argument registers whose offset-0 word is a vptr
        self.vclasses = {}                # class tag -> {slot: (rtype, [types])}
        self.vars = []                    # merge variables: (type, name)
        self.returns = []                 # one dict per return statement
        self.ended = False                # the current path has returned

    def tag(self, path):
        """Struct name for an access path."""
        if path[0] == 'l':
            parts = ['l']
        elif path[0] in ('g', 't'):
            d, gen = path[1] if isinstance(path[1], tuple) else (path[1], 0)
            parts = [(f'{path[0]}{d:x}' if d >= 0 else f'{path[0]}m{-d:x}') + (f'_{gen}' if gen else '')]
        else:
            parts = [f'a{path[0] - 3}']
        parts += [f'{d:x}' if d >= 0 else f'm{-d:x}' for d in path[2 if path[0] in ('g', 't') else 1:]]
        return f'unk_{self.address:08x}_' + '_'.join(parts)

    def pointer_fields(self, path):
        """{offset: tag} for the word fields of path that point to structs."""
        return {d: self.tag(path + (d,)) for d, t in self.layouts.get(path, {}).items()
                if t == 'u32' and path + (d,) in self.layouts}

    def param(self, k):
        for j in range(3, k + 1):
            if j not in self.args:
                v = Value(f'a{j - 3}', self.preset.get(j, 'int'))
                v.path = (j,)
                self.args[j] = v
                if j <= 10 and self.gpr[j] is None:
                    self.gpr[j] = v

    def reg(self, r):
        v = self.gpr[r]
        if v is None:
            if 3 <= r <= 10 and r not in self.args:
                self.param(r)
                self.read_args.add(r)
                return self.gpr[r]
            if r in self.args and r not in self.pclob:
                # A parameter first read on another path: this path's state
                # was saved before it was (fn_009abed4).
                self.read_args.add(r)
                return self.args[r]
            if r == 2:
                v = Value('TOC', 'toc')
                v.toc_off = 0
                return v
            if r == 1:
                return Value('/*frame*/', 'frame')
            if r == 13:
                return Value('/*thread pointer*/', 'tls')
            raise Fail(f'r{r} read before it is set')
        if v.call is not None:
            v.call['used'] = True
        for k, a in self.args.items():
            if v is a:
                self.read_args.add(k)
        return v

    def vreg(self, r):
        v = self.vr[r]
        if v is None:
            if 2 <= r <= 13 and r not in self.vargs:
                for j in range(2, r + 1):
                    if j not in self.vargs:
                        self.vargs[j] = Value(f'q{j - 2}', 'vec')
                        if self.vr[j] is None:
                            self.vr[j] = self.vargs[j]
                return self.vr[r]
            if r not in self.vargs and (r >= 20 or not self.made_call) and getattr(self, 'uninit', None) is None:   # an unset local, one element of it set next (fn_0057882c)
                self.uninit = Value(f'v{len(self.vars)}', 'vec')
                self.vars.append(('vector float', self.uninit.text))
            if r not in self.vargs and (r >= 20 or not self.made_call):
                return self.uninit
            raise Fail(f'v{r} read before it is set')
        if v.call is not None:
            v.call['used'] = True
        return v

    def vset(self, r, v):
        if VEC_LIB and getattr(v, 'element', None) is None and v.ctype == 'vec' and not VEC_SIMPLE.fullmatch(v.text):
            name = f'v{len(self.vars)}'                      # each in a variable; tidy_vectors() drops and joins them
            self.vars.append(('vector float', name))
            self.stmts.append(f'{name} = {v.text};')
            node, v = v.node, Value(name, 'vec')
            v.node = node
            self.vr[r] = v
            self.vfresh.add(r)
            return
        if len(v.text) > VEC_LONG and 'vec_' in v.text and getattr(v, 'element', None) is None:                 # a long one in a variable: nested copies grow without end
            name = f'v{len(self.vars)}'
            self.vars.append(('vector float', name))
            self.stmts.append(f'{name} = {v.text};')
            v = Value(name, 'vec')
        self.vr[r] = v
        self.vfresh.add(r)

    def vector_address(self, ra, rb):
        """(base, offset) for an indexed vector access: a constant index
        becomes a field offset."""
        if ra == 0:
            return self.reg(rb), 0
        a, b = self.reg(ra), self.reg(rb)
        for base, index in ((a, b), (b, a)):
            if re.fullmatch(r'-?\d+', index.text):
                return base, int(index.text)
        return self.sum(a, b), 0

    def element_address(self, base, off):
        """The float* of a vector element access at off(base)."""
        if base.ctype == 'frame' or getattr(base, 'local_off', None) is not None:
            return f'(float*)(&{self.field("float", base, off).text})'
        self.pointer(base)
        return f'(float*)((char*){paren(base)} + {off})' if off else f'(float*)({base.text})'

    def vector_lib(self, w):
        """A vector operation in VEC_LIB mode: with the operation remembered,
        so that a helper of wkc2_vmath.h can take the place of a group."""
        op = vmath.decode(w)
        if op is None or op[0] == 'sld0' and op[1][0] == op[1][1] and not self.inserts((w >> 21) & 31):
            self.vector_op(w)
            return
        name, regs = op
        kids = tuple(self.vreg(r) if isinstance(r, int) else r[0] for r in regs)
        self.vector_op(w)
        vd = (w >> 21) & 31
        v = self.vr[vd]
        if v is None or getattr(v, 'element', None) is not None:
            return
        v.node = (name,) + kids
        found = vmath.fold(v)
        if not found:
            return
        helper, args = found
        text = ', '.join(a.text for a in args)
        if helper in vmath.PARTS:                              # one of two results
            helper, part = vmath.PARTS[helper]
            key = (helper,) + tuple(id(a) for a in args)
            pair = self.vpairs.get(key)
            if pair is None or pair[2] is not self.stmts:
                names = []
                for _ in range(sum(h == helper for h, _ in vmath.PARTS.values())):
                    names.append(f'v{len(self.vars)}')
                    self.vars.append(('vector float', names[-1]))
                pair = self.vpairs[key] = (names, args, self.stmts)
                self.stmts.append(f'{helper}({text}, ' + ', '.join('&' + x for x in names) + ');')
            self.stmts.append(f'{v.text} = {pair[0][part]};')
        else:
            if self.stmts and isinstance(self.stmts[-1], str) and self.stmts[-1].startswith(f'{v.text} = '):
                self.stmts.pop()
            self.stmts.append(f'{v.text} = {helper}({text});')
        self.vlib = True
        v.node = (found[0],) + tuple(args)

    def inserts(self, vd):
        """Is the vector now set in vd the first step of setting element 0,
        rotated by 0, a new element shifted in, rotated by 12 (fn_00819838)?"""
        for w in self.words[getattr(self, 'cur', -2) + 1:][:12] if hasattr(self, 'cur') else ():
            if w >> 26 != 4:
                if w >> 26 in (16, 18, 19):
                    return False
                continue
            if w & 63 == 44 and (w >> 16) & 31 == vd and (w >> 11) & 31 != vd:
                return (w >> 6) & 15 == 4
            if (w >> 21) & 31 == vd or (w >> 16) & 31 == vd or (w >> 11) & 31 == vd:
                return False
        return False

    def vector_op(self, w):
        vd, va, vb, vc = (w >> 21) & 31, (w >> 16) & 31, (w >> 11) & 31, (w >> 6) & 31
        x11, x6 = w & 0x7FF, w & 0x3F
        if x11 == 1156 and va == vb:                               # vor: a copy
            self.vset(vd, self.vreg(va))
            return
        if x11 == 1220 and va == vb:                               # vxor v,v,v: zero
            self.vset(vd, Value('(vector float){0, 0, 0, 0}', 'vec'))
            return
        binary = {10: 'vec_add', 74: 'vec_sub', 1220: 'vec_xor', 1156: 'vec_or', 1028: 'vec_and',
                  1092: 'vec_andc', 1034: 'vec_max', 1098: 'vec_min', 140: 'vec_mergeh', 396: 'vec_mergel'}
        if x11 in binary:
            self.vset(vd, Value(f'{binary[x11]}({self.vreg(va).text}, {self.vreg(vb).text})', 'vec'))
            return
        # Integer views of the operands; a compare gives a mask.
        VI, VU = '(vector signed int)', '(vector unsigned int)'
        typed = {198: ('vec_cmpeq', '', 1), 710: ('vec_cmpgt', '', 1), 454: ('vec_cmpge', '', 1), 134: ('vec_cmpeq', VI, 1),
                 902: ('vec_cmpgt', VI, 1), 646: ('vec_cmpgt', VU, 1), 128: ('vec_add', VI, 1), 1152: ('vec_sub', VI, 1),
                 388: ('vec_sl', VU, 1), 644: ('vec_sr', VU, 1), 900: ('vec_sra', VI, 1), 260: ('vec_sl', '(vector unsigned short)', 1)}
        if x11 in typed:
            f, t, _ = typed[x11]
            a_, b_ = self.vreg(va), self.vreg(vb)
            second = VU if f in ('vec_sl', 'vec_sr', 'vec_sra') and x11 != 260 else t
            self.vset(vd, Value(f'(vector float){f}({t}({a_.text}), {second}({b_.text}))' if t
                                else f'(vector float){f}({a_.text}, {b_.text})', 'vec'))
            return
        if x11 in VECTOR_INT:                                      # on bytes and half words
            f, t = VECTOR_INT[x11]
            self.vset(vd, Value(f'(vector float){f}(({t})({self.vreg(va).text}), ({t})({self.vreg(vb).text}))', 'vec'))
            return
        if x11 in (524, 588):                                      # vspltb / vsplth vD,vB,imm
            t = 'vector unsigned char' if x11 == 524 else 'vector unsigned short'
            self.vset(vd, Value(f'(vector float)vec_splat(({t})({self.vreg(vb).text}), {va & (15 if x11 == 524 else 7)})', 'vec'))
            return
        if x11 in (780, 844):                                      # vspltisb / vspltish vD,simm
            imm = va - 32 if va & 16 else va
            self.vset(vd, Value(f'(vector float)vec_splat_s{8 if x11 == 780 else 16}({imm})', 'vec'))
            return
        if x11 in (842, 778):                                      # vcfsx / vcfux vD,vB,uimm
            self.vset(vd, Value(f'vec_ctf({VI if x11 == 842 else VU}({self.vreg(vb).text}), {va})', 'vec'))
            return
        if x11 in (970, 906):                                      # vctsxs / vctuxs
            self.vset(vd, Value(f'(vector float)vec_ct{"s" if x11 == 970 else "u"}({self.vreg(vb).text}, {va})', 'vec'))
            return
        dots = {1734: ('gt', ''), 1478: ('ge', ''), 1222: ('eq', ''), 1158: ('eq', VI), 1926: ('gt', VI), 1670: ('gt', VU)}
        if x11 in dots:                                            # vcmpxx.: vec_all_xx / vec_any_xx
            f, t = dots[x11]
            pair = f'({t}({self.vreg(va).text}), {t}({self.vreg(vb).text}))' if t \
                else f'(({self.vreg(va).text}), ({self.vreg(vb).text}))'
            self.cr[6] = (f, pair, 'vector')
            self.vr[vd] = None
            return
        if x11 == 1284 and va == vb:                               # vnor v,a,a: not
            self.vset(vd, Value(f'vec_nor({self.vreg(va).text}, {self.vreg(va).text})', 'vec'))
            return
        unary = {330: 'vec_rsqrte', 266: 'vec_re'}
        if x11 in unary:
            self.vset(vd, Value(f'{unary[x11]}({self.vreg(vb).text})', 'vec'))
            return
        if x11 == 652 and getattr(self.vreg(vb), 'element', None) is not None and va & 3 == 0:
            x = self.vreg(vb).element.text                         # a float in all four elements
            self.vset(vd, Value(f'vsplat({x})', 'vec'))
            return
        if x11 == 652:                                             # vspltw vD,vB,imm
            self.vset(vd, Value(f'vec_splat({self.vreg(vb).text}, {va & 3})', 'vec'))
            return
        if x11 == 908:                                             # vspltisw vD,simm
            imm = va - 32 if va & 16 else va
            self.vset(vd, Value(f'(vector float)vec_splat_s32({imm})', 'vec'))
            return
        if x6 == 46:                                               # vmaddfp vD = vA * vC + vB
            self.vset(vd, Value(f'vec_madd({self.vreg(va).text}, {self.vreg(vc).text}, {self.vreg(vb).text})', 'vec'))
            return
        if x6 == 47:                                               # vnmsubfp vD = -(vA * vC - vB)
            self.vset(vd, Value(f'vec_nmsub({self.vreg(va).text}, {self.vreg(vc).text}, {self.vreg(vb).text})', 'vec'))
            return
        if x6 == 42:                                               # vsel
            self.vset(vd, Value(f'vec_sel({self.vreg(va).text}, {self.vreg(vb).text}, '
                                f'(vector unsigned int)({self.vreg(vc).text}))', 'vec'))
            return
        if x6 == 43:                                               # vperm
            self.vset(vd, Value(f'vec_perm({self.vreg(va).text}, {self.vreg(vb).text}, '
                                f'(vector unsigned char)({self.vreg(vc).text}))', 'vec'))
            return
        if x6 == 44:                                               # vsldoi vD,vA,vB,sh
            v = self.vreg(va)
            if va == vb and vc & 15 == 0 and not self.inserts(vd):  # how GCC writes a register copy
                self.vset(vd, v)
                return
            if va == vb and 'vec_' in v.text:                      # used twice: once in a variable (fn_004105f8)
                name = f'v{len(self.vars)}'
                self.vars.append(('vector float', name))
                self.stmts.append(f'{name} = {v.text};')
                for r in range(32):
                    if self.vr[r] is v:
                        self.vr[r] = Value(name, 'vec')
            self.vset(vd, Value(f'vec_sld({self.vreg(va).text}, {self.vreg(vb).text}, {vc & 15})', 'vec'))
            return
        raise Fail(f'vector op {x11}')

    def freg(self, r):
        v = self.fpr[r]
        if v is None:
            if 1 <= r <= 13 and r not in self.fargs and r not in self.fgone:
                for j in range(1, r + 1):
                    if j not in self.fargs:
                        self.fargs[j] = Value(f'f{j - 1}', 'float')
                        if self.fpr[j] is None:
                            self.fpr[j] = self.fargs[j]
                return self.fpr[r]
            raise Fail(f'f{r} read before it is set')
        if v.call is not None:
            v.call['used'] = True
            if getattr(v, 'float_result', False):
                v.call['type'] = 'float'
        return v

    def set(self, r, v):
        self.gpr[r] = v
        self.compared.discard(r)
        if 3 <= r <= 10:
            self.fresh.add(r)
            self.bfresh.add(r)

    def pointer(self, v):
        if v.ctype == 'toc':
            raise Fail('TOC as a base')
        if getattr(v, 'wide', False):
            return v
        if v.ctype not in ('ptr', 'addr', 'gaddr'):
            v.ctype = 'ptr'
            if v.call is not None:
                v.call['type'] = 'void*'
        if v.origin is not None:
            self.pointer(v.origin)
        return v

    def address_of_global(self, d):
        gen = self.toc_gens.get(getattr(self, 'cur', None))
        if gen and ('g', d) not in self.layouts:
            d = (d, gen)
        if d not in self.globals:
            self.globals[d] = f'g_{self.address:08x}_{len(self.globals)}'
        typed = ('g', d) in self.layouts
        v = Value(f'(&{self.globals[d]})' if typed else self.globals[d], 'gaddr')
        v.path = ('g', d)
        return v

    def address_of_tls(self, off):
        """A __thread variable defined in this file (GCC then addresses it
        with addis/addi from r13, like the game)."""
        if off not in self.tls:
            self.tls[off] = f'tls_{self.address:08x}_{len(self.tls)}'
        typed = ('t', off) in self.layouts
        v = Value(f'(&{self.tls[off]})' if typed else self.tls[off], 'gaddr')
        v.path = ('t', off)
        return v

    def local_address(self, off):
        """&l (off 0), &l.f_off, or a byte address inside the locals."""
        if off < 0:                                     # below the locals: a base for an index (fn_005cd418)
            v = Value('/*frame*/', 'frame')
            v.fbias = off + self.locals_base
            return v
        self.local_refs += 1
        layout = self.layouts.get(('l',), {})
        if off == 0:
            v = Value('(&l)', 'gaddr')
            v.path = ('l',)
        elif off in layout:
            v = Value(f'(&l.f_{off:x})', 'gaddr')
        else:
            v = Value(f'((char*)&l + {off})', 'gaddr')
        v.local_off = off
        return v

    def indexed_local(self, base, index, bias):
        """An address in the frame plus an index: an element of a local array."""
        off = bias - self.locals_base
        self.local_refs += 1
        v = Value(f'(char*)&l + (int)({index.text})' + (f' + {off}' if off else ''), 'addr', 1)
        v.fidx = (index, bias)
        return v

    def field(self, ctype, base, d):
        if base.ctype == 'redzone':
            raise Fail('red zone access')
        if getattr(base, 'fidx', None) is not None:
            index, bias = base.fidx
            if d + bias < self.locals_base:
                raise Fail('frame access in the linkage area')
            return Value(f'FIELD({ctype}, (char*)&l + (int)({index.text}), {d + bias - self.locals_base})', ctype)
        d += getattr(base, 'fbias', 0)
        # An access through a member's address is an access to the containing
        # object at the summed offset.
        if getattr(base, 'flat', None) is not None:
            parent, off = base.flat
            return self.field(ctype, parent, off + d)
        if getattr(base, 'local_off', None) and base.local_off > 0:
            return self.field(ctype, Value('/*frame*/', 'frame'), self.locals_base + base.local_off + d)
        if base.ctype == 'frame' and ctype == 'float' and self.slots.get(d, ('',))[0] == 'vext':
            return Value(f'vec_extract({self.slots[d][1].text}, {d % 16 // 4})', ctype)
        if base.ctype == 'frame' and d < 0:                          # red zone: part of a conversion
            for k, t in ((0, 'int'), (2, 'u16'), (3, 'u8')):
                slot = self.slots.get(d - k)
                if slot is not None and slot[0] == 'fctiw' and SIZES.get(ctype, 4) == 4 - k:
                    v = Value(f'({t})({slot[1].text})' if k else f'(int)({slot[1].text})', ctype)
                    v.conv = True
                    return v
            raise Fail('red zone access')
        if base.ctype == 'frame':                                    # a local variable
            for k, t, types in ((2, 'short', ('u16', 's16', 'short')), (3, 'u8', ('u8', 's8', 'char'))):
                slot = self.slots.get(d - k, (None,))                # the low half or byte of a converted float (fn_003e38f8)
                if slot[0] == 'fctiw' and ctype in types:
                    v = Value(f'({t if k == 2 else ctype})({slot[1].text})', ctype)
                    v.conv = True
                    return v
            off = d - self.locals_base
            home = next((h for h in self.vhomes if h <= d < h + 16), None)
            if home is not None:                                     # a vector parameter's memory
                return Value(f'FIELD({ctype}, &{self.vhomes[home]}, {d - home})', ctype)
            if off < 0 and not self.byval:
                raise Fail('frame access in the linkage area')
            if self.byval and d >= (self.frame_size() or 0) + 48:   # a struct passed by value
                j = 3 + (d - (self.frame_size() or 0) - 48) // 8
                k = self.byval_of.get(j)
                if k is None:
                    raise Fail('parameter home slot')
                self.param(k + self.byval[k] - 1)
                self.read_args.add(k)
                off = d - (self.frame_size() or 0) - 48 - 8 * (k - 3)
                fields = self.bv_fields.setdefault(k, {})
                if fields.setdefault(off, ctype) != ctype:
                    raise Fail('struct by value field with two types')
                return Value(f'a{k - 3}.f_{off:x}', ctype)
            if self.homes and d >= (self.frame_size() or 0):
                raise Fail('parameter home slot')                    # a struct passed by value
            if off < 0:
                raise Fail('frame access in the linkage area')
            self.local_refs += 1
            self.access[('l',)].add((off, ctype))
            t = self.layouts.get(('l',), {}).get(off)
            if t == ctype:
                return Value(f'l.f_{off:x}', ctype)
            if isinstance(t, tuple) and ctype in t[1]:
                return Value(f'l.f_{off:x}.{member(ctype)}', ctype)
            return Value(f'FIELD({ctype}, &l, {off})', ctype)
        if base.ctype == 'toc':
            if ctype in ('float', 'double') and CONSTANTS is not None:   # a literal kept in the TOC
                value = CONSTANTS(self.address, d + getattr(base, 'toc_off', 0), ctype)
                if value is None:
                    raise Fail('TOC constant')
                return Value(value, ctype)
            if ctype != 'u32':
                raise Fail('non-word TOC load')
            return self.address_of_global(d + getattr(base, 'toc_off', 0))
        if self.virtual and base.vt is not None and base.vt[0] == 'vptr' and ctype == 'u32' and d % 4 == 0 and d >= 0:
            obj = base.vt[1]
            for k, arg in self.args.items():
                if obj is arg:
                    self.polymorphic.add(k)
                    self.access[(k,)].discard((0, 'u32'))
            return Value(f'/*vtable slot {d // 4}*/', 'u32', vt=('slot', obj, d // 4))
        if base.vt is not None and base.vt[0] == 'slot' and base.vt[2] == 0 and ctype == 'u32' and d % 4 == 0 \
                and d > 4 and self.virtual:
            # Read as obj's vtable, but it was a member object: its own vtable, slot d / 4.
            obj = base.vt[1]
            for k, arg in self.args.items():
                if obj is arg:
                    self.polymorphic.discard(k)
                    self.access[(k,)].add((0, 'u32'))
            member_ = Value(f'FIELD(u32, {obj.text}, 0)', 'u32')
            return Value(f'/*vtable slot {d // 4}*/', 'u32', vt=('slot', member_, d // 4))
        if base.vt is not None and base.vt[0] == 'slot' and ctype == 'u32' and d in (0, 4):
            return Value('/*virtual*/', 'u32', vt=('code' if d == 0 else 'toc',) + base.vt[1:])
        self.pointer(base)
        path = getattr(base, 'path', None)
        guess = self.virtual and (not NO_VPTR_GUESS or getattr(self, 'cur', -1) in vtable_loads(self.words))
        if path is not None and not (d == 0 and ctype == 'u32' and (guess or len(path) == 1 and path[0] in self.poly)):
            self.access[path].add((d, ctype))
            if self.layouts.get(path, {}).get(d) == ctype:
                v = Value(f'{base.text}->f_{d:x}' if d >= 0 else f'{base.text}->f_m{-d:x}', ctype)
                if ctype == 'u32':
                    v.path = path + (d,)
                    if v.path in self.layouts:
                        v.ctype = 'ptr'
                        v.cast = self.tag(v.path) + '*'   # stores need this type
                return v
            if ctype == 'u32':
                v = Value(f'FIELD({ctype}, {base.text}, {d})', ctype)
                v.path = path + (d,)
                return v
        if getattr(base, 'ivbase', None) is not None:                # element of an array: base, offset + i * stride
            p_, i_ = base.ivbase
            return Value(f'FIELD({ctype}, (char*){paren(p_)}, {d} + {i_.text})', ctype)
        if getattr(base, 'iv', None) is not None:
            raise Fail('induction variable as an address')
        for k, arg in self.args.items():
            if base is arg:
                if d == 0 and ctype == 'u32' and k in self.poly:
                    return Value(f'FIELD(u32, {base.text}, 0)', 'u32', vt=('vptr', base))
        if guess and d == 0 and ctype == 'u32':
            return Value(f'FIELD({ctype}, {base.text}, {d})', ctype, vt=('vptr', base))
        size = SIZES.get(ctype, 4)
        if getattr(base, 'member', False) and d >= 0 and d % size == 0:
            # Through an embedded sub-object's address: indexed, not char*
            # arithmetic, or GCC's alias analysis orders the stores otherwise
            # (it keeps the sub-object in a register of its own, as the game).
            return Value(f'(({ctype}*){base.text})[{d // size}]', ctype)
        return Value(f'FIELD({ctype}, {base.text}, {d})', ctype)

    def run(self):
        """Lift the function's forward-only control flow into nested ifs."""
        w = self.words
        n = len(w)
        leaders = {0}
        back = []                                          # backward branches: (source, target)
        for i, x in enumerate(w):
            if i in self.data:                             # a jump table, not code
                continue
            op = x >> 26
            if op == 16:                                   # bc
                t = i + (s16(x & 0xFFFC) >> 2)
                if x & 3 or t > n or t < 0:
                    raise Fail('absolute, linked or outside conditional branch')
                if t <= i:                                 # a back edge to the header t
                    back.append((i, t))
                leaders |= {t, i + 1}
            elif op == 18 and not x & 1:                   # b (not bl)
                t = i + ((branch_target(0, x)) >> 2)
                if x & 2:
                    raise Fail('absolute branch')
                if t >= n or t < 0:                        # a tail call: return f(...)
                    self.tails.add(i)
                    leaders.add(i + 1)
                    continue
                if t <= i:
                    back.append((i, t))
                leaders |= {t, i + 1}
            elif op == 19:
                xo = (x >> 1) & 0x3FF
                if x == 0x4E800421:                       # bctrl: a call, handled by step()
                    continue
                if x == 0x4E800420:                       # bctr: a switch's jump table
                    targets = self.jump_table(i)
                    leaders |= set(targets) | {i + 1, i + 1 + len(targets)}
                    continue
                if xo in (449, 33):                       # cror / crnor: combine comparison bits
                    continue
                if xo in (150, 0):                        # isync, mcrf
                    continue
                if xo != 16 or x & 1:
                    raise Fail('indirect branch')
                leaders.add(i + 1)
        self.leaders = sorted(l for l in leaders if l < n)
        self.switch_blocks = {self.block_start(i): i for i in self.switches}
        # A backward branch is a loop only if its target leads back to it.
        # Otherwise GCC placed a shared tail (often the epilogue) earlier and
        # jumps back to it: lift that as the path it is.
        # A backward branch from a block placed after a loop's latch into that
        # loop is not a loop of its own: GCC moved part of the loop body (an
        # if's then-block) out of line, and it jumps back.
        cyclic = [(i, t) for i, t in back if self.block_start(i) in self.reach_all(t)]
        for i, t in cyclic:                                # only between real loops
            if any(h < t <= i2 < i for i2, h in cyclic if (i2, h) != (i, t)):
                self.outlined_ret[i] = t
        for i, t in back:
            if i in self.outlined_ret:
                continue
            if self.block_start(i) in self.reach_all(t):
                self.loops[t] = max(self.loops.get(t, i), i)
            else:
                self.back_returns.add(t)
        for h, l in self.loops.items():
            latch_block = self.leaders[bisect.bisect_right(self.leaders, l) - 1]
            for j in range(h, l + 1):                      # exits: the block after the loop, or a return path
                if j in self.data:
                    continue
                x = w[j]
                t = None
                if x >> 26 == 16:
                    t = j + (s16(x & 0xFFFC) >> 2)
                elif x >> 26 == 18 and not x & 1:
                    t = j + (branch_target(0, x) >> 2)
                if t is None or h <= t <= l + 1 or t in self.back_returns or j in self.tails:
                    continue
                outlined = [i for i, t2 in self.outlined_ret.items() if t <= i and h <= t2 <= l and t > l]
                if outlined:                                   # into an out-of-line part of the body
                    self.outlined_regions.setdefault(h, []).append((t, max(outlined) + 1))
                    continue
                if t > l + 1 and self.only_returns(t) and not any(
                        h2 <= x_ <= l2 for x_ in self.successors(t) for h2, l2 in self.loops.items()):
                    self.return_exits.add(t)
                    continue
                if t > l + 1 and GOTOS:
                    self.goto_exits.add(t)
                    continue
                raise Fail('branch out of a loop body')
            for j in range(0, h):                          # the way in: the header, or a jump to the test
                if j in self.data:
                    continue
                x = w[j]
                t = None
                if x >> 26 == 16:
                    t = j + (s16(x & 0xFFFC) >> 2)
                elif x >> 26 == 18 and not x & 1:
                    t = j + (branch_target(0, x) >> 2)
                if t is None or not h < t <= l or t in self.back_returns:
                    continue
                if x >> 26 == 18 and j == h - 1 and t == latch_block and w[l] >> 26 == 16:
                    self.while_entry[t] = h                # while (cond) { body }: enter at the test
                    continue
                raise Fail('jump into a loop body')
        self.region(0, None)
        if not self.ended:
            raise Fail('falls off the end')
        while self.gotos:                                  # blocks only a loop's exits reach
            t = min(self.gotos)
            self.land(t)
            self.region(t, None)
            if not self.ended:
                raise Fail('falls off the end')
        if not self.switches and self.reach_all(0) - self.visited - set(range(n, n + 2)):
            raise Fail('blocks lost')
        return self

    def leave(self, t, stmts):
        """A jump out of a loop to block t, which other paths reach too: the
        registers are merged and the goto added when t is lifted (land)."""
        self.gotos.setdefault(t, []).append((self.snapshot(), stmts))
        if self.in_loop:
            self.loop_exits[-1] += 1

    def land(self, b):
        """Block b is the target of jumps out of loops: label it."""
        pending = self.gotos.pop(b)
        self.merge([(self.snapshot(), self.stmts)] + pending, b)
        self.landed[b] = self.landed.get(b, 0) + 1             # a block copied with its label needs another name
        name = f'L{b}' if self.landed[b] == 1 else f'L{b}_{self.landed[b]}'
        for _, stmts in pending:
            stmts.append(f'goto {name};')
        self.stmts.append(f'{name}:;')

    def return_path(self, b):
        """Lift a path from inside a loop that ends in a return, as plain
        forward code (outside the loop's context)."""
        if b in self.active_paths:
            raise Fail('return path loops back on itself')
        self.active_paths.add(b)
        saved = (self.in_loop, self.loop_vars, self.loop_exits)
        self.in_loop, self.loop_vars, self.loop_exits = [], [], []
        try:
            self.region(b, None)
        finally:
            self.in_loop, self.loop_vars, self.loop_exits = saved
            self.active_paths.discard(b)
        if not self.ended:
            raise Fail('return path does not return')

    def block_start(self, i):
        return self.leaders[bisect.bisect_right(self.leaders, i) - 1]

    def reach_all(self, b):
        """Blocks reachable from block b, following backward branches too."""
        out, todo = set(), [b]
        while todo:
            x = todo.pop()
            if x in out or x >= len(self.words) or x < 0:
                continue
            out.add(x)
            last = self.block_end(x) - 1
            t = self.words[last]
            op = t >> 26
            if op == 16:
                todo += [last + (s16(t & 0xFFFC) >> 2), last + 1]
            elif op == 18 and not t & 1:
                todo.append(last + (branch_target(0, t) >> 2))
            elif last in self.switches:
                todo += self.switches[last]
            elif op == 19 and t != 0x4E800421:
                if (t >> 21) & 0x14 != 0x14:
                    todo.append(last + 1)
            else:
                todo.append(last + 1)
        return out

    def short_return(self, b):
        """A few instructions and a return: GCC copies those itself."""
        s_ = self.successors(b)
        return self.only_returns(b) and sum(self.block_end(x) - x for x in s_) <= 14

    def only_returns(self, b):
        """Whether every path from block b ends in a return (no loop back)."""
        for x in self.successors(b):
            last = self.block_end(x) - 1
            t = self.words[last]
            if t >> 26 == 16 and s16(t & 0xFFFC) <= 0:
                return False
        return True

    def switch_region(self, b, default, stop):
        """Lift the switch whose table block starts at b (default: the block
        its bounds check sends other values to); return the block after it."""
        before = self.snapshot()                       # the default leaves above the table's block (fn_003e335c)
        kind, last = self.run_block(b)
        if kind != 'switch':
            raise Fail('switch block')
        value = self.switch_values.get(last)
        if value is None:
            raise Fail('switch value')
        groups = {}
        for k, t in enumerate(self.switches[last]):
            if t != default:                            # values that go to default need no case
                groups.setdefault(t, []).append(k)
        targets = list(groups) + ([default] if default is not None else [])
        common = set.intersection(*(self.successors(t) for t in targets))
        join = min(common) if common else None
        if default is not None and any(default in self.successors(t) for t in groups):
            join = default                       # cases leave the switch into the default's block: no default body
        if stop is not None and join is not None and join > stop:
            join = stop
        for t in targets:
            if t != join and any(o in self.successors(t) for o in set(targets) - {t, join}):
                # A short shared end is written out for each case: GCC joins
                # them again (fn_00aa5014).
                if sum(self.block_end(x) - x for x in self.successors(t) - (self.successors(join) if join is not None else set())) > 24:
                    raise Fail('switch fall-through')
        start = self.snapshot()
        outer, states, cases = self.stmts, [], []
        for t in sorted(groups):                         # GCC lays case bodies out in source order
            self.restore(start)
            body = []
            self.stmts = body
            if t != join:
                self.region(t, join)
            states.append((self.snapshot(), body))
            cases.append((groups[t], body))
        default_body = []
        self.restore(before if default is not None else start)
        if default is not None and default != join:
            self.stmts = default_body
            self.region(default, join)
        states.append((self.snapshot(), default_body))
        self.stmts = outer
        self.stmts.append(['switch', value.text, cases, default_body])
        if join is None:
            if not all(st[4] for st, _ in (states if default is not None else states[:-1])):
                raise Fail('switch without a join does not return')
            self.ended = True
            return None
        self.merge(states, join)
        return None if self.ended else join

    def local64(self):
        """Offsets of 64-bit locals: std rX,d(r1) slots in the locals area
        that are read back with ld, or lie in a local whose address is taken
        (addi rY,r1,d): real variables, not conversion temporaries."""
        if getattr(self, '_local64', None) is None:
            frame = self.frame_size() or 0
            taken = {s16(w & 0xFFFF) for w in self.words if w >> 26 == 14 and (w >> 16) & 31 == 1}
            reads = {s16(w & 0xFFFC) for w in self.words if w >> 26 == 58 and w & 3 == 0 and (w >> 16) & 31 == 1
                     and (w >> 21) & 31 not in (1, 2) and not 14 <= (w >> 21) & 31 <= 31}
            stds = {s16(w & 0xFFFC) for w in self.words if w >> 26 == 62 and w & 3 == 0 and (w >> 16) & 31 == 1}
            lfds = {s16(w & 0xFFFC) for w in self.words if w >> 26 == 50 and (w >> 16) & 31 == 1}
            out = set()
            for d in stds | reads:
                if not self.locals_base <= d < (1 << 15 if self.leaf() else frame) or d in lfds:
                    continue                                 # a conversion temporary goes through lfd
                if d in reads or self.leaf() or any(t <= d < t + 8 for t in taken):
                    out.add(d)
            self._local64, self._lfds = out, lfds
        return self._local64

    @property
    def locals_base(self):
        """Where the locals start: after the linkage and parameter areas
        (112), and after the outgoing stack arguments of calls that pass
        more than eight."""
        if getattr(self, '_locals_base', None) is None:
            k = 0
            if STACK_ARGS:
                for i, w in enumerate(self.words):
                    if w >> 26 == 18 and w & 3 == 1:
                        try:
                            n = self.arity(branch_target(self.address + 4 * i, w))[0]
                        except Fail:
                            continue
                        k = max(k, (n or 0) - 8)
                # Only a function that stores the arguments: a thunk passes
                # its own stack arguments on untouched.
                stored = {s16(w & 0xFFFC) for w in self.words if w >> 26 == 62 and w & 3 == 0 and (w >> 16) & 31 == 1}
                if not any(LOCALS + 8 * j in stored for j in range(k)):
                    k = 0
                if OUTGOING and not k:
                    k = outgoing(self.words)
                    self.unknown_out = k > 0
            self._locals_base = LOCALS + 8 * k
        return self._locals_base

    def leaf(self):
        """No frame at all (its locals moved up by leaf_frame, if any)."""
        return not any(w >> 26 == 62 and w & 3 == 1 and (w >> 16) & 31 == 1 for w in self.words)

    def frame_size(self):
        """The frame stdu r1,-N(r1) makes, or None without one."""
        return next((-s16(w & 0xFFFC) for w in self.words[:6] if w >> 26 == 62 and w & 3 == 1 and (w >> 16) & 31 == 1), None)

    def locals_size(self):
        """The size of the original's locals: its frame (stdu r1,-N(r1)) less
        the 112-byte linkage and parameter area and the saved registers
        (std r14-r31 / stfd f14-f31 in the prologue). None without a frame."""
        if self.address in BIG and 0xF8218001 | (-32752 & 0xFFFC) in self.words[:12]:
            return BIG[self.address] // 16 * 16
        frame = next((-s16(w & 0xFFFC) for w in self.words[:6] if w >> 26 == 62 and w & 3 == 1 and (w >> 16) & 31 == 1), None)
        if frame is None and not self.leaf():
            return None
        if frame is None:
            ends = [s16(w & 0xFFFC) + (8 if w >> 26 in (54, 62) else 4) for w in self.words
                    if (w >> 16) & 31 == 1 and w >> 26 in (36, 38, 44, 52, 54, 62) and s16(w & 0xFFFF) >= LOCALS]
            return (max(ends) - LOCALS + 15) // 16 * 16 if ends else None       # leaf_frame's locals
        # Distinct save slots above the locals: a std r31,d(r1) below them
        # stores an outgoing stack argument (fn_00dee8e8), not a save.
        # The save area starts at the lowest save slot: a register GCC saves
        # out of order leaves a gap (r28, r29, r31 at 224-248 of fn_00dee8e8).
        saves = {s16(w & 0xFFFC) for w in self.words[:40]
                 if (w >> 16) & 31 == 1 and (w >> 21) & 31 >= 14 and (w >> 26 == 62 and w & 3 == 0 or w >> 26 == 54)
                 and s16(w & 0xFFFC) >= self.locals_base}
        return (min(saves) if saves else frame) - self.locals_base

    def pad_locals(self, decl, layout):
        """Grow the locals struct to the original's size, so the frame matches
        (buffers the code only passes by address are otherwise too small)."""
        want = self.locals_size()
        have = max((off + tsize(t) for off, t in layout.items()), default=0)
        # GCC leaves gaps between the locals and the register saves, so a small
        # shortfall is not missing data (padding it lost 86 matches): only a
        # buffer the code never touches is.
        # An aligned buffer (its address rounded down to 16 bytes, as
        # Havok's getVtable() union: addi rA,r1,d; rlwinm rB,rA,0,0,27) is
        # padded however small the shortfall.
        w = self.words
        aligned = any(w[i] >> 26 == 14 and (w[i] >> 16) & 31 == 1 and any(
            w[k] >> 26 == 21 and (w[k] >> 21) & 31 == (w[i] >> 21) & 31 and (w[k] >> 11) & 31 == 0
            and (w[k] >> 6) & 31 == 0 and (w[k] >> 1) & 31 == 27 for k in range(i + 1, min(i + 4, len(w))))
            for i in range(len(w)))
        if want is None or want - have < (16 if aligned else 64):
            return decl
        return decl[:-2] + f'    char pad_end[{want - have}];\n}};'

    def jump_table(self, i):
        """Targets (word indexes, one per case value) of the jump table after
        the bctr at i. GCC: cmplwi x,N-1; ...; rlwinm rI,x,2,...;
        lwzx r0,rI,rTable; extsw; add r0,r0,rTable; mtctr r0; bctr; then N
        words, each the offset of a case block from the table's start."""
        w, n = self.words, len(self.words)
        shift = next((k for k in range(i - 1, max(i - 8, -1), -1)
                      if w[k] >> 26 == 21 and (w[k] >> 11) & 31 == 2
                      or w[k] >> 26 == 30 and (w[k] >> 2) & 7 == 2 and (w[k] >> 11) & 31 == 2 and not w[k] & 2), None)
                      # rlwinm rI,x,2 or rldic rI,x,2,30
        if shift is None:
            raise Fail('indirect branch')
        bound = next((k for k in range(shift - 1, max(shift - 12, -1), -1) if w[k] >> 26 == 10), None)
        if bound is None:                              # the compare above a jump to here (fn_0006cee4)
            top = next((k for k in range(shift, max(shift - 12, 0), -1) if w[k - 1] >> 26 in (18, 19) and not w[k - 1] & 1), None)
            ways = [k for k in range(n) if w[k] >> 26 == 16 and _branch_t(k, w[k]) == top] if top is not None else []
            if len(ways) == 1:
                bound = next((k for k in range(ways[0] - 1, max(ways[0] - 8, -1), -1) if w[k] >> 26 == 10), None)
        targets = []
        for j in range(i + 1, n):
            e = w[j] - (1 << 32) if w[j] & 0x80000000 else w[j]
            t = i + 1 + e // 4
            if e == 0 or e % 4 or not 0 <= t < n or t <= i and (bound is None or len(targets) > w[bound] & 0xFFFF):
                break
            targets.append(t)
        if bound is not None:
            count = (w[bound] & 0xFFFF) + 1                # cmplwi x,N-1
            if count > len(targets):
                raise Fail('jump table shorter than its bound')
            targets = targets[:count]
        if len(targets) < 2:
            raise Fail('indirect branch')
        self.data |= set(range(i + 1, i + 1 + len(targets)))
        self.switches[i] = targets
        self.switch_index[shift] = i
        return targets

    def block_end(self, b):
        k = bisect.bisect_right(self.leaders, b)
        return self.leaders[k] if k < len(self.leaders) else len(self.words)

    def successors(self, b):
        """Blocks reachable from block b (forward only)."""
        out, todo = set(), [b]
        while todo:
            x = todo.pop()
            if x in out or x >= len(self.words):
                continue
            out.add(x)
            last = self.block_end(x) - 1
            t = self.words[last]
            op = t >> 26
            if op == 16:
                target = last + (s16(t & 0xFFFC) >> 2)
                todo += ([target] if target > last else []) + [last + 1]
            elif op == 18 and not t & 1:
                target = last + (branch_target(0, t) >> 2)
                if target > last or last in self.outlined_ret:
                    todo.append(target)
            elif last in self.switches:
                todo += [x for x in self.switches[last] if x > last]
            elif op == 19 and t != 0x4E800421:
                if (t >> 21) & 0x14 != 0x14:              # conditional return: may fall through
                    todo.append(last + 1)
            else:
                todo.append(last + 1)
        return out

    def snapshot(self):
        return (dict(self.gpr), dict(self.fpr), set(self.fresh), dict(self.cr), self.ended, set(self.ffresh),
                dict(self.vr), set(self.vfresh), set(self.pclob), set(self.fargs), set(self.vargs))

    def restore(self, state):
        self.gpr, self.fpr, self.fresh, self.cr, self.ended = (_Regs(state[0]), dict(state[1]), set(state[2]),
                                                               dict(state[3]), state[4])
        self.gpr.owner = self
        self.ffresh = set(state[5])
        self.vr, self.vfresh = dict(state[6]), set(state[7])
        self.pclob = set(state[8])
        for j in self.fargs:                           # first read on the other path (fn_00207c74)
            if j not in state[9] and self.fpr.get(j) is None:
                self.fpr[j] = self.fargs[j]
        for j in self.vargs:
            if j not in state[10] and self.vr.get(j) is None:
                self.vr[j] = self.vargs[j]

    def condition(self, crf, bit, true):
        """The C condition for a bit of field crf (true: the bit set); bit may
        also be an operator string (true None) for combined bits."""
        if crf not in self.cr:
            raise Fail('condition field never set')
        a, b, kind = self.cr[crf]
        if kind == 'vector':
            if true not in (True, False) or bit not in (0, 2):
                raise Fail('vector condition')
            text = f'vec_all_{a}{b}' if bit == 0 else f'vec_any_{a}{b}'
            return text if true == (bit == 0) else f'!{text}'
        ops = {(0, True): '<', (1, True): '>', (2, True): '==', (0, False): '>=', (1, False): '<=', (2, False): '!='}
        if true is None:
            ops = {(bit, None): bit}
        if (bit, true) not in ops:
            raise Fail('summary-overflow bit')
        bt = b.text if isinstance(b, Value) else b
        if kind == 'float':
            if true is False and bit in (0, 1):
                # Not less is not greater-or-equal for floats (NaN): GCC
                # writes a >= b with cror, !(a < b) with one branch.
                text = f'{a.text} {ops[bit, True]} {bt}'
                FLOAT_CONDS.add(text)
                return f'!({text})'
            text = f'{a.text} {ops[bit, true]} {bt}'
            FLOAT_CONDS.add(text)
            return text
        if kind == 'unsigned':
            return f'(u32)({a.text}) {ops[bit, true]} (u32)({bt})'
        if kind == 'pointer':
            at = a.text
            sides = [t.startswith('(char*)') or re.fullmatch(r'[atv]\d+', t) is not None
                     and CTYPES.get(getattr(v, 'ctype', None)) == 'void*' for t, v in ((at, a), (bt, b))]
            if sides[0] != sides[1]:                                 # against a counter or a constant
                at, bt = f'(u32)({at})', f'(u32)({bt})'
            if re.search(r' (?:&|\||\^|>>|<<) ', at) and not at.startswith('(char*)') and not at.startswith('(u32)((char*)'):
                at = f'(long long)({at})'                     # a bit compared as 64 bits (fn_0043147c)
            return f'{at} {ops[bit, true]} {bt}'
        at = a.text
        if at.startswith('(char*)') and bt == '0':
            # A pointer plus an offset tested for null, as a number: the
            # compiler crashes on the pointer (compare_values, tree-vrp.c:415).
            m = re.fullmatch(r'\(char\*\)(.*) \+ (-?\d+|\(int\)\(.*\))', at)
            if m:
                return f'(int)({m.group(1)}) + {m.group(2)} {ops[bit, true]} (int)({bt})'
        return f'(int)({at}) {ops[bit, true]} (int)({bt})'

    def branch_condition(self, word):
        """C condition under which a bc/bclr is taken."""
        bo, bi = (word >> 21) & 31, (word >> 16) & 31
        if bo & 0x16 == 0x10:                           # bdnz: decrement CTR, loop while non-zero
            return 'BDNZ'
        if bo & 0x16 == 0x12:                           # bdz: decrement CTR, branch when it reaches zero
            if not self.bdz_counters:
                raise Fail('bdz outside a loop with a counter')
            return f'--{self.bdz_counters[-1]} == 0'

        if bo & 0x1E in (12, 14):
            true = True
        elif bo & 0x1E in (4, 6):
            true = False
        else:
            raise Fail(f'BO {bo}')
        combined = self.crbits.get(bi)
        if combined is not None and self.cr.get(combined[0]) is combined[3] and self.cr.get(bi >> 2) is combined[4]:
            crf, bits, negated, _, _ = combined
            true = true != negated
            if len(bits) == 1:
                return self.condition(crf, next(iter(bits)), true)
            # lt|eq is <=, gt|eq is >=, lt|gt is !=; the branch on the opposite is the complement.
            op = {frozenset({0, 2}): ('<=', '>'), frozenset({1, 2}): ('>=', '<'),
                  frozenset({0, 1}): ('!=', '==')}.get(bits)
            if op is None:
                raise Fail('combined condition bits')
            if not true and bits != frozenset({0, 1}) and self.cr.get(crf, (0, 0, ''))[2] == 'float':
                inner = self.condition(crf, op[0], None)
                FLOAT_CONDS.add(inner)
                return f'!({inner})'                                     # not (a <= b), NaN included
            return self.condition(crf, op[0] if true else op[1], None)
        return self.condition(bi >> 2, bi & 3, true)

    def emit_return(self):
        if FLOAT_RESULT:
            self.returns.append({'value': None, 'fresh': False, 'stmt': None, 'vvalue': None, 'fvalue': self.freg(1),
                                 'fset': 1 in self.ffresh})
            self.stmts.append(['return', len(self.returns) - 1])
            self.ended = True
            return
        FLOAT_HINT[self.address] = FLOAT_HINT.get(self.address, False) or 1 in self.ffresh
        self.returns.append({'value': self.gpr[3], 'fresh': 3 in self.fresh, 'stmt': None,
                             'vvalue': self.vr[2] if 2 in self.vfresh else None,
                             'fvalue': self.fpr[1] if 1 in self.ffresh else None})
        stmt = ['return', len(self.returns) - 1]
        self.stmts.append(stmt)
        self.ended = True

    def run_block(self, b):
        """Execute block b up to its terminator; return (kind, data)."""
        self.visited.add(b)
        end = self.block_end(b)
        self.block_loads = set()                  # registers whose last write in the block is a load
        self.block_addrs = set()                  # ... a member address (addi), after the block's last call
        for i in range(b, end):
            w = self.words[i]
            use = register_use(w)
            if w >> 26 == 18 and w & 1:
                self.block_addrs = set()
            if use and use[1] is not None:
                extend = HOLD_LOADS_BEFORE_IF and (w & 0xFC00FFFF == 0x78000020 or w & 0xFC0007FF == 0x7C0007B4) \
                    and (w >> 21) & 31 in self.block_loads            # clrldi / extsw of a loaded value
                for group, hit in ((self.block_loads, w >> 26 in (32, 34, 40, 42, 58) or extend),
                                   (self.block_addrs, w >> 26 == 14 and (w >> 16) & 31 not in (0, 1, 2) and w & 0xFFFF)):
                    if hit:
                        group.add(use[1])
                    else:
                        group.discard(use[1])
        for i in range(b, end - 1):
            self.step(self.words[i], i)
        last = end - 1
        t = self.words[last]
        op = t >> 26
        if t == BLR:
            return 'ret', None
        if last in self.switches:
            return 'switch', last
        if op == 16:
            return 'cond', (last + (s16(t & 0xFFFC) >> 2), last + 1, self.branch_condition(t))
        if op == 18 and not t & 1 and last in self.tails:
            # GCC only tail-calls functions that share the TOC, which here
            # means the same source file: a static callee.
            self.call(branch_target(self.address + 4 * last, t), local=True)
            return 'ret', None
        if op == 18 and not t & 1:
            return 'goto', last + (branch_target(0, t) >> 2)
        if op == 19:
            return 'condret', (last + 1, self.branch_condition(t))
        self.step(t, last)
        return 'fall', end

    def merge(self, states, joins_into):
        """Registers differing between paths that reach the same block get a variable."""
        live = [st for st in states if not st[0][4]]
        if not live:
            self.ended = True
            return
        if len(live) == 1:
            self.restore(live[0][0])
            return
        a = live[0][0]
        merged = dict(a[0])
        fresh = set().union(*(st[2] for st, _ in live))
        for r in range(32):
            values = [st[0].get(r) for st, _ in live]
            if all(v is values[0] for v in values):
                continue
            if any(v is None for v in values) or r in (1, 2):
                merged[r] = None
                continue
            if any(SCRATCH.search(v.text) for v in values):
                merged[r] = values[0] if len({v.text for v in values}) == 1 else None
                continue
            types = {CTYPES.get(v.ctype, 'int') for v in values}
            ctype = values[0].ctype if len(types) == 1 else 'int'
            name = f'v{len(self.vars)}'
            vtype = CTYPES.get(ctype, 'int')
            self.vars.append((vtype, name))
            for (_, stmts), v in zip(live, values):
                if v.call is not None:
                    v.call['used'] = True
                stmts.append(f'{name} = ({vtype})({v.text});')
            merged[r] = Value(name, ctype)
        floats = dict(a[1])
        for r in range(32):
            values = [st[1].get(r) for st, _ in live]
            if all(v is values[0] for v in values):
                continue
            floats[r] = None
            if r not in self.float_live(joins_into, all(v is not None and v.call is None for v in values)):
                self.fgone.add(r)
                continue
            if any(v is None for v in values) and r in self.float_live(joins_into, False) and 1 <= r <= 13 and r not in self.fgone:
                if r not in self.fargs:                       # the parameter on the paths that left it
                    save, self.fpr[r] = self.fpr[r], None
                    self.freg(r)
                    self.fpr[r] = save
                values = [self.fargs[r] if v is None else v for v in values]
            if any(v is None or v.ctype not in ('float', 'double') for v in values):
                self.fgone.add(r)
                continue
            ctype = 'float' if any(v.ctype == 'float' for v in values) else 'double'
            name = f'v{len(self.vars)}'
            self.vars.append((ctype, name))
            for (_, stmts), v in zip(live, values):
                if v.call is not None:
                    v.call['used'] = True
                    if getattr(v, 'float_result', False):
                        v.call['type'] = 'float'
                stmts.append(f'{name} = ({ctype})({v.text});')
            floats[r] = Value(name, ctype)
        vectors = dict(a[6])
        for r in range(32):
            values = [st[6].get(r) for st, _ in live]
            if all(v is values[0] for v in values):
                continue
            vectors[r] = None
            if r not in self.vector_live(joins_into):
                continue
            if any(v is None for v in values) and 2 <= r <= 13:       # the parameter on the paths that left it
                save, self.vr[r] = self.vr[r], None
                try:
                    self.vreg(r)
                except Fail:
                    pass
                self.vr[r] = save
                values = [self.vargs.get(r) if v is None else v for v in values]
            if any(v is None or getattr(v, 'element', None) is not None for v in values):
                continue
            name = f'v{len(self.vars)}'
            self.vars.append(('vector float', name))
            for (_, stmts), v in zip(live, values):
                if v.call is not None:
                    v.call['used'] = True
                stmts.append(f'{name} = {v.text};')
            vectors[r] = Value(name, 'vec')
        self.vr = vectors
        self.vfresh = set().union(*(st[7] for st, _ in live))
        ffresh = set().union(*(st[5] for st, _ in live))
        # A comparison every path made the same way still holds after the join
        # (GCC reuses a condition field across it).
        cr = {f: c for f, c in a[3].items() if all(st[3].get(f) == c for st, _ in live[1:])}
        self.gpr, self.fpr, self.fresh, self.cr, self.ended = _Regs(merged), floats, fresh, cr, False
        self.ffresh = ffresh
        self.gpr.owner = self
        self.pclob = set().union(*(st[8] for st, _ in live))

    def written_in(self, start, end):
        """Registers the instructions in [start, end) write (a call writes r0, r3-r12)."""
        return self.written_in_words(self.words[start:end])

    def written_in_words(self, words):
        out = set()
        for x in words:
            op = x >> 26
            rt, ra = (x >> 21) & 31, (x >> 16) & 31
            if op in (14, 15, 7, 32, 34, 40, 42, 58) or (op == 31 and (x >> 1) & 0x3FF in (266, 40, 235, 491, 459, 104)):
                out.add(rt)
            elif op in (24, 25, 28, 29, 21, 30) or (op == 31 and (x >> 1) & 0x3FF in (444, 28, 316, 124, 24, 536, 792, 986, 922, 954, 824)):
                out.add(ra)
            elif op in (33, 35, 41, 43, 37, 39, 45):        # update forms write the base too
                out |= {rt, ra}
            elif op == 18 and x & 1:
                out |= {0} | set(range(3, 13))
            use = register_use(x)
            if use is not None:
                out |= {r for r in (use[1], use[4]) if r is not None}
        out.discard(1)
        out.discard(2)
        return out

    def float_live(self, b, calls=True):
        """FPRs read before they are written from block b on."""
        if self._flive is None:
            self._flive = {}
        if calls not in self._flive:
            uses, defs, nexts = {}, {}, {}
            n = len(self.words)
            # f1 is a result only where an instruction, not a call, sets it
            # and a return follows without a call.
            returns_float, seen = False, set()
            todo = [i + 1 for i, w in enumerate(self.words) if i not in self.data and 1 in float_use(w)[1]]
            while todo and not returns_float:
                i = todo.pop()
                if i in seen or not 0 <= i < n or i in self.data:
                    continue
                seen.add(i)
                w = self.words[i]
                if w >> 26 == 18 and w & 1 or w == 0x4E800421 or i in self.tails or 1 in float_use(w)[1]:
                    continue
                if w >> 26 == 19 and (w >> 1) & 0x3FF == 16:
                    returns_float = True
                    continue
                if w >> 26 == 16:
                    todo.append(i + (s16(w & 0xFFFC) >> 2))
                elif w >> 26 == 18:
                    todo.append(i + (branch_target(0, w) >> 2))
                    continue
                todo.append(i + 1)
            for k, x in enumerate(self.leaders):
                if x in self.data:
                    continue
                end = self.block_end(x)
                use, made = set(), set()
                for i in range(x, end):
                    w = self.words[i]
                    if w >> 26 == 18 and w & 1 or w == 0x4E800421:
                        count = 8 if calls else 0
                        if calls and w >> 26 == 18:
                            try:
                                count = self.arity(branch_target(self.address + 4 * i, w))[1]
                            except (Fail, IndexError, TypeError):
                                pass
                        use |= set(range(1, (8 if count is None else count) + 1)) - made
                        made |= set(range(14))
                        continue
                    if returns_float and w >> 26 == 19 and (w >> 1) & 0x3FF == 16:
                        use |= {1} - made
                    reads, writes = float_use(w)
                    use |= reads - made
                    made |= writes
                uses[x], defs[x] = use, made
                nexts[x] = [y for y in self.edges(x) if y < n]
            live = {x: set(uses[x]) for x in uses}
            changed = True
            while changed:
                changed = False
                for x in reversed(sorted(live)):
                    new = uses[x] | set().union(*(live.get(y, set()) for y in nexts[x])) - defs[x]
                    if new != live[x]:
                        live[x], changed = new, True
            self._flive[calls] = live
        return self._flive[calls].get(b, set())

    def vector_live(self, b):
        """AltiVec registers read before they are written from block b on."""
        if getattr(self, '_vlive', None) is None:
            uses, defs, nexts = {}, {}, {}
            for x in self.leaders:
                if x in self.data:
                    continue
                use, made = set(), set()
                for w in self.words[x:self.block_end(x)]:
                    reads, writes = vector_use(w)
                    use |= reads - made
                    made |= writes
                uses[x], defs[x], nexts[x] = use, made, [y for y in self.edges(x) if y < len(self.words)]
            live, changed = {x: set(uses[x]) for x in uses}, True
            while changed:
                changed = False
                for x in reversed(sorted(live)):
                    new = uses[x] | set().union(*(live.get(y, set()) for y in nexts[x])) - defs[x]
                    if new != live[x]:
                        live[x], changed = new, True
            self._vlive = live
        return self._vlive.get(b, set())

    def edges(self, b):
        """The blocks after block b, backward branches included."""
        last = self.block_end(b) - 1
        if last in self.switches:
            return sorted(set(self.jump_table(last)))
        t = self.words[last]
        if t == BLR or last in self.tails:
            return []
        if t >> 26 == 16:
            return [last + (s16(t & 0xFFFC) >> 2), last + 1]
        if t >> 26 == 18 and not t & 1:
            return [last + (branch_target(0, t) >> 2)]
        return [last + 1]

    def float_loop_vars(self, header, exit_, regions):
        """The loop variables that are floats, declared and set: {('f', register): value}."""
        written = set()
        for start, end in regions:
            for w in self.words[start:end]:
                written |= set(range(14)) if w >> 26 == 18 and w & 1 or w == 0x4E800421 else float_use(w)[1]
        out = {}
        for r in sorted(written):
            at_top = r in self.float_live(header)
            v = self.fpr[r]
            if v is None and r in self.float_live(header, False) and 1 <= r <= 13 and r not in self.fgone and r not in self.fargs:
                v = self.freg(r)                      # a parameter
            if at_top and v is not None or r in self.float_live(exit_):
                ctype = v.ctype if v is not None else 'float'
                if ctype not in ('float', 'double'):
                    ctype = 'float'
                name = f'v{len(self.vars)}'
                self.vars.append((ctype, name))
                if v is not None:
                    self.stmts.append(f'{name} = ({ctype})({v.text});')
                    if v.call is not None:
                        self.freg(r)
                out['f', r] = Value(name, ctype)
                self.fpr[r] = out['f', r] if v is not None else None
            else:
                self.fpr[r] = None
            if self.fpr[r] is None:
                self.fgone.add(r)
        written = set()
        for start, end in regions:
            for w in self.words[start:end]:
                written |= vector_use(w)[1]
        for r in sorted(written):                              # vectors (fn_00f5ccd8)
            at_top = r in self.vector_live(header)
            v = self.vr[r]
            if v is None and at_top and 2 <= r <= 13 and r not in self.vargs and not self.made_call:
                v = self.vreg(r)                      # a parameter
            if v is not None and getattr(v, 'element', None) is not None:
                continue
            if at_top and v is not None or r in self.vector_live(exit_):
                name = f'v{len(self.vars)}'
                self.vars.append(('vector float', name))
                if v is not None and v.text != '/*unset*/':
                    self.stmts.append(f'{name} = {v.text};')
                    if v.call is not None:
                        self.vreg(r)
                out['v', r] = Value(name, 'vec')
                self.vr[r] = out['v', r] if v is not None else None
            else:
                self.vr[r] = None
        return out

    def after_loop_floats(self, carried, regions):
        for start, end in regions:
            for w in self.words[start:end]:
                for r in (range(14) if w >> 26 == 18 and w & 1 or w == 0x4E800421 else float_use(w)[1]):
                    self.fpr[r] = carried.get(('f', r))
                    if self.fpr[r] is None:
                        self.fgone.add(r)
                for r in vector_use(w)[1]:
                    self.vr[r] = carried.get(('v', r))

    def now(self, k):
        """The current value of a register: r (GPR) or ('f', r)."""
        return (self.vr if k[0] == 'v' else self.fpr)[k[1]] if isinstance(k, tuple) else self.gpr[k]

    def loop_ctype(self, ctype):
        """The C type of a loop variable. In a loop search_loops rewrote,
        a pointer is char*: stepped as void*, GCC zero-extends it again
        before each load (fn_002389a0)."""
        t = CTYPES.get(ctype, 'int')
        return 'char*' if t == 'void*' and SEARCH_LOOP else t

    def declared(self, var):
        """The C type a merge or loop variable was declared with (its value's
        ctype can change later, when it turns out to be a pointer)."""
        return next((t for t, n in self.vars if n == var.text), CTYPES.get(var.ctype, 'int'))

    def loop_updates(self):
        """Assignments that give the loop variables their current values."""
        return self.parallel([(var, self.now(r)) for r, var in self.loop_vars[-1].items()])

    def parallel(self, pairs):
        """Statements that give each loop variable var its new value now at
        once: an update that reads a variable another update changes comes
        before it (v3 = v2[1]; v2 = v2 + 1, not after: lbzu in a loop), a
        cycle through a copy of the old value."""
        todo = [(var, now.text) for var, now in pairs if now is not None and now is not var]
        out = []
        while todo:
            for k, (var, text) in enumerate(todo):
                pat = re.compile(rf'\b{re.escape(var.text)}\b')
                if not any(pat.search(t) for j, (_, t) in enumerate(todo) if j != k):
                    break
            else:
                var, text = todo[0]                   # a cycle: keep the old value in a copy
                old = f'v{len(self.vars)}'
                self.vars.append((self.declared(var), old))
                out.append(f'{old} = {var.text};' if var.ctype == 'vec' else f'{old} = ({self.declared(var)})({var.text});')
                pat = re.compile(rf'\b{re.escape(var.text)}\b')
                todo = [todo[0]] + [(v, pat.sub(old, t)) for v, t in todo[1:]]
                k = 0
            var, text = todo.pop(k)
            out.append(f'{var.text} = {text};' if var.ctype == 'vec' else f'{var.text} = ({self.declared(var)})({text});')
        return out

    def compare_trips(self, header, latch, ivs):
        """The trip count (as text) of a loop whose latch is
        cmpwi/cmplwi rI,C; bne header with rI an induction register from 0
        by S: C/S + 1 if the compare reads rI before its step, C/S after.
        None for any other latch."""
        w = self.words
        x = w[latch]
        if (x >> 21) & 0x1E not in (4, 6) or ((x >> 16) & 31) & 3 != 2:
            return None                                   # not "branch if not equal"
        crf = ((x >> 16) & 31) >> 2
        block = self.block_start(latch)
        cmp = next((k for k in range(latch - 1, block - 1, -1)
                    if w[k] >> 26 in (10, 11) and (w[k] >> 23) & 7 == crf), None)
        if cmp is None or (w[cmp] >> 16) & 31 not in ivs:
            return None
        r = (w[cmp] >> 16) & 31
        step = ivs[r]
        limit = w[cmp] & 0xFFFF if w[cmp] >> 26 == 10 else s16(w[cmp] & 0xFFFF)
        stepped = next((k for k in range(header, latch) if w[k] >> 26 in (12, 13, 14) and (w[k] >> 21) & 31 == r), None)
        if step <= 0 or limit <= 0 or limit % step or stepped is None:
            return None
        return str(limit // step + (1 if stepped > cmp else 0))

    def induction_registers(self, start, end):
        """{register: stride} for registers that [start, end) writes only
        with one addi r,r,stride."""
        writes = defaultdict(list)
        for x in self.words[start:end]:
            for r in self.written_in_word(x):
                writes[r].append(x)
        out = {}
        for r, xs in writes.items():
            x = xs[0]
            if len(xs) == 1 and x >> 26 in (12, 13, 14) and (x >> 21) & 31 == r and (x >> 16) & 31 == r and s16(x & 0xFFFF):
                out[r] = s16(x & 0xFFFF)
        return out

    def written_in_word(self, x):
        return self.written_in_words([x])

    def loop(self, header, test=None):
        """Lift the loop at header; return the block after it. With test, the
        loop is entered by a jump to its test block: while (cond) { body }."""
        self.bfresh = set()                  # values from before or inside a loop are not call setup
        latch = self.loops[header]
        if HOLD_BEFORE_LOOPS and any(w >> 26 == 18 and w & 1 for w in self.words[header:latch + 1]):
            self.hold_loads(regs=set(range(14, 32)) - self.written_in(header, latch + 1))
        exit_ = latch + 1
        last = self.words[latch]
        conditional = last >> 26 == 16
        counted = conditional and (last >> 21) & 0x16 == 0x10       # bdnz (by its BO bits; no condition yet)
        written = self.written_in(header, exit_)
        for start, end in self.outlined_regions.get(header, ()):
            written |= self.written_in(start, end)
        spans = [(header, exit_), *self.outlined_regions.get(header, ())]
        # Counted loops become for (i = 0; i < n; i++). Registers that start
        # at 0 and only step by a constant are byte offsets i * stride:
        # written that way, GCC picks the original's induction variables.
        ivs = self.induction_registers(header, exit_) if test is None and conditional else {}
        ivs = {r: s for r, s in ivs.items() if self.gpr[r] is not None and self.gpr[r].text == '0'}
        trips = self.ctr.text if counted and self.ctr is not None else None
        if not counted and conditional and test is None:
            trips = self.compare_trips(header, latch, ivs)
        if test is None and trips is not None and (not counted or self.ctr is not None):
            index = f'v{len(self.vars)}'
            self.vars.append(('int', index))
            self.ctr = None
            carried = {}
            for r in sorted(written):
                if r in ivs:
                    carried[r] = Value(f'(int)({index}) * {ivs[r]}', 'int', 1)
                    carried[r].iv = (index, ivs[r], 0)
                    self.gpr[r] = carried[r]
                    continue
                v = self.gpr[r]
                v = None if v is not None and v.ctype == 'lr' else v     # mflr r0 is no loop variable
                ctype = 'int' if v is None or v.ctype == 'call' else v.ctype
                name = f'v{len(self.vars)}'
                self.vars.append((self.loop_ctype(ctype), name))
                if v is not None:
                    self.stmts.append(f'{name} = ({self.loop_ctype(ctype)})({v.text});')
                    if v.call is not None:
                        v.call['used'] = True
                carried[r] = Value(name, ctype)
                self.gpr[r] = carried[r] if v is not None else None
            carried.update(self.float_loop_vars(header, exit_, spans))
            outer, body = self.stmts, []
            self.stmts = body
            self.in_loop.append(header)
            self.loop_vars.append({r: v for r, v in carried.items() if r not in ivs})
            self.loop_exits.append(0)
            self.latch_cond = None
            self.region(header, exit_)
            self.loop_exits.pop()
            if self.latch_cond is None:
                raise Fail('counted loop body never reaches its latch')
            pend = []
            for r, var in carried.items():
                now = self.now(r)
                if r in ivs:
                    if getattr(now, 'iv', None) != (index, ivs[r], 1):
                        raise Fail('induction variable not stepped once')
                elif now is not None and now is not var:
                    pend.append((var, now))
            body += self.parallel(pend)
            self.loop_vars.pop()
            self.in_loop.pop()
            self.stmts = outer
            self.stmts.append(['cfor', index, trips, body])
            self.bfresh = set()
            for r in written:
                self.gpr[r] = carried.get(r)
            self.after_loop_floats(carried, spans)
            self.ended = False
            self.loop_broke = False
            return exit_
        carried = {}
        for r in sorted(written):
            v = self.gpr[r]
            v = None if v is not None and v.ctype == 'lr' else v         # mflr r0 is no loop variable
            ctype = 'int' if v is None or v.ctype == 'call' else v.ctype
            name = f'v{len(self.vars)}'
            self.vars.append((self.loop_ctype(ctype), name))
            if v is not None:
                self.stmts.append(f'{name} = ({self.loop_ctype(ctype)})({v.text});')
                if v.call is not None:
                    v.call['used'] = True
            carried[r] = Value(name, ctype)
            self.gpr[r] = carried[r] if v is not None else None
        carried.update(self.float_loop_vars(header, exit_, spans))
        counter = None
        if counted:
            if self.ctr is None:
                raise Fail('counted loop without mtctr')
            counter = f'v{len(self.vars)}'
            self.vars.append(('u32', counter))
            self.stmts.append(f'{counter} = (u32)({self.ctr.text});')
            self.ctr = None
        # A search loop with a trip limit: the count's exit is a bdz inside
        # the body (fn_0001e5ec), the latch an ordinary test. The count
        # becomes a variable: if (--vN == 0) leaves like the bdz.
        bdz = None
        if not counted and test is None and self.ctr is not None and any(
                x >> 26 == 16 and (x >> 21) & 0x16 == 0x12 and not x & 3
                and not header <= k + (s16(x & 0xFFFC) >> 2) <= latch
                for k, x in enumerate(self.words[header:latch + 1], header)):
            bdz = f'v{len(self.vars)}'
            self.vars.append(('u32', bdz))
            self.stmts.append(f'{bdz} = (u32)({self.ctr.text});')
            self.ctr = None
        outer, body = self.stmts, []
        if test is not None:
            if counted:
                raise Fail('counted while loop')
            # The test block runs first, with the loop variables.
            self.stmts = []
            self.visited.add(self.block_start(test))
            for i in range(test, latch):
                self.step(self.words[i], i)
            pre = self.stmts
            if any(not isinstance(x, (str, dict)) or isinstance(x, str) and ('return' in x or '{' in x)
                   for x in pre):
                raise Fail('loop test with side effects')
            cond = self.branch_condition(last)
            self.stmts = body
            self.in_loop.append(header)
            self.loop_vars.append(carried)
            self.loop_exits.append(0)
            self.while_test = test
            self.region(header, test)
            self.loop_exits.pop()
            if not self.ended:
                body += self.loop_updates()
            self.loop_vars.pop()
            self.in_loop.pop()
            self.stmts = outer
            self.stmts.append(['while', cond, body] + ([pre] if pre else []))   # pre: the test's statements
            for r in written:
                self.gpr[r] = carried.get(r)
            self.after_loop_floats(carried, spans)
            self.ended = False
            self.loop_broke = False
            return exit_
        self.stmts = body
        self.in_loop.append(header)
        self.loop_vars.append(carried)
        self.loop_exits.append(0)
        self.latch_cond = None
        if bdz is not None:
            self.bdz_counters.append(bdz)
        try:
            self.region(header, exit_)
        finally:
            if bdz is not None:
                self.bdz_counters.pop()
        jumps = self.loop_exits.pop()           # breaks, continues and returns inside the body
        reached_latch = self.latch_cond is not None
        cond = None
        if reached_latch:
            updates = {}
            for r, var in carried.items():
                now = self.now(r)
                if now is not None and now is not var:
                    updates[id(now)] = var
            body += self.parallel([(var, self.now(r)) for r, var in carried.items()])
            if counted:
                cond = f'--{counter} != 0'
            elif not conditional:
                pass                            # b header: for (;;), left only by break or return
            else:
                bi = (last >> 16) & 31
                if (bi >> 2) not in self.cr:
                    raise Fail('loop condition field never set')
                a, b_, kind = self.cr[bi >> 2]
                # A loop variable compared before its step (cmpwi r31,11;
                # addi r31,r31,1; bne): its name now holds the stepped
                # value, so compare that with the constant plus the step
                # (fn_00412aa4). A test that cannot be rewritten so fails.
                stepped = {id(var): self.now(r) for r, var in carried.items()
                           if self.now(r) is not None and self.now(r) is not var}
                for side in (0, 1):
                    x, other = (a, b_) if side == 0 else (b_, a)
                    if not isinstance(x, Value) or id(x) not in stepped:
                        continue
                    now = stepped[id(x)]
                    m = re.fullmatch(re.escape(paren(x)) + r' \+ (-?\d+)', now.text)
                    if m is None or getattr(now, 'origin', None) is not x or isinstance(other, Value) \
                            or not re.fullmatch(r'-?\d+', str(other)):
                        raise Fail('loop test reads a variable before its step')
                    k = str(int(other) + int(m.group(1)))
                    a, b_ = (a, k) if side == 0 else (k, b_)
                a = updates.get(id(a), a)
                b_ = updates.get(id(b_), b_) if isinstance(b_, Value) else b_
                self.cr[bi >> 2] = (a, b_, kind)
                cond = self.branch_condition(last)
        self.loop_vars.pop()
        self.in_loop.pop()
        self.stmts = outer
        if reached_latch and not jumps and cond is not None:
            self.stmts.append(['do', body, cond])
        else:
            if reached_latch and cond is not None:
                body.append(['if', negate(cond), ['break;'], []])
            self.stmts.append(['for', body])
        self.bfresh = set()
        # After the loop: the loop variables; anything else the body wrote is unknown.
        for r in written:
            self.gpr[r] = carried.get(r)
        self.after_loop_floats(carried, spans)
        exits = reached_latch and cond is not None or self.loop_broke
        self.ended = not exits
        self.loop_broke = False
        return exit_

    def direct(self, b):
        """The blocks block b goes to."""
        last = self.block_end(b) - 1
        t = self.words[last]
        op = t >> 26
        if op == 16:
            return [last + (s16(t & 0xFFFC) >> 2), last + 1]
        if op == 18 and not t & 1:
            return [last + (branch_target(0, t) >> 2)] if last not in self.tails else []
        if last in self.switches:
            return list(self.switches[last])
        if op == 19 and t != 0x4E800421:
            return [last + 1] if (t >> 21) & 0x14 != 0x14 else []
        return [last + 1]

    def dominates(self, a, b):
        """Whether every path from the entry to block b goes through a."""
        if self.doms is None:
            n = len(self.words)
            succ = {x: [y for y in self.direct(x) if 0 <= y < n] for x in self.leaders if x not in self.data}
            order = sorted(succ)
            preds = {}
            for x, ys in succ.items():
                for y in ys:
                    preds.setdefault(y, []).append(x)
            self.doms = {0: frozenset({0})}
            changed = True
            while changed:
                changed = False
                for x in order[1:]:
                    known = [self.doms[y] for y in preds.get(x, ()) if y in self.doms]
                    if not known:
                        continue
                    new = frozenset.intersection(*known) | {x}
                    if self.doms.get(x) != new:
                        self.doms[x] = new
                        changed = True
        return a in self.doms.get(b, ())

    def pending(self, entry, stop, below=None):
        """The first block waiting to be labelled that belongs in the region
        from entry to stop (and before block below)."""
        lo, hi = (self.in_loop[-1], self.loops[self.in_loop[-1]]) if self.in_loop else (0, len(self.words))
        found = [t for t in self.gotos if lo <= t <= hi and (stop is None or t < stop) and (below is None or t < below)
                 and self.dominates(entry, t)]
        return min(found) if found else None

    def hand_over(self, b):
        """The current path goes on at block b, which is lifted later, once."""
        inner = []
        self.stmts.append(['seq', inner])
        self.gotos.setdefault(b, []).append((self.snapshot(), inner))
        self.ended = True

    def region(self, b, stop):
        """Lift blocks from b until stop (or a return), appending to self.stmts.
        SHARE: a block that paths from outside the region reach too is not
        copied: the paths jump to it (goto)."""
        if not SHARE:
            return self.region_(b, stop, None)
        entry = b
        while True:
            self.region_(b, stop, entry)
            if self.ended:
                b = self.pending(entry, stop)
            elif stop is None:
                return
            else:
                b = self.pending(entry, stop, stop)
                if b is not None:
                    self.hand_over(stop)
            if b is None:
                return

    def region_(self, b, stop, entry):
        while b is not None and b != stop and b < len(self.words):
            if entry is not None and b not in self.gotos and b != entry and not self.ended:
                if not self.dominates(entry, b) and not self.short_return(b):
                    self.hand_over(b)
                    return
            if entry is not None and not self.ended and b != entry:
                p = self.pending(entry, stop, b)
                if p is not None:
                    self.hand_over(b)
                    b = p
            if b in self.gotos:
                self.land(b)
            if b in self.loops and b not in self.in_loop:
                b = self.loop(b)
                continue
            if b in self.switch_blocks:
                b = self.switch_region(b, None, stop)          # a switch without a bounds check
                if b is None:
                    return
                continue
            kind, data = self.run_block(b)
            if kind == 'cond' and (data[0] in self.switch_blocks) != (data[1] in self.switch_blocks):
                taken, fall, _ = data                     # the bounds check: the other side is default
                sw, default = (taken, fall) if taken in self.switch_blocks else (fall, taken)
                b = self.switch_region(sw, default, stop)
                if b is None:
                    return
                continue
            if kind == 'goto' and data in self.while_entry and self.while_entry[data] == self.block_end(b) \
                    and self.while_entry[data] not in self.in_loop:
                b = self.loop(self.while_entry[data], test=data)
                continue
            header = self.in_loop[-1] if self.in_loop else None
            exit_ = self.loops[header] + 1 if header is not None else None
            if kind == 'goto' and data in self.back_returns and data <= b:
                if header is not None:
                    self.loop_exits[-1] += 1
                self.return_path(data)                 # a shared tail placed earlier
                return
            if kind == 'cond' and data[0] in self.back_returns and data[0] <= b:
                taken, fall, cond = data
                state = self.snapshot()
                outer, inner = self.stmts, []
                self.stmts = inner
                self.return_path(taken)
                self.stmts = outer
                self.restore(state)
                self.stmts.append(['if', cond, inner, []])
                if header is not None:
                    self.loop_exits[-1] += 1
                b = fall
                continue
            if kind == 'goto' and header is not None and data in self.goto_exits and data > self.loops[header] + 1:
                inner = []
                self.stmts.append(['seq', inner])
                self.leave(data, inner)
                self.ended = True
                return
            if kind == 'cond' and header is not None and data[0] in self.goto_exits and data[0] > self.loops[header] + 1:
                taken, fall, cond = data
                inner = []
                self.stmts.append(['if', cond, inner, []])
                self.leave(taken, inner)
                b = fall
                continue
            if kind == 'goto' and header is not None and data in self.return_exits:
                self.loop_exits[-1] += 1
                self.return_path(data)                 # lifts through to its return
                return
            if kind == 'cond' and header is not None and data[0] in self.return_exits:
                taken, fall, cond = data
                state = self.snapshot()
                outer, inner = self.stmts, []
                self.stmts = inner
                self.return_path(taken)
                self.stmts = outer
                self.restore(state)
                self.stmts.append(['if', cond, inner, []])
                self.loop_exits[-1] += 1
                b = fall
                continue
            if kind == 'ret':
                if header is not None:
                    self.loop_exits[-1] += 1
                self.emit_return()
                return
            if kind == 'goto' and header is not None and data in (header, exit_):
                block_last = self.block_end(b) - 1
                if data == header and block_last == self.loops[header]:
                    self.latch_cond = 'always'         # the unconditional latch: end of the body
                    self.ended = True
                    return
                self.stmts += self.loop_updates()
                self.stmts.append('continue;' if data == header else 'break;')
                self.loop_exits[-1] += 1
                if data == exit_:
                    self.loop_broke = True
                self.ended = True
                return
            if kind in ('goto', 'fall'):
                b = data
                continue
            if kind == 'condret':
                after, cond = data
                self.hold_live_loads(after, cond)
                outer = self.stmts
                body = []
                self.stmts = body
                state = self.snapshot()
                self.emit_return()
                self.restore(state)
                self.stmts = outer
                self.stmts.append(['if', cond, body, []])
                b = after
                continue
            taken, fall, cond = data
            if header is not None and taken == header:
                if self.block_end(b) - 1 == self.loops[header]:
                    self.latch_cond = cond             # the loop's own latch: end of the body
                    return
                self.stmts.append(['if', cond, self.loop_updates() + ['continue;'], []])
                self.loop_exits[-1] += 1
                b = fall
                continue
            if header is not None and taken == exit_:
                self.stmts.append(['if', cond, self.loop_updates() + ['break;'], []])
                self.loop_exits[-1] += 1
                self.loop_broke = True
                b = fall
                continue
            if cond == 'BDNZ':
                raise Fail('bdnz that is not a latch')
            reach_t, reach_f = self.successors(taken), self.successors(fall)
            common = sorted(reach_t & reach_f)
            join = common[0] if common else None
            if stop is not None and join is not None and join > stop:
                join = stop
            if stop is not None and join is None and self.in_loop:
                join = None
            if join is None and not self.in_loop:
                self.hold_live_loads(taken, cond)
            elif HOLD_ADDRESSES_BEFORE_BRANCH and not self.in_loop:
                self.hold_live_loads(fall, cond, addresses_only=True)
                if HOLD_LOADS_BEFORE_IF:
                    self.hold_live_loads(fall, cond, loads_only=True)
            start = self.snapshot()
            outer = self.stmts
            then_body = []
            self.stmts = then_body
            self.region(fall, join)
            after_then = self.snapshot()
            self.restore(start)
            else_body = []
            if join is not None and taken == join:
                after_else = start
            elif join is None:
                after_else = None             # the taken path continues outside the if
            else:
                self.stmts = else_body
                self.region(taken, join)
                after_else = self.snapshot()
            self.stmts = outer
            self.stmts.append(['if', negate(cond), then_body, else_body])
            if join is None:
                if not after_then[4]:
                    raise Fail('if without a join does not return')
                self.restore(start)
                b = taken
                continue
            self.merge([(after_then, then_body), (after_else, else_body)], join)
            if self.ended:
                return
            b = join
        if b is not None and b != stop and b >= len(self.words) and self.stmts and isinstance(self.stmts[-1], dict) \
                and self.stmts[-1].get('target') is not None:
            self.noreturn.add(self.stmts[-1]['target'])   # the function ends in a call: it never returns (fn_00bc2cb4)
            self.ended = True

    def vector_slot(self, vs, w, i):
        """One word of a vector element's trip through the stack (vector_slots)."""
        op, rt = w >> 26, (w >> 21) & 31
        if vs[0] == 'store':
            if op == 31 and (w >> 1) & 0x3FF == 199:
                v = self.vreg(rt)
                again = sum(k in self.vslots and self.vslots[k][0] == 'store' and x >> 26 == 31 and (x >> 1) & 0x3FF == 199
                            and (x >> 21) & 31 == rt for k, x in enumerate(self.words[i + 1:i + 12], i + 1))
                if again and 'vec_' in v.text:                 # two elements of one result: a variable (fn_005363a8)
                    name = f'v{len(self.vars)}'
                    self.vars.append(('vector float', name))
                    self.stmts.append(f'{name} = {v.text};')
                    v2 = Value(name, 'vec')
                    for r in range(32):
                        if self.vr[r] is v:
                            self.vr[r] = v2
                    v = v2
                self.vslot[i] = v
            else:
                self.vslot[i] = self.freg(rt)
            return True
        if vs[0] == 'address':
            self.set((w >> 16) & 31 if op in (30, 31) else rt, Value(str(s16(w & 0xFFFF)) if op == 14 and not (w >> 16) & 31 else '/*slot*/', 'int'))
            return True
        if vs[0] == 'ext' and vs[1] in self.vslot:
            self.fpr[rt] = Value(f'vec_extract({self.vslot[vs[1]].text}, {vs[2]})', 'float')
            self.ffresh.add(rt)
            return True
        if vs[0] == 'in' and vs[1] in self.vslot:
            v = Value('/*vec from*/', 'vec')
            v.element = self.vslot[vs[1]]
            self.vset(rt, v)
            return True
        if vs[0] == 'insert' and getattr(self.vreg((w >> 11) & 31), 'element', None) is not None:
            x = self.vreg((w >> 11) & 31).element.text
            self.vset(rt, Value(f'vec_insert({x}, {self.vreg((w >> 16) & 31).text}, {vs[1]})', 'vec'))
            return True
        return False

    def step(self, w, i):
        self.cur = i
        if i in self.switch_index:                   # rlwinm rI,x,2: x is the switch value
            self.switch_values[self.switch_index[i]] = self.reg((w >> 21) & 31)
        self.budget -= 1
        if self.budget < 0:                  # inlined shared tails can multiply without end
            raise Fail('too much duplicated code')
        op = w >> 26
        rt, ra, rb = (w >> 21) & 31, (w >> 16) & 31, (w >> 11) & 31
        d = s16(w & 0xFFFF)
        vs = self.vslots.get(i)
        if vs is not None and self.vector_slot(vs, w, i):
            return
        if op == 1:                                                  # alloca_frame's pseudo word
            name = f'v{len(self.vars)}'
            self.vars.append(('void*', name))
            self.stmts.append(f'{name} = __builtin_alloca({self.reg(ra).text});')
            v = Value(name, 'void*')
            self.set(rt, Value(f'(char*){name} + {d}', 'void*') if d else v)
            return
        if op in (10, 11):                                           # cmpli / cmpi
            l64 = (w >> 21) & 1
            crf = (w >> 23) & 7
            v = self.reg(ra)
            self.compared.add(ra)
            if op == 10:
                self.cr[crf] = (v, str(w & 0xFFFF), 'pointer' if l64 else 'unsigned')
            else:
                self.cr[crf] = (v, str(d), 'pointer' if l64 else 'signed')
            if l64 and d != 0 and v.origin is None and any(v is a for a in self.args.values()) \
                    and v.ctype not in ('ptr', 'addr'):
                v.ctype = 's64'               # an enum or a long long parameter (fn_0038f5d8)
            elif l64 and v.ctype not in ('u64', 's64'):
                self.pointer(v)               # a 64-bit compare is a pointer test
            return
        if op == 31 and ((w >> 1) & 0x3FF) in (0, 32):               # cmp / cmpl
            l64 = (w >> 21) & 1
            crf = (w >> 23) & 7
            kind = 'pointer' if l64 else ('signed' if ((w >> 1) & 0x3FF) == 0 else 'unsigned')
            va, vb = self.reg(ra), self.reg(rb)
            if l64:                                                  # a parameter compared with a 64-bit value
                for x, y in ((va, vb), (vb, va)):
                    if x.ctype in ('u64', 's64') and y.ctype in ('int', 'ptr') and any(
                            y is a and not self.access.get((k,)) for k, a in self.args.items()):
                        y.ctype, y.wide = x.ctype, True
            self.cr[crf] = (va, vb, kind)
            self.compared |= {ra, rb}
            return
        if op == 15 and ra != 0:                                     # addis rD,rA,imm
            base = self.reg(ra)
            if base.ctype == 'tls':                                  # high half of a thread-local's address
                v = Value('/*thread-local high*/', 'tlsha')
                v.tls_off = d << 16
                self.set(rt, v)
                return
            if base.ctype == 'toc':
                v = Value('TOC', 'toc')
                v.toc_off = getattr(base, 'toc_off', 0) + (d << 16)
                self.set(rt, v)
                return
            if base.ctype in ('ptr', 'addr', 'gaddr') and getattr(base, 'path', None) is not None and d > 0:
                # The high half of a member's offset (addis r9,r3,1; stw r0,-10796(r9)):
                # still an address in the object, for members past 32 KB.
                v = Value(f'(char*){paren(base)} + {d << 16}', 'addr', 1)
                v.flat = (base, d << 16)
                self.set(rt, v)
                return
            self.set(rt, Value(f'(int)({base.text}) + {d << 16}', 'int', 1))
            return
        if op in (24, 25, 26, 27) and w != NOP:                      # ori oris xori xoris
            v = self.reg(rt)
            imm = (w & 0xFFFF) << (16 if op in (25, 27) else 0)
            sym = '|' if op in (24, 25) else '^'
            if op in (24, 25) and getattr(v, 'const64', None) is not None:
                self.set(ra, const64(v.const64 | imm))
                return
            if op in (24, 25) and re.fullmatch(r'-?\d+', v.text):     # lis/li then ori: a constant
                self.set(ra, Value(str((int(v.text) | imm) & 0xFFFFFFFF), 'u32'))
                return
            wide = v.ctype in ('u64', 's64')
            result = Value(f'({"unsigned long long" if wide else "u32"})({v.text}) {sym} {imm:#x}', 'u64' if wide else 'u32', 1)
            if op == 24 and getattr(v, 'byte_of', None) and imm < 256 and imm & (imm - 1) == 0:
                result.bit_op = (v.byte_of, imm.bit_length() - 1, 1)   # sets one bool bitfield
            self.set(ra, result)
            return
        if op == 8:                                                  # subfic: imm - x
            v = Value(f'{d} - (int)({self.reg(ra).text})', 'int', 1)
            v.neg_of = self.reg(ra) if d == 0 else None              # and adde: x == 0
            self.set(rt, v)
            return
        if op == 7:                                                  # mulli
            self.set(rt, Value(f'(int)({self.reg(ra).text}) * {d}', 'int', 1))
            return
        if op == 21:                                                 # rlwinm
            self.rlwinm(w)
            return
        if op in (59, 63):                                           # floating point
            self.float_op(w)
            return
        if op == 28:                                                 # andi.
            v = self.reg(rt)
            res = Value(f'{paren(v)} & {w & 0xFFFF}', 'int', 1)
            self.set(ra, res)
            self.cr[0] = (res, '0', 'signed')
            return
        # Saving and restoring the condition register (the function keeps
        # comparisons in cr2-cr4 across calls): mfcr rX; stw rX,8(r1) ...
        # lwz rX,8(r1); mtcrf. Neither is part of the source.
        if op == 19 and (w >> 1) & 0x3FF in (449, 33):               # cror / crnor bt,ba,bb
            bt, ba, bb = rt, ra, rb
            if ba >> 2 != bb >> 2 or ba >> 2 not in self.cr:
                raise Fail('condition bits from two fields')
            negate_ = (w >> 1) & 0x3FF == 33
            if negate_ and ba != bb:
                raise Fail('crnor of two bits')
            self.crbits[bt] = (ba >> 2, frozenset({ba & 3, bb & 3}), negate_, self.cr[ba >> 2], self.cr.get(bt >> 2))
            return
        if op == 19 and w & 0x7FF == 0:                              # mcrf: a condition kept in another field
            self.cr[(w >> 23) & 7] = self.cr.get((w >> 18) & 7)
            if self.cr[(w >> 23) & 7] is None:
                del self.cr[(w >> 23) & 7]
            return
        if w in (0x7C0004AC, 0x7C2004AC, 0x4C00012C, 0x7C0006AC):
            self.stmts.append({0x7C0004AC: '__sync();', 0x7C2004AC: '__lwsync();', 0x4C00012C: '__isync();', 0x7C0006AC: '__eieio();'}[w])
            return
        if op == 31 and (w >> 1) & 0x3FF in (534, 662, 278) and not w & 1:   # lwbrx stwbrx dcbt
            base, off = (self.reg(rb), 0) if ra == 0 else (self.reg(ra), self.reg(rb))
            at = f'(void*)({base.text})' if off == 0 else f'(char*)({base.text}) + (int)({off.text})'
            if base.ctype in ('frame', 'toc'):
                raise Fail('byte-reversed access in the frame')
            if (w >> 1) & 0x3FF == 534:
                n = f't{len(self.calls)}r'
                self.vars.append(('u32', n := f'v{len(self.vars)}'))
                self.stmts.append(f'{n} = __lwbrx({at});')
                self.set(rt, Value(n, 'u32'))
            elif (w >> 1) & 0x3FF == 662:
                self.stmts.append(f'__stwbrx({at}, (u32)({self.reg(rt).text}));')
            else:
                self.stmts.append(f'__dcbt({at});')
            return
        if op == 31 and (w >> 1) & 0x3FF in (20, 84, 150, 214):      # lwarx ldarx stwcx. stdcx.: the intrinsics
            base, off = (self.reg(rb), None) if ra == 0 else (self.reg(ra), self.reg(rb))
            if base.ctype in ('frame', 'toc'):
                raise Fail('atomic access in the frame')
            at = f'(void*)({base.text})' if off is None else f'(void*)((char*)({base.text}) + (int)({off.text}))'
            wide = (w >> 1) & 0x3FF in (84, 214)
            n = f'v{len(self.vars)}'
            if (w >> 1) & 0x3FF in (20, 84):
                self.vars.append(('u64' if wide else 'u32', n))
                self.stmts.append(f'{n} = __l{"d" if wide else "w"}arx({at});')
                self.set(rt, Value(n, 'u64' if wide else 'u32'))
            else:
                self.vars.append(('int', n))
                self.stmts.append(f'{n} = __st{"d" if wide else "w"}cx({at}, ({"u64" if wide else "u32"})({self.reg(rt).text}));')
                self.stcx = n
            return
        if w & 0xFC1FFFFF == 0x7C180026 and i and self.words[i - 1] >> 26 == 31 and (self.words[i - 1] >> 1) & 0x3FF in (150, 214):
            v = Value('/*condition register*/', 'crsave')            # mfocrf rX,128; rlwinm rX,rX,0,2,2: did it store?
            v.stcx = self.stcx
            self.set(rt, v)
            return
        if w & 0xFC100FFF == 0x7C100026 and i + 1 < len(self.words) and self.words[i + 1] >> 26 == 21 \
                and (self.words[i + 1] >> 21) & 31 == rt and self.words[i + 1] & 0x7FE == 0x7FE and (self.words[i + 1] >> 11) & 31:
            v = Value('/*condition register*/', 'crsave')            # mfocrf; rlwinm: one bit as a value (fn_008d9a88)
            v.bit = self.branch_condition(12 << 21 | (((self.words[i + 1] >> 11) & 31) - 1) << 16)
            self.set(rt, v)
            return
        if w & 0xFC1FFFFF == 0x7C000026:                             # mfcr rX
            self.gpr[rt] = Value('/*condition register*/', 'crsave')
            return
        if op == 31 and (w >> 1) & 0x3FF == 144:                     # mtcrf
            return
        if op == 36 and ra == 1 and self.gpr.get(rt) is not None and self.gpr[rt].ctype == 'crsave':
            return
        if op == 32 and ra == 1 and 0 <= d < 48:                     # lwz from the linkage area: the saved CR
            self.gpr[rt] = Value('/*condition register*/', 'crsave')
            return
        if w == 0x7C0802A6:                                          # mflr r0
            self.gpr[0] = Value('/*return address*/', 'lr')
            return
        if w in (NOP, TOC_RESTORE, 0x7C0803A6, 0x60210000):                      # nop, TOC restore, mtlr r0
            return
        if op == 62 and ra == 1:                                     # stdu r1 / std rX,d(r1)
            if w & 3 == 1 and rt == 1:
                return
            if STACK_ARGS and w & 3 == 0 and LOCALS <= d < self.locals_base and d % 8 == 0 and rt not in (1, 2):
                self.stackvals[d] = self.reg(rt)                    # an outgoing stack argument
                return
            if w & 3 == 0 and rt != 1 and d in self.local64() and (self.gpr[rt] is not None or 3 <= rt <= 10):
                self.store(62, rt, Value('/*frame*/', 'frame'), d)  # a 64-bit local (read back, or its address taken)
                return
            frame = self.frame_size() or 0
            self.local64()
            if w & 3 == 0 and 3 <= rt <= 10 and d == frame + 48 + 8 * (rt - 3) and (
                    self.gpr[rt] is None or rt in self.byval_of and self.gpr[rt] is self.args.get(rt)):
                self.homes.add(rt)                                   # a parameter stored to its home slot
                return
            if w & 3 == 0 and rt >= 14 and self.gpr[rt] is not None and d < frame and d in self._lfds:
                self.slots[d] = ('int64', self.reg(rt))              # one kept over a call (fn_00071f54)
                return
            if w & 3 == 0 and (rt in (0, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12)) and d < frame \
                    and (self.gpr[rt] is not None or 3 <= rt <= 10 and d in self._lfds) \
                    and (self.gpr[rt] is None or self.gpr[rt].ctype != 'lr'):     # (a parameter not read before)
                self.slots[d] = ('int64', self.reg(rt))              # an integer on its way to fcfid
                return
            if w & 3 == 0 and (rt == 0 or rt == 2 or rt >= 14):  # r2: TOC saved around an indirect call
                return
            if w & 3 == 0 and 3 <= rt <= 10 and self.locals_base <= d < frame and self.gpr[rt] is None and not any(
                    x >> 16 & 31 == 1 and (32 <= x >> 26 <= 58 or x >> 26 == 14) and x != w and s16(x & 0xFFFC) == d
                    for x in self.words):
                # A parameter stored to a local nobody reads (fn_00a54924).
                name = f'keep{len(self.vars)}'
                self.vars.append(('volatile unsigned long long', name))
                v = self.reg(rt)
                if v.ctype == 'int':
                    v.ctype = 'u64'
                self.stmts.append(f'{name} = {v.text};')
                return
            raise Fail('spill')
        if op == 58 and w & 3 == 0 and ra == 1:                      # ld rX,d(r1)
            if self.slots.get(d, (None,))[0] == 'fctid':
                f = self.slots[d][1]
                v = Value(f'(u32)({f.text})', 'u32')                 # fctidz + clrldi: float to unsigned
                v.conv = True
                self.set(rt, v)
                return
            if d in self.local64() and d not in self.slots and (rt == 0 or 3 <= rt <= 12):
                self.set(rt, self.field('u64', Value('/*frame*/', 'frame'), d))   # a 64-bit local
                return
            if self.byval and (rt == 0 or 3 <= rt <= 12) and d >= (self.frame_size() or 0) + 48:
                self.set(rt, self.field('u64', Value('/*frame*/', 'frame'), d))   # a struct passed by value
                return
            if rt == 0 or rt >= 14:
                return
            raise Fail('stack load')
        if op == 54 and ra == 1:                                     # stfd fX,d(r1)
            if rt >= 14 and self.fpr.get(rt) is None:
                return                                               # saving a callee-saved register
            v = self.freg(rt)
            if getattr(v, 'f2i', None) is None:
                raise Fail('float spill')
            self.slots[d] = v.f2i
            return
        if op == 50 and ra == 1:                                     # lfd fX,d(r1)
            if rt >= 14 and self.slots.get(d, (None,))[0] != 'int64':
                self.fpr[rt] = None                                  # restoring a callee-saved register
                return
            if self.slots.get(d, (None,))[0] != 'int64':
                raise Fail('float stack load')
            v = Value(self.slots[d][1].text, 'bits')
            v.i2f = self.slots[d][1]
            self.fpr[rt] = v
            return
        if op == 32 and ra == 1 and not self.fargs:
            # A parameter past the eighth, in the caller's parameter area
            # above this function's frame (lwz r3,116(r1) in a leaf is the
            # ninth: fn_00b78d00). Read as a local, it lost the argument.
            off = d - (self.frame_size() or 0) - 48
            if off >= 0 and off % 8 == 4 and (off >= 64 or 3 + off // 8 in self.homes) \
                    and 3 + off // 8 not in self.byval_of:
                j = 3 + off // 8                                     # (or a parameter's own home slot)
                self.param(j)
                self.read_args.add(j)
                self.set(rt, self.args[j])
                self.fresh.discard(rt)          # r3 as a base register, not a result
                return
        # A float's bits read as a word, or a word's as a float, through the
        # red zone (stfs; lwz / stw; lfs): a union (fn_0006e634).
        if op == 52 and ra == 1 and d < 0 and (self.fpr.get(rt) is not None or 1 <= rt <= 13):
            self.slots[d] = ('fbits', self.freg(rt))
            return
        if op == 36 and ra == 1 and d < 0 and d not in self.slots and (self.gpr[rt] is not None or 3 <= rt <= 10):
            self.slots[d] = ('ibits', self.reg(rt))
            return
        if op == 32 and ra == 1 and d < 0 and self.slots.get(d, (None,))[0] == 'fbits':
            self.set(rt, Value(f'({{ union {{ float f; u32 u; }} _u; _u.f = ({self.slots[d][1].text}); _u.u; }})', 'u32'))
            return
        if op == 48 and ra == 1 and d < 0 and self.slots.get(d, (None,))[0] == 'ibits':
            self.fpr[rt] = Value(f'({{ union {{ u32 u; float f; }} _u; _u.u = ({self.slots[d][1].text}); _u.f; }})', 'float')
            return
        if op == 32 and ra == 1 and self.slots.get(d, (None,))[0] == 'fctiw':       # lwz after fctiwz/stfiwx
            v = Value(f'(int)({self.slots[d][1].text})', 'int')
            v.conv = True
            self.set(rt, v)
            return
        if op == 32 and ra == 1 and self.slots.get(d - 4, (None,))[0] == 'fctiw':   # lwz after fctiwz/stfd
            v = Value(f'(int)({self.slots[d - 4][1].text})', 'int')
            v.conv = True
            self.set(rt, v)
            return
        if op in (34, 40, 42) and ra == 1:                           # its low byte or halfword (fn_003e38f8)
            low = 3 if op == 34 else 2
            f = next((self.slots[d - k] for k in (low, low + 4) if self.slots.get(d - k, (None,))[0] == 'fctiw'), None)
            if f is not None:
                text = {34: f'(u8)({f[1].text})', 40: f'(u16)((short)({f[1].text}))', 42: f'(short)({f[1].text})'}[op]
                self.set(rt, Value(text, {34: 'u8', 40: 'u16', 42: 'int'}[op]))
                return
        if op == 14 and rt == 1 and ra == 1:                         # frame pop
            return
        if op == 14 and ra == 1 and d < 0:                           # an address in the red zone:
            v = Value('/*red zone*/', 'redzone')                     # a conversion's scratch slot
            v.redzone = d
            self.set(rt, v)
            return
        if op == 14 and ra == 1:
            self.set(rt, self.local_address(d - self.locals_base))
            return
        if op == 14:
            if ra == 0:
                self.set(rt, Value(str(d), 'int'))
                return
            base = self.reg(ra)
            if getattr(base, 'fidx', None) is not None:
                self.set(rt, self.indexed_local(base, base.fidx[0], base.fidx[1] + d))
                return
            if getattr(base, 'fbias', None) is not None:
                self.set(rt, self.local_address(base.fbias + d - self.locals_base))
                return
            if getattr(base, 'flat', None) is not None:              # a member past 32 KB
                base, d = base.flat[0], base.flat[1] + d
            if base.ctype == 'toc':
                if CONSTANTS is not None and any(x >> 26 == 31 and (x >> 1) & 0x3FF == 519 and (x >> 11) & 31 == rt
                                                 for x in self.words):
                    c = CONSTANTS(self.address, d + getattr(base, 'toc_off', 0), 'float')
                    if c is not None:                                 # a float constant on its way into a vector
                        v = Value('/*vec from*/', 'gaddr')
                        v.element = Value(c, 'float')
                        self.set(rt, v)
                        return
                raise Fail('address inside the TOC')
            if base.ctype == 'tlsha':                                 # a thread-local variable's address
                if not hasattr(base, 'tls_off'):
                    raise Fail('merged thread-local address')
                self.set(rt, self.address_of_tls(base.tls_off + d))
                return
            iv = getattr(base, 'iv', None)
            if iv is not None:                                       # the induction step
                index, stride, k = iv
                if d != stride:
                    raise Fail('offset from an induction variable')
                v = Value(f'(int)({index} + {k + 1}) * {stride}', 'int', 1)
                v.iv = (index, stride, k + 1)
                self.set(rt, v)
                return
            path = getattr(base, 'path', None)
            if base.ctype in ('ptr', 'addr', 'gaddr') and path is not None and d >= 0:
                self.addressed[path].add(d)                          # &p->f_d: a member's address
                if d in self.layouts.get(path, {}):
                    # Kept as a base of its own (not flattened into the object):
                    # the game computes such addresses once, as for an embedded
                    # sub-object, and so does GCC for this form.
                    v = Value(f'(&{base.text}->f_{d:x})', 'addr')
                    v.member = True
                    self.set(rt, v)
                    return
            if base.ctype in ('ptr', 'addr', 'gaddr'):
                self.set(rt, Value(f'(char*){paren(base)} + {d}', 'addr', 1))
            else:
                self.set(rt, Value(f'{paren(base)} + {d}', 'int', 1, origin=base))
            return
        if op == 15 and ra == 0:
            self.set(rt, Value(str(d << 16), 'int'))
            return
        if op == 32 and rt == 2:                                     # lwz r2,4(descriptor): callee's TOC
            base = self.reg(ra)
            if base.vt is None and d == 4:
                self.fp_desc = base                                  # a function pointer's descriptor
                return
            if base.vt is not None and base.vt[0] == 'vptr' and d == 4:
                self.fp_desc = base          # a word 0 taken for a vtable pointer: a function pointer (fn_00bc2c78)
                return
            v = self.field('u32', base, d)
            if v.vt is None or v.vt[0] != 'toc':
                raise Fail('r2 loaded from something other than a descriptor')
            return
        if w & 0xFC1FFFFF == 0x7C0903A6:                              # mtctr rS
            self.ctr = self.reg(rt)
            return
        if w == 0x4E800421:                                          # bctrl
            self.vcall()
            return
        if op in (58, 62) and w & 3 == 1 and ra not in (0, 1) and (op == 62 or ra != rt):      # ldu / stdu
            self.step(w - 1, i)
            self.step((14 << 26) | (ra << 21) | (ra << 16) | (w & 0xFFFC), i)
            return
        if op in UPDATE and ra not in (0, 1) and (ra != rt or op in (49, 51)) or op in UPDATE and op - 1 in STORES and ra not in (0, 1):
            # Load or store with update: the access at ra + d, then ra += d.
            self.step(w - (1 << 26), i)
            self.step((14 << 26) | (ra << 21) | (ra << 16) | (w & 0xFFFF), i)
            return
        if op in LOADS:
            self.load(op, rt, self.reg(ra), d)
            return
        if op == 58 and w & 3 == 0:
            self.set(rt, self.field('u64', self.reg(ra), d))
            return
        if op in STORES and (op != 62 or w & 3 == 0):
            self.store(op, rt, self.reg(ra), d)
            return
        if op == 4:
            if VEC_LIB:
                self.vector_lib(w)
            else:
                self.vector_op(w)
            return
        if op == 31 and (w >> 1) & 0x3FF in (103, 359) and rt >= 20 and ra == 1                 and getattr(self.reg(rb), 'text', '') in self.vsaves:     # restoring a callee-saved register
            self.vr[rt] = None
            return
        if op == 31 and (w >> 1) & 0x3FF in (231, 487) and rt >= 20 and ra == 1 and self.vr[rt] is None:
            self.vsaves.add(self.reg(rb).text)                       # saving a callee-saved register
            return
        if op == 31 and (w >> 1) & 0x3FF in (103, 359):                # lvx / lvxl
            if VEC_LIB and ra == 0 and i in self.vconst:                # a constant in the original's data
                v = Value(vmath.literal(self.vconst[i]), 'vec')
                v.node = self.vconst[i]
                self.vr[rt] = v
                self.vfresh.add(rt)
                return
            base, off = self.vector_address(ra, rb)
            at = off + getattr(base, 'fbias', 0) if base.ctype == 'frame' else (getattr(base, 'redzone', None) or 0) + off \
                if base.ctype == 'redzone' else 0
            if at < 0 and at % 16 == 0 and self.slots.get(at, (None,))[0] in ('fbits', 'vin'):
                # floats stored in the red zone and read as a vector (fn_00f5ccd8, fn_00d31904)
                f = [self.slots.get(at + 4 * k, (None,)) for k in range(4)]
                if all(x[0] is None for x in f[1:]):
                    self.vset(rt, Value(f'hk_float({f[0][1].text})', 'vec'))
                    return
                if all(x[0] in ('fbits', 'vin') or x[0] == 'ibits' and x[1].text == '0' for x in f):
                    self.vset(rt, Value('hk_set4(' + ', '.join('0.0f' if x[0] == 'ibits' else x[1].text for x in f) + ')', 'vec'))
                    return
            self.vset(rt, self.field('vec', base, off))
            return
        if op == 31 and (w >> 1) & 0x3FF in (231, 487):                # stvx / stvxl
            base, off = self.vector_address(ra, rb)
            value = self.vreg(rt)
            at = off + self.locals_base + base.local_off if getattr(base, 'local_off', None) is not None else \
                off + getattr(base, 'fbias', 0) if base.ctype == 'frame' else -1
            if at >= (self.frame_size() or 0) + 48 and at % 16 == 0 and at not in self.vhomes \
                    and any(value is v for v in self.vargs.values()):
                self.local_refs -= getattr(base, 'local_off', None) is not None
                self.vhomes[at] = value.text                 # a vector parameter read as memory
                return
            target = self.field('vec', base, off)
            self.stmts.append(f'{target.text} = {self.vreg(rt).text};')
            return
        if op == 31 and (w >> 1) & 0x3FF == 199:                       # stvewx: one element
            base, off = self.vector_address(ra, rb)
            if base.ctype == 'frame' and getattr(base, 'fidx', None) is None:
                # vec_extract: the element through a stack slot (fn_0001b2c0).
                self.slots[off + getattr(base, 'fbias', 0)] = ('vext', self.vreg(rt))
                return
            addr = self.element_address(base, off)
            self.stmts.append(f'vec_ste({self.vreg(rt).text}, 0, {addr});')
            return
        if op == 31 and (w >> 1) & 0x3FF in (71, 7, 39, 519, 775, 551, 807):   # lvewx/lvebx/lvehx, lvlx(l), lvrx(l)
            xo = (w >> 1) & 0x3FF
            base, off = self.vector_address(ra, rb)
            slot = self.slots.get(off + getattr(base, 'fbias', 0)) if base.ctype == 'frame' else \
                self.slots.get(base.redzone + off) if getattr(base, 'redzone', None) is not None else \
                self.slots.get(self.locals_base + base.local_off + off) if getattr(base, 'local_off', None) is not None else None
            if xo == 519 and off == 0 and getattr(base, 'element', None) is not None:
                slot = ('vin', base.element)
                xo = 71
            if xo == 71 and slot is not None and slot[0] == 'vin':
                v = Value('/*vec from*/', 'vec')
                v.element = slot[1]
                self.vset(rt, v)
                return
            if xo in (7, 39):
                raise Fail(f'op 31/{xo}')
            addr = self.element_address(base, off)
            name = {71: 'vec_lde', 519: 'vec_lvlx', 775: 'vec_lvlxl', 551: 'vec_lvrx', 807: 'vec_lvrxl'}[xo]
            self.vset(rt, Value(f'{name}(0, {addr})', 'vec'))
            return
        if op == 31 and (w >> 1) & 0x3FF in (21, 149) and ra != 1:      # ldx / stdx
            base = self.sum(self.reg(ra), self.reg(rb)) if ra else self.reg(rb)
            if (w >> 1) & 0x3FF == 21:
                self.set(rt, self.field('u64', base, 0))
            else:
                self.store(62, rt, base, 0)
            return
        if op == 31 and (w >> 1) & 0x3FF in INDEXED and ra == 1 and re.fullmatch(r'\d+', self.reg(rb).text):
            # A local variable, its offset in a register shared with a vector access.
            dform, d = INDEXED[(w >> 1) & 0x3FF], int(self.reg(rb).text)
            (self.load if dform in LOADS else self.store)(dform, rt, self.reg(1), d)
            return
        if op == 31 and (w >> 1) & 0x3FF in INDEXED and ra != 1:
            # Indexed load or store: the access at 0(ra + rb).
            base = self.sum(self.reg(ra), self.reg(rb)) if ra else self.reg(rb)
            dform = INDEXED[(w >> 1) & 0x3FF]
            (self.load if dform in LOADS else self.store)(dform, rt, base, 0)
            return
        if op == 31:
            xo = (w >> 1) & 0x3FF
            if xo == 444 and rt == rb:                               # mr
                v = self.gpr[rt] if self.gpr[rt] is not None else self.reg(rt)
                self.set(ra, v)
                return
            if xo == 371 and w & 0x001FF800 == 0x000C4000:           # mftb (the SDK's __mftb() block)
                name = f'v{len(self.vars)}'
                self.vars.append(('unsigned long long', name))
                if w & 1:                                            # marked by mftb_blocks: the retry loop
                    self.stmts.append(f'__asm__ volatile ("1: mftb %0\\n\\tcmpwi 7, %0, 0\\n\\tbeq- 7, 1b" : "=r"({name}) : : "cr7");')
                else:                                                # a plain mftb (Havok's timers)
                    self.stmts.append(f'__asm__ volatile ("mftb %0" : "=r"({name}));')
                self.set(rt, Value(name, 'u64'))
                return
            if xo == 4:                                              # tw: a literal asm trap (breakpoint)
                self.stmts.append(f'__asm__ volatile ("tw {rt},{ra},{rb}");')
                return
            if xo == 202 and rb == 0:                                # addze after srawi: signed x / 2^n
                s_ = getattr(self.reg(ra), 'sra_of', None)
                if s_ is None:
                    raise Fail('addze')
                self.set(rt, Value(f'(int)({s_[0].text}) / {1 << s_[1]}', 'int', 1))
                if w & 1:
                    self.cr[0] = (self.gpr[rt], '0', 'signed')
                return
            if xo == 75:                                             # mulhw by a constant: part of x / d
                a_, b_ = self.reg(ra), self.reg(rb)
                if re.fullmatch(r'\d+', a_.text) and not re.fullmatch(r'\d+', b_.text):
                    a_, b_ = b_, a_
                if not re.fullmatch(r'\d+', b_.text):
                    raise Fail('mulhw')
                m = int(b_.text) & 0xFFFFFFFF
                v = Value(f'(int)(((long long)(int)({a_.text}) * {m - (1 << 32) if m >> 31 else m}) >> 32)', 'int', 1)
                v.smulhi = (a_, m, 0)
                self.set(rt, v)
                return
            if xo == 11:                                             # mulhwu by a constant: x / d
                a_, b_ = self.reg(ra), self.reg(rb)
                if re.fullmatch(r'\d+', a_.text) and not re.fullmatch(r'\d+', b_.text):
                    a_, b_ = b_, a_
                if not re.fullmatch(r'\d+', b_.text):
                    raise Fail('mulhwu')
                m = int(b_.text) & 0xFFFFFFFF
                d = udivisor(m, 0)
                text = f'(u32)({a_.text}) / {d}u' if d else f'(u32)(((unsigned long long)(u32)({a_.text}) * {m}u) >> 32)'
                v = Value(text, 'u32', 1)
                v.mulhi = (a_, m)
                self.set(rt, v)
                return
            if xo in (922, 954):                                     # extsh / extsb
                v = self.reg(rt)
                t = 'short' if xo == 922 else 'signed char'
                self.set(ra, Value(f'(int)({t})({v.text})', 'int'))
                if w & 1:
                    self.cr[0] = (self.gpr[ra], '0', 'signed')
                return
            if xo == 824:                                            # srawi
                n = rb
                x = self.reg(rt)
                self.set(ra, Value(f'(int)({x.text}) >> {n}', 'int', 1))
                self.gpr[ra].sra_of = (x, n)                         # with addze after it: x / 2^n
                sm = getattr(x, 'smulhi', None)
                if sm is not None and sm[2] == 0:
                    self.gpr[ra].smulhi = (sm[0], sm[1], n)
                if n == 31:
                    self.gpr[ra].sign_of = x                         # 0 or -1: the start of abs(x)
                if w & 1:
                    self.cr[0] = (self.gpr[ra], '0', 'signed')
                return
            if xo in (28, 316, 124, 60) or (xo == 444 and rt != rb):  # and xor nor andc or
                a, b = self.reg(rt), self.reg(rb)
                text = {28: f'(u32)({a.text}) & (u32)({b.text})', 316: f'(u32)({a.text}) ^ (u32)({b.text})',
                        124: f'~((u32)({a.text}) | (u32)({b.text}))', 60: f'(u32)({a.text}) & ~(u32)({b.text})',
                        444: f'(u32)({a.text}) | (u32)({b.text})'}[xo]
                wide = any(x.ctype in ('u64', 's64') and getattr(x, 'const64', None) is None or getattr(x, 'const64', 0) >> 32
                           for x in (a, b))
                if wide:                                             # doublewords: all 64 bits
                    text = text.replace('(u32)(', '(unsigned long long)(')
                result = Value(text, 'u64' if wide else 'u32', 1)
                if xo == 316:                                        # (x >> 31) ^ x: abs(x) after the subtraction
                    for t_, x_ in ((a, b), (b, a)):
                        if getattr(t_, 'sign_of', None) is x_:
                            result.abs_of = (x_, t_)
                if xo == 28:                                         # and with ~bit: clears one bool bitfield
                    for byte, mask in ((a, b), (b, a)):
                        if getattr(byte, 'byte_of', None) and re.fullmatch(r'\d+', mask.text):
                            cleared = ~int(mask.text) & 0xFF
                            if cleared and cleared & (cleared - 1) == 0:
                                result.bit_op = (byte.byte_of, cleared.bit_length() - 1, 0)
                self.set(ra, result)
                if w & 1:
                    self.cr[0] = (self.gpr[ra], '0', 'signed')
                return
            if xo == 983:                                            # stfiwx: a float converted to int, stored
                f = getattr(self.freg(rt), 'f2i', None)
                if f is None or f[0] != 'fctiw':
                    raise Fail('stfiwx of a non-conversion')
                base = self.sum(self.reg(ra), self.reg(rb)) if ra else self.reg(rb)
                if getattr(base, 'local_off', None) is not None:
                    self.local_refs -= 1                             # only the conversion's slot
                    self.slots[self.locals_base + base.local_off] = f
                    return
                if getattr(base, 'redzone', None) is not None:
                    self.slots[base.redzone] = f
                    return
                target = self.field('u32', base, 0)
                self.stmts.append(f'{target.text} = (u32)((int)({f[1].text}));')
                return
            if xo in (136, 138) and not w & 1:                       # subfe / adde: a carry as a truth value
                a_, b_ = self.reg(ra), self.reg(rb)
                for y, x in ((a_, b_), (b_, a_)):
                    of = getattr(y, 'less1' if xo == 136 else 'neg_of', None)
                    if of is not None and of is x:
                        z = '0ll' if x.ctype in ('u64', 's64') else '0'
                        self.set(rt, Value(f'({x.text}) {"!=" if xo == 136 else "=="} {z}', 'int', 1))
                        return
                raise Fail(f'op 31/{xo}')
            if xo == 26:                                             # cntlzw
                v = Value(f'__builtin_clz({self.reg(rt).text})', 'u32')
                v.clz_of = self.reg(rt)
                self.set(ra, v)
                return
            if w == 0x7FE00008:                                      # trap
                self.stmts.append('__builtin_trap();')
                return
            if xo == 104:                                            # neg
                self.set(rt, Value(f'-(int)({self.reg(ra).text})', 'int', 1))
                return
            if xo in (459, 491):                                     # divwu / divw
                a_, b_ = self.reg(ra), self.reg(rb)
                text = f'(u32)({a_.text}) / (u32)({b_.text})' if xo == 459 else f'(int)({a_.text}) / (int)({b_.text})'
                self.set(rt, Value(text, 'u32' if xo == 459 else 'int', 1))
                if w & 1:
                    self.cr[0] = (self.gpr[rt], '0', 'signed')
                return
            if xo == 233:                                            # mulld
                self.set(rt, Value(f'(long long)({self.reg(ra).text}) * (long long)({self.reg(rb).text})', 's64', 1))
                return
            if xo in (457, 489):                                     # divdu / divd
                t = 'unsigned long long' if xo == 457 else 'long long'
                self.set(rt, Value(f'({t})({self.reg(ra).text}) / ({t})({self.reg(rb).text})', 'u64' if xo == 457 else 's64', 1))
                return
            if xo == 58:                                             # cntlzd
                self.set(ra, Value(f'__builtin_clzll({self.reg(rt).text})', 'int'))
                return
            if xo == 73:                                             # mulhd by a constant: part of x / d
                a_, b_ = self.reg(ra), self.reg(rb)
                if re.fullmatch(r'\d+(?:u?ll)?', a_.text, re.I):
                    a_, b_ = b_, a_
                m_ = re.fullmatch(r'(\d+)(?:u?ll)?', b_.text, re.I)
                if not m_:
                    raise Fail('mulhd')
                v = Value('/*mulhd*/', 's64', 1)
                v.smulhi64 = (a_, int(m_.group(1)) & 0xFFFFFFFFFFFFFFFF, 0)
                self.set(rt, v)
                return
            if xo == 235:                                            # mullw
                self.set(rt, Value(f'(int)({self.reg(ra).text}) * (int)({self.reg(rb).text})', 'int', 1))
                return
            if xo in (27, 539, 794):                                 # sld srd srad
                a, b = self.reg(rt), self.reg(rb)
                text = {27: f'(unsigned long long)({a.text}) << (int)({b.text})',
                        539: f'(unsigned long long)({a.text}) >> (int)({b.text})',
                        794: f'(long long)({a.text}) >> (int)({b.text})'}[xo]
                self.set(ra, Value(text, 'u64' if xo != 794 else 's64', 1))
                if w & 1:
                    self.cr[0] = (self.gpr[ra], '0', 'signed')
                return
            if xo in (24, 536, 792):                                 # slw srw sraw
                a, b = self.reg(rt), self.reg(rb)
                text = {24: f'(u32)({a.text}) << (int)({b.text})', 536: f'(u32)({a.text}) >> (int)({b.text})',
                        792: f'(int)({a.text}) >> (int)({b.text})'}[xo]
                self.set(ra, Value(text, 'int' if xo == 792 else 'u32', 1))
                return
            if xo == 986:                                            # extsw
                v = self.reg(rt)
                if v.ctype in ('u32', 'ptr'):
                    v = Value(f'(int){paren(v)}', 'int')
                elif v.call is not None:
                    v.call['type'] = 'int'
                    v.ctype = 'int'
                elif v.ctype == 'int' and any(v is a for a in self.args.values()):
                    # A parameter the ABI hands over sign-extended needs no
                    # extsw: it was unsigned.
                    v.ctype = 'u32'
                    v = Value(f'(int){paren(v)}', 'int')
                self.set(ra, v)
                return
            if xo in (266, 40):                                      # add, subf
                a, b = self.reg(ra), self.reg(rb)
                if xo == 266:
                    self.set(rt, self.sum(a, b))
                    return
                sm, sg = getattr(b, 'smulhi64', None), getattr(a, 'sra63_of', None)
                if sm is not None and sg is not None and (sg is sm[0] or sg.text == sm[0].text):
                    d = sdivisor64(sm[1], sm[2])
                    if d is None:
                        raise Fail('mulhd')
                    self.set(rt, Value(f'(long long)({sm[0].text}) / {d}', 's64', 1))
                    return
                sm, sg = getattr(b, 'smulhi', None), getattr(a, 'sra_of', None)
                if sm is not None and sg is not None and sg[1] == 31 and (sg[0] is sm[0] or sg[0].text == sm[0].text):
                    d = sdivisor(sm[1], sm[2])
                    if d:
                        self.set(rt, Value(f'(int)({sm[0].text}) / {d}', 'int', 1))
                        if w & 1:
                            self.cr[0] = (self.gpr[rt], '0', 'signed')
                        return
                # GCC's abs(x): t = x >> 31; (t ^ x) - t, or t - (t ^ x) for -abs(x).
                for y_, t_, neg in ((b, a, False), (a, b, True)):
                    ab = getattr(y_, 'abs_of', None)
                    if ab is not None and ab[1] is t_:
                        text = f'__builtin_abs((int)({ab[0].text}))'
                        self.set(rt, Value(f'-{text}' if neg else text, 'int', 1 if neg else 0))
                        if neg:
                            self.gpr[rt].negabs_of = ab[0]
                        return
                self.set(rt, Value(f'(int)({b.text}) - (int)({a.text})', 'int', 1))
                return
            if xo in (826, 827):                                     # sradi
                n = ((w >> 11) & 31) | ((w >> 1) & 1) << 5
                v = self.reg(rt)
                inner = getattr(v, 'shl32_of', None)
                if getattr(v, 'smulhi64', None) is not None:
                    r_ = Value('/*mulhd*/', 's64', 1)
                    r_.smulhi64 = (v.smulhi64[0], v.smulhi64[1], n)
                    self.set(ra, r_)
                    return
                if inner is not None and n >= 32:
                    na = getattr(inner, 'negabs_of', None)
                    if na is not None and n == 63:          # GCC's x != 0 ? -1 : 0 (fn_00034a54)
                        text = f'((int)({na.text}) != 0 ? -1 : 0)'
                    else:
                        text = f'(int)({inner.text}) >> {n - 32}'
                    self.set(ra, Value(text, 'int', 1))
                else:
                    r_ = Value(f'(long long)({v.text}) >> {n}', 's64', 1)
                    if n == 63:
                        r_.sra63_of = v
                    self.set(ra, r_)
                if w & 1:
                    self.cr[0] = (self.gpr[ra], '0', 'signed')
                return
            raise Fail(f'op 31/{xo}')
        if op == 30 and (w >> 2) & 7 == 2:                           # rldic: a zero-extended word shifted up
            sh = ((w >> 11) & 31) | (((w >> 1) & 1) << 5)
            mb = ((w >> 6) & 31) | (((w >> 5) & 1) << 5)
            if mb != 32 - sh or not sh:
                raise Fail('rldic')
            self.set(ra, Value(f'(unsigned long long)(u32)({self.reg(rt).text}) << {sh}', 'u64', 1))
            if w & 1:
                self.cr[0] = (self.gpr[ra], '0', 'signed')
            return
        if op == 30 and (w >> 2) & 7 == 1:                           # rldicr: sldi / clrrdi
            sh = ((w >> 11) & 31) | (((w >> 1) & 1) << 5)
            me = ((w >> 6) & 31) | (((w >> 5) & 1) << 5)
            x = self.reg(rt)
            if me == 63 - sh and sh:
                self.set(ra, Value(f'(unsigned long long)({x.text}) << {sh}', 'u64', 1))
                if sh == 32 and re.fullmatch(r'-?\d+', x.text):   # the high word of a 64-bit constant
                    self.set(ra, const64((int(x.text) & 0xFFFFFFFF) << 32))
                    return
                if sh == 32:
                    self.gpr[ra].shl32_of = x                      # a word moved up: sradi takes its sign
            elif sh == 0:
                mask = (2**64 - 1) & ~((1 << (63 - me)) - 1)
                self.set(ra, Value(f'(unsigned long long)({x.text}) & {mask:#x}ULL', 'u64', 1))
            else:
                x_ = f'(unsigned long long)({x.text})'
                mask = (2**64 - 1) & ~((1 << (63 - me)) - 1)
                self.set(ra, Value(f'(({x_} << {sh}) | ({x_} >> {64 - sh})) & {mask:#x}ULL', 'u64', 1))
            if w & 1:
                self.cr[0] = (self.gpr[ra], '0', 'signed')
            return
        if op == 30 and (w >> 2) & 7 == 3:                           # rldimi: a 64-bit bit field insert
            sh = ((w >> 11) & 31) | (((w >> 1) & 1) << 5)
            mb = ((w >> 6) & 31) | (((w >> 5) & 1) << 5)
            me = 63 - sh
            if me < mb or w & 1:
                raise Fail('rldimi')
            old, src = self.reg(ra), self.reg(rt)
            mask = ((1 << (64 - mb)) - 1) & ~((1 << (63 - me)) - 1)
            v = Value(f'((unsigned long long)({old.text}) & {~mask & (2**64 - 1):#x}ULL) | '
                      f'(((unsigned long long)({src.text}) << {sh}) & {mask:#x}ULL)', 'u64', 1)
            v.bf_insert = (old, src, mb, me - mb + 1)
            self.set(ra, v)
            return
        if op == 30 and (w >> 2) & 7 == 0:                           # rldicl
            sh = ((w >> 11) & 31) | (((w >> 1) & 1) << 5)
            mb = ((w >> 6) & 31) | (((w >> 5) & 1) << 5)
            v = self.reg(rt)
            if sh == 0 and mb == 32 and getattr(v, 'conv', False):  # clrldi 32 after a conversion
                self.set(ra, v)
                return
            if sh == 0 and mb == 32:                                 # clrldi 32: a pointer
                if v.ctype == 'addr':
                    v = Value(v.text, 'ptr', v.prec)
                else:
                    self.pointer(v)
                    if v.origin is not None and v.ctype == 'ptr' and v.text.startswith('('):
                        pass
                self.set(ra, v)
                return
            if sh == 0 and mb in (48, 56):
                t = 'u16' if mb == 48 else 'u8'
                self.set(ra, Value(f'({t}){paren(v)}', t))
                return
            if mb == 63 and getattr(v, 'byte_of', None) and (sh == 0 or 57 <= sh <= 63):
                base, off = v.byte_of                                # one bool bitfield of the byte
                self.set(ra, Value(f'(int)FIELD(BF8, {paren(base)}, {off}).b{(64 - sh) % 64}', 'int'))
                return
            # Bit fields of a 32-bit value: rotate right by 64 - sh, keep 64 - mb bits.
            n, width = (64 - sh) % 64, 64 - mb
            mh = getattr(v, 'mulhi', None)
            if mh is not None and mb > 32 and n + width <= 32 and n > 0:   # srwi of a high product
                d = udivisor(mh[1], n)
                if d:
                    self.set(ra, Value(f'(u32)({mh[0].text}) / {d}u', 'u32', 1))
                    if w & 1:
                        self.cr[0] = (self.gpr[ra], '0', 'signed')
                    return
            if sh == 1 and mb == 63 and v.ctype == 'u64':            # the top bit of a 64-bit value
                self.set(ra, Value(f'(u32)({paren(v)} >> 63)', 'u32', 1))
                if w & 1:
                    self.cr[0] = (self.gpr[ra], '0', 'signed')
                return
            if v.ctype == 'u64' and width <= 32 and n + width > 32:  # bits of a doubleword (ld)
                # A 64-bit value's own high bits: shifted in 64 bits, not
                # cut to 32 first (rldicl r9,r0,1,63 after ld is the sign
                # bit of the doubleword, fn_001a1620).
                x = f'({v.text} >> {n})'
                text = f'(int){x}' if n + width == 64 else f'(int)({x} & {(1 << width) - 1:#x})'
                self.set(ra, Value(text, 'int', 1))
                if w & 1:
                    self.cr[0] = (self.gpr[ra], '0', 'signed')
                return
            if sh == 1 and mb == 63:                                 # the sign bit (sign-extended value)
                # A negation, sum or difference whose sign is read in 64 bits:
                # GCC computed it on the doubleword, as its own idiom for
                # x != 0 or x == C of a narrow value does (neg; rldicl 1,63,
                # fn_007a1a2c; xori; addi -1; rldicl 1,63, fn_00c2a9b4). In
                # 32 bits GCC reads bit 31 instead (rldicl 33,63).
                w64 = _wide64(v.text)
                if w64 is not None:
                    self.set(ra, Value(f'(u32)((unsigned long long)({w64}) >> 63)', 'u32', 1))
                    if w & 1:
                        self.cr[0] = (self.gpr[ra], '0', 'signed')
                    return
                n, width = 31, 1
            if mb > 32 and n + width <= 32 and v.ctype == 'u64':    # bits of a 64-bit value: ld, rldicl
                x = paren(v) if n == 0 else f'({paren(v)} >> {n})'
                # A field ending at bit 31 is the low word shifted (fn_00336450).
                text = f'(u32)({paren(v)}) >> {n}' if n + width == 32 and n else \
                    f'(u32)({x})' if n + width == 32 else f'(u32)({x} & {(1 << width) - 1:#x})'
                self.set(ra, Value(text, 'u32', 1))
                if w & 1:
                    self.cr[0] = (self.gpr[ra], '0', 'signed')
                return
            if mb > 32 and n + width <= 32:
                x = f'(u32)({v.text})' if n == 0 else f'((u32)({v.text}) >> {n})'
                text = x if n + width == 32 else f'{x} & {(1 << width) - 1:#x}'
                self.set(ra, Value(text, 'u32', 1))
                if w & 1:
                    self.cr[0] = (self.gpr[ra], '0', 'signed')
                return
            rot = getattr(v, 'rot64', None)
            if rot is not None and mb == 0 and (rot[1] + sh) % 64 == 0:
                x, by, first = rot
                m = (1 << (64 - first)) - 1
                m = (m >> by | m << (64 - by)) & (2**64 - 1)
                self.set(ra, Value(f'(unsigned long long)({x.text}) & {m:#x}ULL', 'u64', 1))
                if w & 1:
                    self.cr[0] = (self.gpr[ra], '0', 'signed')
                return
            if v.ctype in ('u64', 's64') and not (n + width > 64 and not w & 1 and mb < 32):   # any other mask (and rotate) of a doubleword
                sh = (64 - n) % 64
                x = f'(unsigned long long)({v.text})'
                rot = x if sh == 0 else f'(({x} << {sh}) | ({x} >> {64 - sh}))'
                self.set(ra, Value(f'({rot} & {(1 << (64 - mb)) - 1:#x}ULL)', 'u64', 1))
                if w & 1:
                    self.cr[0] = (self.gpr[ra], '0', 'signed')
                return
            if n + width <= 64:                                      # a field of a doubleword of another type
                x = f'(unsigned long long)({v.text})'
                x = f'({x} >> {n})' if n else x
                self.set(ra, Value(x if n + width == 64 else f'({x} & {(1 << width) - 1:#x}ULL)', 'u64', 1))
                if w & 1:
                    self.cr[0] = (self.gpr[ra], '0', 'signed')
                return
            if not w & 1:
                # rldicl, then rotldi back: bits inside a doubleword cleared (fn_0017ba70).
                r_ = Value('/*rot64*/', 'u64', 1)
                r_.rot64 = (v, sh, mb)
                self.set(ra, r_)
                return
            raise Fail('rldicl')
        if w == 0x44000002:                                          # sc: an lv2 system call (SDK macros)
            num = self.gpr[11]
            if num is None or not re.fullmatch(r'\d+', num.text):
                raise Fail('sc without a number')
            own = self.arity(self.address)[0]
            ins = []
            for r in range(3, 11):                                   # arguments: r3 up, no gaps
                if self.gpr[r] is None and (r - 3 >= own or self.made_call or getattr(self, 'made_sc', False)):
                    break
                if num.text in ('104', '108', '141') and r > 3:      # unlock, signal, usleep: one argument
                    break
                ins.append(r)
            for r in ins:
                self.reg(r)
            self.made_sc = True
            name = f'v{len(self.vars)}'
            self.vars.append(('unsigned long long', name))
            binds = ' '.join(f'register unsigned long long sc{r} __asm__("{r}") = (unsigned long long)({self.gpr[r].text});'
                             for r in ins if r != 3)
            first = f'register unsigned long long sc3 __asm__("3") = (unsigned long long)({self.gpr[3].text});' if 3 in ins \
                else 'register unsigned long long sc3 __asm__("3");'
            inputs = ', '.join(f'"r"(sc{r})' for r in ins if r != 3)
            self.stmts.append('{ ' + first + ' ' + binds + f' register unsigned long long sc11 __asm__("11") = {num.text}; '
                              f'__asm__ volatile ("sc" : "+r"(sc3), "+r"(sc11){" : " + inputs if inputs else " :"} : '
                              '"r0", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); '
                              f'{name} = sc3; }}')
            for r in list(range(0, 13)):
                if r not in (1, 2):
                    self.gpr[r] = None
            self.set(3, Value(name, 'u64'))
            return
        if op == 18 and w & 3 == 1:
            following = self.words[i + 1] if i + 1 < len(self.words) else BLR
            self.call(branch_target(self.address + 4 * i, w), local=following not in (NOP, TOC_RESTORE))
            return
        if op in (12, 13):                                           # addic(.)
            v = self.sum(self.reg(ra), Value(str(d), 'int'))
            v.less1 = self.reg(ra) if d == -1 else None              # and subfe: x != 0
            self.set(rt, v)
            if op == 13:
                self.cr[0] = (self.gpr[rt], '0', 'signed')
            return
        if op == 23 and w & 0x7FE == 62 and not w & 1:               # rotlw
            v, by = self.reg(rt), self.reg(rb)
            if v.text == '-2':
                self.set(ra, Value(f'~(1 << (int)({by.text}))', 'int', 1))
            else:
                self.set(ra, Value(f'((u32)({v.text}) << (int)({by.text})) | ((u32)({v.text}) >> (32 - (int)({by.text})))', 'u32', 1))
            return
        raise Fail(f'opcode {op}')

    def load(self, op, rt, base, d):
        v = self.field(LOADS[op], base, d)
        if op == 34 and base.ctype not in ('frame', 'redzone') and getattr(base, 'local_off', None) is None:
            v = Value(v.text, v.ctype, v.prec, v.call, v.origin, v.vt)
            v.byte_of = (base, d)
        if op in (48, 50):
            self.fpr[rt] = v
            self.ffresh.add(rt)
            if rt == 1 and base is self.gpr[3]:
                self.fresh.discard(3)           # r3 as the float result's address, not a result (fn_00aa7820)
        else:
            self.set(rt, v)

    def store(self, op, rt, base, d):
        if base.ctype == 'toc':
            raise Fail('store into the TOC')
        value = self.freg(rt) if op in (52, 54) else self.reg(rt)
        if op == 52 and base.ctype == 'frame' and d < 0 and d % 16 == 0 \
                and any(w >> 26 == 31 and (w >> 1) & 0x3FF == 71 for w in self.words):
            self.slots[d] = ('vin', value)
            return
        if op == 52 and base.ctype == 'frame' and d % 16 == 0 and 0x38000000 | d in {w & 0xFC1FFFFF for w in self.words} \
                and any(w >> 26 == 31 and (w >> 1) & 0x3FF == 71 and (w >> 16) & 31 == 1 for w in self.words):
            self.slots[d] = ('vin', value)                 # on its way into a vector (lvewx)
            return
        if STACK_ARGS and base.ctype == 'frame' and LOCALS <= d < self.locals_base:
            if op not in (62, 36) or (op == 62) != (d % 8 == 0):
                raise Fail('stack argument store')
            self.stackvals[d // 8 * 8] = value                # an outgoing argument
            return
        bfi = getattr(value, 'bf_insert', None)
        if bfi is not None and op == 62:
            target = self.field('u64', base, d)
            if bfi[0].text == target.text:
                self.stmts.append(f'((BF64<{bfi[2]}, {bfi[3]}>*)(&{target.text}))->b = {"(int)" if CTYPES.get(bfi[1].ctype) == "void*" else ""}{paren(bfi[1])};')
                return
        bit = getattr(value, 'bit_op', None)
        if op == 38 and bit is not None and (bit[0][0] is base or bit[0][0].text == base.text) and bit[0][1] == d:
            self.stmts.append(f'FIELD(BF8, {paren(base)}, {d}).b{bit[1]} = {bit[2]};')
            return
        ctype = STORES[op]
        if ctype == 'u32' and value.ctype in ('ptr', 'addr', 'gaddr'):
            ctype = 'void*'
        target = self.field(ctype, base, d)
        if getattr(target, 'cast', None) is not None:
            ctype = target.cast
        text = value.text if ctype in ('float', 'double') else f'({ctype})({value.text})'
        # A live value that reads the field being written would read the new
        # value if left as an expression (x = p->f - 40; p->f = x; g(p->f - 40)):
        # another value is held in a variable first, and a register holding
        # the stored value itself now equals the field.
        place = re.escape(target.text)
        if target.text.startswith('FIELD('):                         # the same place under another type
            place = r'FIELD\(\w[\w ]*\*?' + re.escape(target.text[target.text.index(','):])
        if re.fullmatch(r'l\.f_[0-9a-f]+\.v_\w+', target.text):      # a slot used as several types
            place = re.escape(target.text[:target.text.rindex('.')]) + r'\.v_\w+'
        reads = re.compile(r'(?<![&\w])' + place + r'(?![\w\[.(]|->)')
        stale = [] if address_text(target.text) else \
            [(bank, k) for bank in (self.gpr, self.fpr) for k in range(32)
             if bank[k] is not None and reads.search(bank[k].text)]
        if ALIAS_HOLD and not address_text(target.text) and not target.text.startswith('l.') \
                and base.ctype != 'frame':
            # A live value read through another pointer may read the same
            # memory (C's aliasing rules): GCC reloads it after the store, the
            # original read it before. Hold it in a variable first; values
            # read through the same base at other offsets cannot overlap.
            same = re.compile(r'FIELD\(\w[\w ]*\*?, ' + re.escape(base.text) + r', |'
                              + re.escape(paren(base)) + r'->')
            seen = {id(bank[k]) for bank, k in stale}
            for bank in (self.gpr, self.fpr):
                for k in range(32):
                    v = bank[k]
                    if v is None or id(v) in seen or v is value:
                        continue
                    if not re.search(r'->|FIELD\(', v.text) or same.search(v.text):
                        continue
                    if not may_alias(ctype, v):
                        continue
                    seen.add(id(v))
                    stale.append((bank, k))
        heldmap = {}
        for bank, k in stale:
            v = bank[k]
            if id(v) in heldmap:
                continue
            if v is value or v.ctype in ('toc', 'frame', 'tls', 'vec') or getattr(v, 'vt', None) is not None:
                continue
            if len(value.text) > len(target.text) and value.text in v.text and \
                    not reads.search(v.text.replace(value.text, '')):
                derived = copy.copy(v)                     # (short)(p->f - 24) after p->f = p->f - 24
                derived.text = v.text.replace(value.text, target.text)
                heldmap[id(v)] = derived
                for b2 in (self.gpr, self.fpr):
                    for j in range(32):
                        if b2[j] is v:
                            b2[j] = derived
                continue
            name = f'v{len(self.vars)}'
            vtype = getattr(v, 'cast', None) or CTYPES.get(v.ctype, 'int')
            self.vars.append((vtype, name))
            self.stmts.append(f'{name} = ({vtype})({v.text});')
            held = copy.copy(v)
            held.text, held.prec = name, 0
            heldmap[id(v)] = held
            for b2 in (self.gpr, self.fpr):
                for j in range(32):
                    if b2[j] is v:
                        b2[j] = held
        # A comparison already made reads the field's old value too
        # (lwz; stw; cmpwi of the loaded value, fn_000186ec).
        if not address_text(target.text):
            for crf, entry in list(self.cr.items()):
                parts = list(entry)
                for n in (0, 1):
                    x = parts[n]
                    if not isinstance(x, Value) or x is value or not reads.search(x.text):
                        continue
                    if x.ctype in ('toc', 'frame', 'tls', 'vec') or getattr(x, 'vt', None) is not None:
                        continue
                    if id(x) not in heldmap:
                        name = f'v{len(self.vars)}'
                        vtype = getattr(x, 'cast', None) or CTYPES.get(x.ctype, 'int')
                        self.vars.append((vtype, name))
                        self.stmts.append(f'{name} = ({vtype})({x.text});')
                        held = copy.copy(x)
                        held.text, held.prec = name, 0
                        heldmap[id(x)] = held
                    parts[n] = heldmap[id(x)]
                if parts != list(entry):
                    self.cr[crf] = tuple(parts)
        if id(base) in heldmap:                           # the base itself was read through another pointer
            target = self.field(ctype, heldmap[id(base)], d)
        self.stmts.append(f'{target.text} = {text};')
        now = None
        if any(bank[k] is value for bank, k in stale):
            now = copy.copy(value)
            now.text, now.prec = target.text, 0
            for bank in (self.gpr, self.fpr):
                for j in range(32):
                    if bank[j] is value:
                        bank[j] = now
        # A comparison of the stored value made before the store
        # (lwz; addi; cmpwi; stw) now reads the field: p->f = p->f + 1;
        # if (p->f > 16), not p->f + 1 > 16 (fn_00b59db8).
        if CR_STORED and not address_text(target.text) and reads.search(value.text):
            for crf, entry in list(self.cr.items()):
                parts = list(entry)
                for n in (0, 1):
                    if parts[n] is value:
                        if now is None:
                            now = copy.copy(value)
                            now.text, now.prec = target.text, 0
                        parts[n] = now
                if parts != list(entry):
                    self.cr[crf] = tuple(parts)

    def sum(self, a, b):
        """The value of add rD,rA,rB."""
        if (getattr(a, 'iv', None) is not None) != (getattr(b, 'iv', None) is not None):
            i_, p_ = (a, b) if getattr(a, 'iv', None) is not None else (b, a)
            self.pointer(p_)                                         # base + i * stride: an array element
            v = Value(f'(char*){paren(p_)} + {i_.text}', 'addr', 1)
            v.ivbase = (p_, i_)
            return v
        ptr = ('ptr', 'addr', 'gaddr')
        if (a.ctype == 'frame') != (b.ctype == 'frame'):
            f_, i_ = (a, b) if a.ctype == 'frame' else (b, a)
            if re.fullmatch(r'\d+', i_.text):                         # li r0,112; add r10,r1,r0 (fn_00578534)
                return self.local_address(int(i_.text) + getattr(f_, 'fbias', 0) - self.locals_base)
            return self.indexed_local(f_, i_, getattr(f_, 'fbias', 0))
        if a.ctype in ptr or b.ctype in ptr:
            p_, i_ = (a, b) if a.ctype in ptr else (b, a)
            return Value(f'(char*){paren(p_)} + (int)({i_.text})', 'addr', 1)
        return Value(f'(int)({a.text}) + (int)({b.text})', 'int', 1)

    def split_args(self, first):
        """The arguments of a call with one vector among integer ones, or
        None. A vector goes in v2 but also takes an aligned pair of GPR
        positions, so the integers after it start two registers further on:
        f(p, vec, a) sets r3, v2 and r7 (fn_0031780c)."""
        if 2 not in self.vfresh or 3 in self.vfresh or self.stackvals:
            return None
        fresh = {r for r in self.fresh if self.gpr[r] is not None and self.gpr[r].vt is None}
        s = next((s for s in (5, 7) if s >= first and not {s, s + 1} & fresh and s + 2 in fresh), None)
        if s is None or any(r not in fresh for r in range(first, s - 1)):
            return None
        before = [self.reg(r) for r in range(first, s) if r in fresh]
        vector = self.vr[2]
        after = self.gather_args(s + 2)
        self.vfresh = set()
        return before + [vector] + after

    def gather_args(self, first, nint=0, complete=False, nfloat=0, gap=2):
        """Argument values in parameter order, from GPR first (r3, or r4 after
        'this'). Floats go in f1, f2, ... and each also takes a GPR position:
        GPR positions the caller left unwritten hold the floats, in order;
        floats beyond the last GPR follow. nint: arguments the callee reads."""
        gfresh = {r for r in self.fresh if 3 <= r <= 10 and self.gpr[r] is not None and self.gpr[r].vt is None}
        floats = []
        k = 1
        while k in self.ffresh:
            floats.append(self.fpr[k])
            k += 1
        # A float parameter passed on unchanged before one the caller sets
        # (only f2 set: f1 is passed on): the callee reads both and no call
        # has clobbered it. Trailing unchanged ones need not be written.
        passed = False
        if not floats and complete and not self.made_call:
            k = 1
            while k <= nfloat and k not in self.ffresh and (self.fpr[k] is None or self.fpr[k] is self.fargs.get(k)):
                k += 1
            if 1 < k <= nfloat and k in self.ffresh:
                floats = [self.freg(j) for j in range(1, k)]
                while k in self.ffresh:
                    floats.append(self.fpr[k])
                    k += 1
                passed = True
        # The float result of the last call passed straight on in f1, alone or
        # before one the caller sets: f(p, g(x), 1.0f) (fn_004e3d9c).
        r1 = self.fpr[1]
        if not floats and 1 not in self.ffresh and getattr(r1, 'float_result', False) and r1.call is not None \
                and (nfloat >= 1 or 2 in self.ffresh) and self.gpr[3] is not None \
                and self.gpr[3].call is not r1.call:
            floats, k = [self.freg(1)], 2
            while k in self.ffresh:
                floats.append(self.fpr[k])
                k += 1
        # The callee's reads give the count; registers the caller filled extend
        # it only while they run on without a gap (a lone r9 is scratch, not
        # a seventh argument).
        # A complete scan of the callee is trusted, plus registers the caller
        # set since the last loop (an argument the callee ignores, like a
        # trailing 0, is still passed); values left over from a loop are not.
        last = max(first - 1, 2 + nint)
        # A register the caller last used in a compare holds a compared value
        # (r4 = 65535; cmpw r9,r4), not an argument the callee ignores.
        extend = (gfresh & self.bfresh if complete else gfresh) - self.compared
        # An incoming parameter the caller has not touched (and no call has
        # clobbered) is passed on as it is: f(a0, a1, a3) leaves r4 alone and
        # sets r5. Such registers bridge a gap before a filled one.
        def passed_on(r):
            return not self.made_call and r <= 10 and \
                ((self.gpr[r] is None and r not in self.args) or (r in self.args and self.gpr[r] is self.args[r]))
        while True:
            if last + 1 in extend:
                last += 1
                continue
            k = last + 1
            # A virtual call may pass on three: this->vf(a1, a2, a3, 0)
            # (fn_007f56c0); elsewhere a constant after three is the
            # scratch of a later statement (li r9,0 for a return, fn_0015033c).
            while passed_on(k) and k - last <= gap:
                k += 1
            # Only for a moved parameter or a constant after the gap: a
            # scratch register (r9 = &g; r11 = r9->a) is not an argument.
            v = self.gpr[k] if k <= 10 else None
            # A copy of a value already passed lower down is an address base.
            if v is not None and any(self.gpr[q] is v for q in range(3, last + 1)):
                v = None
            if k > last + 1 and k in extend and v is not None and \
                    (any(v is a for a in self.args.values()) or re.fullmatch(r'\(?-?\d+\)?', v.text)):
                last = k
                continue
            break
        # A filled register whose value is part of another argument is the
        # scratch of an address chain (r9 = p->a; r3 = r9->b), not an argument.
        def scratch(r):
            text = self.gpr[r].text
            return len(text) > 3 and any(text in self.gpr[q].text and self.gpr[q].text != text
                                         for q in range(first, last + 1) if q != r and q in gfresh)
        while last > max(first - 1, 2 + nint) and scratch(last):
            last -= 1
        args = []
        regs = getattr(nint, 'regs', None) if complete and 0 < nfloat < 9 else None
        if regs is not None and not floats and not self.made_call and all(self.fpr[k] is None or self.fpr[k] is self.fargs.get(k)
                                                                          for k in range(1, nfloat + 1)) \
                and any(r not in regs and r not in gfresh for r in range(first, last + 1)) \
                and reads_before_writes(self.words)[1]:
            floats = [self.freg(k) for k in range(1, nfloat + 1)]    # passed on, below an int the caller sets
        for r in range(first, last + 1):
            if regs is not None and floats and not passed and r not in regs and r not in gfresh and r - 2 <= nint:
                args.append(floats.pop(0))
            elif r in gfresh:
                args.append(self.reg(r))
            elif floats and not passed and not (regs is not None and r in regs and self.gpr[r] is not None):
                args.append(floats.pop(0))
            elif self.gpr[r] is None and (r in self.args or self.made_call):
                break       # clobbered or never set: the callee's apparent read is not a real argument
            else:
                args.append(self.reg(r))
        if any(a is None for a in floats) and not any(a is None for a in args):
            floats = [f for f in floats[:floats.index(None)]]    # clobbered: the callee's read is not an argument (fn_0009b044)
        if any(a is None for a in args + floats):
            raise Fail('float argument never set')
        return args + floats

    def hold_live_loads(self, at, cond, addresses_only=False, loads_only=False):
        """HOLD_BEFORE_RETURN: before an early return's test, hold the
        values read from memory that the path going on at word `at` reads,
        but not those the test reads (they were read for the test)."""
        if HOLD_BEFORE_RETURN:
            regs = {r for r in live_gprs(self.words, at, addresses_only or loads_only)
                    if self.gpr[r] is not None and self.gpr[r].text not in str(cond)
                    and (r in self.block_addrs and self.gpr[r].ctype == 'addr' and r >= 14 if addresses_only
                         else r in self.block_loads)}
            self.hold_loads(regs=regs, addresses=HOLD_ADDRESSES_BEFORE_BRANCH and not loads_only)

    def hold_loads(self, keep=(), regs=None, addresses=False):
        """Before a call: a value read from memory that a callee-saved
        register (r14-r31, f14-f31) carries across the call was read before
        it (the call may change memory), so it becomes a variable set here.
        Left as an expression, it would be read again after the call.
        keep: values to leave alone (a virtual call's object). Returns
        {id(old value): variable}."""
        held_of = {}
        banks = ((self.gpr, 14), (self.fpr, 14)) if regs is None else ((self.gpr, 0),)
        for regbank, lo in banks:
            for r in range(lo, 32):
                if regs is not None and (r not in regs or r in (1, 2)):
                    continue
                v = regbank[r]
                if v is None or v.call is not None or v.vt is not None or any(v is x for x in keep):
                    continue
                member = addresses and v.ctype == 'addr' and re.fullmatch(r'\(&\w+->f_\w+\)', v.text)
                if (v.ctype in ('addr', 'gaddr', 'toc', 'frame', 'tls', 'vec') or address_text(v.text)) \
                        and not (HOLD_ADDRESSES and loaded_address(v)) and not member \
                        or not re.search(r'->|FIELD\(|\bl\.f_', v.text):
                    continue
                name = f'v{len(self.vars)}'
                vtype = getattr(v, 'cast', None) or CTYPES.get(v.ctype, 'int')
                self.vars.append((vtype, name))
                self.stmts.append(f'{name} = ({vtype})({v.text});')
                held = copy.copy(v)                # keeps its access path (struct fields through it)
                held.text, held.prec = name, 0
                held_of[id(v)] = held
                for bank in (self.gpr, self.fpr):
                    for k in range(32):
                        if bank[k] is v:
                            bank[k] = held
        return held_of

    def byval_type(self, k):
        """The struct type of the by-value parameter in registers k...: its
        fields as read; the name says the layout (callees declared with it
        share it). Its size: the fields', at least past the last register's
        first word."""
        pos, members, name = 0, [], 'bv'
        for off, t in sorted(self.bv_fields.get(k, {}).items()):
            if off < pos or off % SIZES.get(t, 4):
                raise Fail('struct by value layout')
            if off > pos:
                members.append(f'char pad_{pos:x}[{off - pos}];')
            members.append(f'{CTYPES.get(t, t)} f_{off:x};')
            name += f'_{t.replace("*", "p")}{off:x}'
            pos = off + SIZES.get(t, 4)
        size = max((pos + 3) // 4 * 4, 8 * (self.byval[k] - 1) + 4)
        if pos < size:
            members.append(f'char pad_{pos:x}[{size - pos}];')
        name += f'_s{size}'
        CTYPES.setdefault(name, name)
        return name, f'struct {name} {{ {" ".join(members)} }};'

    def forward_byval(self, args):
        """A by-value struct parameter passed on whole: GCC copies its fields
        to a temporary (stw), loads the first doubleword (ld) and builds the
        rest; the lifter saw the copy as stores to a local. Replace those
        arguments by the parameter and drop the copy."""
        for i, v in enumerate(args):
            m = re.fullmatch(r'FIELD\(u64, &l, (\d+)\)', v.text if v is not None else '')
            if not m:
                continue
            base = int(m.group(1))
            for k, n in self.byval.items():
                fields = self.bv_fields.get(k, {})
                if not fields:
                    continue
                want = {f'FIELD({CTYPES.get(t, t)}, &l, {base + off}) = ({CTYPES.get(t, t)})(a{k - 3}.f_{off:x});'
                        for off, t in fields.items()}
                want |= {f'FIELD(void*, &l, {base + off}) = (void*)(a{k - 3}.f_{off:x});'
                         for off, t in fields.items() if t == 'u32'}
                found = [st for st in self.stmts if isinstance(st, str) and st in want]
                offs = {int(re.search(r'&l, (\d+)', st).group(1)) - base for st in found}
                if offs != set(fields) or i + n > len(args):
                    continue
                self.stmts = [st for st in self.stmts if not (isinstance(st, str) and st in want)]
                self.local_refs -= len(found) + 1
                name, _ = self.byval_type(k)
                args[i:i + n] = [Value(f'a{k - 3}', name)]
                return args
        return args

    def pending_out(self):
        """How many outgoing stack arguments are stored for the next call."""
        n = 0
        while LOCALS + 8 * n in self.stackvals:
            n += 1
        return n

    def call(self, target, local=False):
        self.hold_loads()
        nargs, nfargs, complete = self.arity(target)
        if target in VARARGS:
            k = 0
            while 3 + k in self.fresh and 3 + k <= 10:
                k += 1
            nargs = min(nargs, max(VARARGS[target], k))
        if getattr(self, 'unknown_out', False) and nargs <= 8 and LOCALS in self.stackvals:
            nargs, complete = 8 + self.pending_out(), False
        if nargs > 8 and self.locals_base == LOCALS:
            nargs = 8                                  # passed on from the caller's own stack arguments
        if nargs > 8:
            args = self.gather_args(3, 8, complete, nfargs)
            if len(args) != 8:
                raise Fail('stack arguments')
            for j in range(nargs - 8):
                v = self.stackvals.pop(LOCALS + 8 * j, None)
                if v is None:
                    raise Fail('stack arguments')
                args.append(v)
        else:
            args = self.split_args(3) or self.gather_args(3, nargs, complete, nfargs)
        if self.byval:
            args = self.forward_byval(args)
        k = 2
        while k in self.vfresh:                                      # vector arguments: v2, v3, ...
            args.append(self.vr[k])
            k += 1
        self.vfresh = set()
        info = {'used': False, 'type': 'int', 'target': target, 'args': args, 'temp': f't{len(self.calls)}',
                'local': local}
        self.calls[len(self.calls)] = info
        self.stmts.append(info)
        for r in range(0, 13):
            if r != 2:
                self.gpr[r] = None
        for r in range(0, 14):
            self.fpr[r] = None
        for r in range(0, 20):
            self.vr[r] = None
        self.vfresh = set()
        self.made_call = True
        self.gpr[3] = Value(info['temp'], 'int', 0, info)
        self.fpr[1] = Value(info['temp'], 'float', 0, info)        # a float result comes back in f1
        self.fpr[1].float_result = True
        read = result_read(self.words, self.cur + 1) if getattr(self, 'cur', None) is not None else None
        if read == (True, False):                                  # an int result: f1 is garbage
            self.fpr[1] = None
        elif read == (False, True):
            self.gpr[3] = None
        self.fresh = set()
        self.ffresh = set()

    def rlwinm(self, w):
        rs, ra = (w >> 21) & 31, (w >> 16) & 31
        sh, mb, me = (w >> 11) & 31, (w >> 6) & 31, (w >> 1) & 31
        if getattr(self.reg(rs), 'stcx', None) is not None:
            self.set(ra, Value(self.reg(rs).stcx, 'int'))
            return
        if getattr(self.reg(rs), 'bit', None) is not None and mb == me == 31:
            self.set(ra, Value(f'({self.reg(rs).bit})', 'int', 1))
            return
        clz = getattr(self.reg(rs), 'clz_of', None)
        if clz is not None and sh == 27 and mb == 5 and me == 31:    # cntlzw; srwi 5: x == 0
            t = clz.text if re.fullmatch(r'\w+', clz.text) else f'({clz.text})'
            self.set(ra, Value(f'({t} == 0)', 'int', 1))
            if w & 1:
                self.cr[0] = (self.gpr[ra], '0', 'signed')
            return
        mh = getattr(self.reg(rs), 'mulhi', None)
        if mh is not None and me == 31 and sh != 0 and mb >= 32 - sh:   # srwi of a high product: division
            d = udivisor(mh[1], 32 - sh)
            if d:
                self.set(ra, Value(f'(u32)({mh[0].text}) / {d}u', 'u32', 1))
                if w & 1:
                    self.cr[0] = (self.gpr[ra], '0', 'signed')
                return
        x = f'(u32)({self.reg(rs).text})'
        if mb <= me:
            mask = ((1 << (32 - mb)) - 1) & ~((1 << (31 - me)) - 1) & 0xFFFFFFFF
        else:                                                        # the mask wraps around
            mask = ((1 << (32 - mb)) - 1) | (~((1 << (31 - me)) - 1) & 0xFFFFFFFF)
        if mb > me and sh != 0:
            text = f'(({x} << {sh}) | ({x} >> {32 - sh})) & {mask:#x}'
        elif sh == 0:
            text = f'{x} & {mask:#x}'
        elif mb == 0 and me == 31 - sh:                              # slwi
            text = f'{x} << {sh}'
        elif me == 31 and mb == 32 - sh:                             # srwi
            text = f'{x} >> {mb}'
        elif me == 31 and mb >= 32 - sh:                             # extract a field from the top part
            text = f'({x} >> {32 - sh}) & {(1 << (32 - mb)) - 1:#x}'
        elif mask & ((1 << sh) - 1) == 0:                           # shift left, then mask
            text = f'({x} << {sh}) & {mask:#x}'
        elif mask & ~((1 << sh) - 1) & 0xFFFFFFFF == 0:              # only rotated-in bits: shift right
            text = f'({x} >> {32 - sh}) & {mask:#x}'
        else:                                                        # a real rotate
            text = f'(({x} << {sh}) | ({x} >> {32 - sh})) & {mask:#x}'
        self.set(ra, Value(text, 'u32', 1))
        if w & 1:
            self.cr[0] = (self.gpr[ra], '0', 'signed')

    def float_op(self, w):
        op = w >> 26
        ft, fa, fb, fc = (w >> 21) & 31, (w >> 16) & 31, (w >> 11) & 31, (w >> 6) & 31
        xo5, xo10 = (w >> 1) & 31, (w >> 1) & 0x3FF
        t = 'float' if op == 59 else 'double'
        if op == 63 and xo10 == 846:                                 # fcfid: integer bits to double
            src = getattr(self.freg(fb), 'i2f', None)
            if src is None:
                raise Fail('fcfid of a non-integer')
            t_ = 'u32' if src.ctype in ('u32', 'ptr') else 'int'          # a pointer is zero-extended (clrldi)
            self.fpr[ft] = Value(f'(double)({t_})({src.text})', 'double')
            self.fpr[ft].int_src = (t_, src)
            self.ffresh.add(ft)
            return
        if op == 63 and xo10 in (815, 15):                           # fctidz / fctiwz: float to integer bits
            v = Value(self.freg(fb).text, 'bits')
            v.f2i = ('fctid' if xo10 == 815 else 'fctiw', self.freg(fb))
            self.fpr[ft] = v
            return
        if op == 63 and xo10 == 0:                                   # fcmpu crf,fa,fb
            self.cr[(w >> 23) & 7] = (self.freg(fa), self.freg(fb), 'float')
            return
        if op == 63 and xo10 in (72, 40, 264, 12):                   # fmr fneg fabs frsp
            v = self.freg(fb)
            text = {72: v.text, 40: f'-{paren(v)}', 264: f'__builtin_fabsf({v.text})', 12: f'(float)({v.text})'}[xo10]
            if xo10 == 12 and getattr(v, 'int_src', None) is not None:
                text = f'(float)({v.int_src[0]})({v.int_src[1].text})'
            self.fpr[ft] = Value(text, v.ctype if xo10 != 12 else 'float', 1 if xo10 == 40 else 0)
            self.ffresh.add(ft)
            return
        bin_ops = {21: '+', 20: '-', 18: '/'}
        if xo5 in bin_ops:
            a, b = self.freg(fa), self.freg(fb)
            self.fpr[ft] = Value(f'{paren(a)} {bin_ops[xo5]} {paren(b)}', t, 1)
        elif xo5 == 25:                                              # fmul: fa * fc
            a, c = self.freg(fa), self.freg(fc)
            self.fpr[ft] = Value(f'{paren(a)} * {paren(c)}', t, 1)
        elif xo5 in (29, 28):                                        # fmadd / fmsub
            a, b, c = self.freg(fa), self.freg(fb), self.freg(fc)
            sign = '+' if xo5 == 29 else '-'
            self.fpr[ft] = Value(f'{paren(a)} * {paren(c)} {sign} {paren(b)}', t, 1)
        else:
            if xo5 == 22 and fa == 0 and fc == 0:                    # fsqrts / fsqrt: the intrinsic
                self.fpr[ft] = Value(f'__fsqrt{"s" if op == 59 else ""}({self.freg(fb).text})', t)
                self.ffresh.add(ft)
                return
            if xo5 == 23 and op == 63:
                a, b, c = self.freg(fa), self.freg(fb), self.freg(fc)
                one = 'float' if 'double' not in (a.ctype, b.ctype, c.ctype) else 'double'
                self.fpr[ft] = Value(f'__fsel{"s" if one == "float" else ""}({a.text}, {c.text}, {b.text})', one)
                self.ffresh.add(ft)
                return
            if xo5 == 30 and op == 59:                               # fnmsubs
                a, b, c = self.freg(fa), self.freg(fb), self.freg(fc)
                self.fpr[ft] = Value(f'-({paren(a)} * {paren(c)} - {paren(b)})', t, 1)
                self.ffresh.add(ft)
                return
            raise Fail(f'float op {op}/{xo5}')
        self.ffresh.add(ft)

    def vcall(self):
        c = self.ctr
        fp = getattr(self, 'fp_desc', None)
        if c is not None and c.vt is not None and fp is not None and fp.vt is not None and fp.vt[0] == 'vptr' \
                and c.vt[0] == 'slot' and c.vt[1] is fp.vt[1] and c.vt[2] == 0:
            fp = Value(fp.text, 'ptr')
            c = Value(c.text, c.ctype, vt=('vptr', fp))
        if c is not None and c.vt is not None and c.vt[0] == 'vptr' and fp is not None and c.vt[1] is fp:
            # A call through a function pointer: word 0 of its descriptor.
            args = self.gather_args(3, 8 if self.stackvals else 0)
            while not self.stackvals and args and args[-1] is not None and len(args[-1].text) > 2 and args[-1].text in fp.text \
                    and args[-1].ctype in ('addr', 'gaddr', 'ptr'):
                args.pop()           # the address the pointer was read from, left in a register (fn_00a685a8)
            info = {'used': False, 'type': 'int', 'target': None, 'args': args, 'temp': f't{len(self.calls)}',
                    'local': False, 'fptr': fp}
            self.fp_desc = None
        else:
            if c is None or c.vt is None or c.vt[0] != 'code':
                raise Fail('indirect call that is not a virtual call')
            obj, slot = c.vt[1], c.vt[2]
            this = self.reg(3)
            r4 = self.gpr[4]
            if this is not obj and this.text != obj.text and r4 is not None and (r4 is obj or r4.text == obj.text) \
                    and getattr(this, 'local_off', None) is None:
                raise Fail('this is not the object whose vtable was read')      # (a struct returned: sret)
            if this is not obj and this.text != obj.text:
                # Not a method: a table of function pointers reached through
                # the object's first word (fn_00a3cdec).
                fp = Value(f'FIELD(void*, FIELD(u32, {obj.text}, 0), {4 * slot})', 'ptr')
                args = self.gather_args(3)
                info = {'used': False, 'type': 'int', 'target': None, 'args': args, 'temp': f't{len(self.calls)}',
                        'local': False, 'fptr': fp}
            else:
                args = [this] + (self.split_args(4) or self.gather_args(4, 7 if self.stackvals else 0, gap=3))
                while not self.stackvals and len(args) > 1 and args[-1] is not None and len(args[-1].text) > 2 \
                        and args[-1].text in obj.text and args[-1].ctype in ('addr', 'gaddr', 'ptr'):
                    args.pop()       # the address the object was read from, left in a register
                info = {'used': False, 'type': 'int', 'target': None, 'args': args, 'temp': f't{len(self.calls)}',
                        'local': False, 'virtual': (obj, slot)}
        if self.stackvals:
            n = self.pending_out()
            if len(info['args']) != 8 or not n:
                raise Fail('stack arguments')
            info['args'] += [self.stackvals.pop(LOCALS + 8 * j) for j in range(n)]
        k = 2
        while k in self.vfresh and self.vr[k] is not None:           # vector arguments
            info['args'].append(self.vr[k])
            k += 1
        held_of = self.hold_loads(keep=[info['virtual'][0]] if info.get('virtual') else [info['fptr']])
        info['args'] = [held_of.get(id(a), a) for a in info['args']]
        self.calls[len(self.calls)] = info
        self.stmts.append(info)
        for r in range(0, 13):
            if r != 2:
                self.gpr[r] = None
        for r in range(0, 14):
            self.fpr[r] = None
        for r in range(0, 20):
            self.vr[r] = None
        self.vfresh = set()
        self.made_call = True
        self.gpr[3] = Value(info['temp'], 'int', 0, info)
        self.fpr[1] = Value(info['temp'], 'float', 0, info)        # a float result comes back in f1
        self.fpr[1].float_result = True
        read = result_read(self.words, self.cur + 1) if getattr(self, 'cur', None) is not None else None
        if read == (True, False):                                  # an int result: f1 is garbage
            self.fpr[1] = None
        elif read == (False, True):
            self.gpr[3] = None
        self.fresh = set()
        self.ffresh = set()
        self.ctr = None

    def guard_stores(self):
        """The landing pads that only resume unwinding (bl _Unwind_Resume
        reached from no other code: right after a return or a branch), as
        [(base, offset, global name or constant)] for the stores before the
        call, the same in every pad; None if there is no such pad or one is
        another kind. An empty list: empty cleanups."""
        ws, found = self.words, None
        if not GUARDS:
            return None
        pads = [i for i, w in enumerate(ws) if w >> 26 == 18 and w & 3 == 1
                and branch_target(self.address + 4 * i, w) in UNWIND_RESUME]
        if not pads:
            return None
        homes = {}                              # saved register -> the parameter register copied into it
        for w in ws[:16]:
            if w >> 26 == 31 and (w >> 1) & 1023 == 444 and (w >> 21) & 31 == (w >> 11) & 31:   # mr ra,rs
                ra, rs = (w >> 16) & 31, (w >> 21) & 31
                if 14 <= ra <= 31 and 3 <= rs <= 10:
                    homes[ra] = rs
        for i in pads:
            j = i - 1
            while j >= 0 and not (ws[j] == 0x4E800020 or ws[j] >> 26 == 18 and ws[j] & 3 == 0):
                j -= 1
            if j < 0:
                return None
            if any(w >> 26 in (16, 18) and branch_target(self.address + 4 * k, w) == self.address + 4 * (j + 1)
                   for k, w in enumerate(ws) if w >> 26 == 16 or w >> 26 == 18 and w & 3 == 0):
                return None                     # reached by a branch: not a landing pad of this shape
            regs, stores = {}, []
            pad = list(ws[j + 1:i])
            for w in pad:
                op, rt, ra, d = w >> 26, (w >> 21) & 31, (w >> 16) & 31, w & 0xFFFF
                if op == 32 and ra == 2:                                    # lwz rt,d(r2): a TOC word
                    regs[rt] = ('g', d - 0x10000 if d & 0x8000 else d)
                elif op == 14 and ra == 0:                                  # li
                    regs[rt] = ('c', d - 0x10000 if d & 0x8000 else d)
                elif op == 36 and rt in regs and ra in homes:               # stw rt,d(ra)
                    stores.append((homes[ra], d - 0x10000 if d & 0x8000 else d, regs[rt]))
                else:
                    return None
            if found is not None and found != stores:
                return None
            found = stores
        for k, off, (kind, v) in found:
            if k not in self.args:
                return None
        for k, off, (kind, v) in found:
            if kind == 'g':
                self.address_of_global(v)
        return found

    def cleanup_guard(self):
        """(declaration, guarded parameter, stores) of the local object whose
        destructor is the landing pad (see guard_stores), or None. With no
        stores: empty constructor and destructor (an empty cleanup, which
        also keeps GCC from making the last call a tail call, fn_008c56c8).
        With stores: they run unless the object was dismissed (p = 0) on
        the way out, so only the landing pad keeps them: a base class's
        destructor restoring its vtable when a constructor throws
        (fn_00808768)."""
        stores = self._guard
        if stores is None:
            return None
        name = f'guard_{self.address:08x}'
        if not stores:
            return f'struct {name} {{ {name}() {{}} ~{name}() {{}} }};', None, []
        bases = {k for k, _, _ in stores}
        if len(bases) != 1:
            return None
        k = bases.pop()
        lines = []
        for _, off, (kind, v) in stores:
            if kind == 'g':
                g = self.globals.get(v)
                if g is None:
                    return None
                lines.append(f'FIELD(void*, p, {off}) = (void*)({g});')
            else:
                lines.append(f'FIELD(u32, p, {off}) = (u32)({v});')
        decl = f'struct {name} {{ void* p; ~{name}() {{ if (p) {{ {" ".join(lines)} }} }} }};'
        return decl, f'(void*)({self.args[k].text})', stores

    def render(self):
        # A function returns a value if any return path set r3 (or returns a
        # used call result); then every return returns r3's value.
        valued = any(r['fresh'] or (r['value'] is not None and r['value'].call is not None and r['value'].call['used'])
                     for r in self.returns)
        if not valued and self.returns_first and self.returns \
                and all(r['value'] is not None and r['value'].text == 'a0' for r in self.returns):
            valued = True
        if valued and not any(r['fresh'] for r in self.returns) and all(r['fvalue'] is not None for r in self.returns) \
                and any(r['fvalue'].call is None for r in self.returns) \
                and any(r['value'] is not None and r['value'].call is not None for r in self.returns):
            valued = False                                   # r3 is the call's result, tested before (fn_00a842ac)
        if valued and any(
                r['value'] is not None and r['value'].call is not None and r['value'].call['type'] in ('float', 'double')
                for r in self.returns):
            valued = False                                   # a call's float result, read from f1 (fn_005a9c38)
        ret_type = 'void'
        vvalued = not valued and self.returns and all(r['vvalue'] is not None for r in self.returns)
        if vvalued:
            ret_type = 'vector float'
        # A float result: every return path set f1 (and none set r3).
        fvalued = not valued and not vvalued and self.returns and all(r['fvalue'] is not None for r in self.returns)
        if fvalued and all(r['fvalue'].ctype not in ('float', 'double') for r in self.returns):
            fvalued = False                                  # a conversion's scratch (fctiwz f1,f1), not a result
        if fvalued:
            ftypes = {r['fvalue'].ctype for r in self.returns}
            if len(ftypes) != 1 or not ftypes <= {'float', 'double'}:
                raise Fail('return type')
            ret_type = ftypes.pop()
        if valued and all(r['value'] is None for r in self.returns):
            valued = False
        if valued:
            types = {CTYPES.get(r['value'].ctype) for r in self.returns if r['value'] is not None}
            if None in types:
                raise Fail('return type')
            if len(types) == 1:
                ret_type = types.pop()
            elif types <= {'void*'} | {CTYPES[t] for t in ('u32', 'int')} and 'void*' in types:
                ret_type = 'void*'                       # pointers and words: a pointer (each return is cast)
            elif types <= {'u64', 'long long', 'int', 'u32', 'u8', 'u16', 's16', 'void*'} and types & {'u64', 'long long'}:
                ret_type = 'long long' if types & {'int', 'long long', 's16'} else 'u64'
            elif not types & {'float', 'double', 'vector float', 'u64'}:
                ret_type = 'int'                         # mixed integer widths: one int (each return is cast)
            else:
                raise Fail('return type')
        if valued:
            for r in self.returns:
                if r['value'] is not None and r['value'].call is not None:
                    r['value'].call['used'] = True
        # A call result a statement names (tN) is used, even if no read
        # marked it: a loop variable updated from it at the latch. Lines
        # drop_dead_vars will remove do not count.
        texts, seen_calls = [], []

        def walk(x, seen=set()):
            if isinstance(x, str):
                texts.append(x)
            elif isinstance(x, dict):
                if id(x) in seen:
                    return
                seen.add(id(x))
                if 'temp' in x and 'used' in x:
                    seen_calls.append(x)
                for k, y in x.items():
                    if k != 'temp':
                        walk(y)
            elif isinstance(x, (list, tuple)):
                for y in x:
                    walk(y)
            elif isinstance(getattr(x, 'text', None), str):
                texts.append(x.text)                # a call's argument: a read
        walk(self.stmts, set())
        for r in self.returns:                      # the returned values are reads too (fn_000d65f8)
            v = r['value'] if valued else r['vvalue'] if vvalued else r['fvalue'] if fvalued else None
            if v is not None:
                texts.append(f'return ({v.text});')
        named = set()
        infos = list(self.calls.values()) + seen_calls
        if any(not info['used'] and re.search(rf'\b{info["temp"]}\b', t)
               for info in infos for t in texts):
            alive = drop_dead_vars(texts, {n for _, n in self.vars}, tidy=False)
            for t in alive:
                named.update(re.findall(r'\bt\d+\b', t))
        for info in infos:
            if not info['used'] and info['temp'] in named:
                info['used'] = True
        callees, top = {}, []
        for info in self.calls.values():
            if info['used']:
                top.append(f'{info["type"]} {info["temp"]};')
        if self.local_refs > 0:
            if ('l',) in self.layouts:
                top.append(f'{self.tag(("l",))} l;')
            else:
                # No struct fits (a slot used with two types): raw bytes,
                # accessed by offset.
                ends = [off + SIZES.get(t, 4) for off, t in self.access.get(('l',), ())]
                ends += [off + 1 for off in self.addressed.get(('l',), ())]
                size = max(ends + [8])
                if (self.locals_size() or 0) - size >= (1 if self.leaf() else 64):     # an untouched buffer: the original's size
                    size = self.locals_size() // 16 * 16      # GCC rounds the locals area to 16 bytes
                top.append(f'char l[{(size + 7) // 8 * 8}] __attribute__((aligned(8)));')
        top += [f'{t} {n};' for t, n in self.vars]
        # A parameter one call passes an address in and another a constant
        # (0 for a null pointer) is a pointer: as int, the address is
        # sign-extended (extsw), as the hkClass constructor's parent class
        # argument in Havok's static initializers (fn_00dee8e8).
        seen = {}
        def walk(x):
            if isinstance(x, dict):
                if x.get('fptr') is None and not x.get('virtual'):
                    seen.setdefault(x['target'], []).append(x['args'])
            elif isinstance(x, (list, tuple)):
                for e in x:
                    walk(e)
        walk(self.stmts)
        pointer_params = {}
        for target, calls in seen.items():
            if len(calls) < 2 or len({len(a) for a in calls}) != 1:
                continue
            for i in range(len(calls[0])):
                tys = [CTYPES.get(a[i].ctype, 'int') for a in calls]
                if 'void*' in tys and all(t == 'void*' or t == 'int' and re.fullmatch(r'-?\d+', a[i].text)
                                          for t, a in zip(tys, calls)):
                    pointer_params.setdefault(target, set()).add(i)
        if 'BDNZ' in repr(self.stmts):
            raise Fail('bdnz that is not a latch')

        def lines(stmts, indent):
            out = []
            pad = '    ' * indent
            for st in stmts:
                if isinstance(st, dict) and st.get('fptr') is not None:
                    if None in st['args']:
                        raise Fail('argument never set')
                    types = [CTYPES.get(a.ctype, 'int') for a in st['args']]
                    rtype = st['type'] if st['used'] else 'void'
                    fn = f'(({rtype} (*)({", ".join(types) if types else "void"}))({st["fptr"].text}))'
                    call = f'{fn}({", ".join(f"({t})({a.text})" for a, t in zip(st["args"], types))})'
                    out.append(pad + (f'{st["temp"]} = {call};' if st['used'] else f'{call};'))
                    continue
                if isinstance(st, dict) and st.get('virtual'):
                    obj, slot = st['virtual']
                    if None in st['args']:
                        raise Fail('argument never set')
                    types = [CTYPES.get(a.ctype, 'int') for a in st['args'][1:]]
                    rtype = st['type'] if st['used'] else 'void'
                    tag = None
                    for k, arg in self.args.items():
                        if obj is arg:
                            tag = f'unk_{self.address:08x}_{arg.text}'
                            target = arg.text
                    if tag is None:
                        tag = f'unk_{self.address:08x}_vc{len(self.vclasses)}'
                        target = f'(({tag}*)({obj.text}))'
                    slots = self.vclasses.setdefault(tag, {})
                    if slots.get(slot, (rtype, types)) != (rtype, types):
                        # Called with other arguments elsewhere: through a second class
                        for k in range(99):
                            tag = f'unk_{self.address:08x}_vs{k}'
                            slots = self.vclasses.setdefault(tag, {})
                            if slots.get(slot, (rtype, types)) == (rtype, types):
                                break
                        target = f'(({tag}*)({obj.text}))'
                    slots[slot] = (rtype, types)
                    call = f'{target}->vf{slot}({", ".join(f"({t})({a.text})" for a, t in zip(st["args"][1:], types))})'
                    out.append(pad + (f'{st["temp"]} = {call};' if st['used'] else f'{call};'))
                    continue
                if isinstance(st, dict):
                    if None in st['args']:
                        raise Fail('argument never set')
                    types = [CTYPES.get(a.ctype, 'int') for a in st['args']]
                    types = ['void*' if i in pointer_params.get(st['target'], ()) else t for i, t in enumerate(types)]
                    rtype = st['type'] if st['used'] else 'void'
                    if not st['used'] and VALUED_CALLEES and RETURNS \
                            and RETURNS.get(st['target']):
                        rtype = 'int'       # GCC schedules around a call that sets r3 otherwise
                    key = (rtype, types, st['local'])
                    name_key = st['target']
                    prev = callees.get(name_key)
                    if prev is not None and prev != key:
                        # One declaration for both calls: the first one's parameter
                        # types (arguments are cast), and a return type if either uses it.
                        if len(prev[1]) == len(types) and prev[2] == key[2] \
                                and ('void' in (prev[0], rtype) or prev[0] == rtype):
                            types = prev[1]
                            rtype = prev[0] if rtype == 'void' else rtype
                            key = (rtype, types, st['local'])
                        else:
                            # Another argument count: a second declaration under an
                            # alias. The call's target is a masked relocation, so the
                            # name does not matter for the bytes.
                            k = 2
                            while callees.get((st['target'], k), key) != key:
                                k += 1
                            name_key = (st['target'], k)
                    callees[name_key] = key
                    call = f'{callee_name(name_key, st["local"])}({", ".join(f"({t})({a.text})" for a, t in zip(st["args"], types))})'
                    if st['used'] and rtype != st['type']:
                        call = f'({st["type"]})({call})'
                    if st['target'] == self.address:                 # recursion: cast to its own parameters below
                        callees.pop(name_key, None)
                        call = 'fn_self\x01' + '\x02'.join(a.text for a in st['args']) + '\x03'
                        call = f'({st["type"]})({call})' if st['used'] else call
                    out.append(pad + (f'{st["temp"]} = {call};' if st['used'] else f'{call};'))
                elif isinstance(st, list) and st[0] == 'return':
                    r = self.returns[st[1]]
                    if valued and r['value'] is None:                # no value on this path (fn_004017fc)
                        self.noval = True
                        out.append(f'{pad}return none_;')
                        continue
                    out.append(pad + (f'return ({ret_type})({r["value"].text});' if valued else
                                      f'return {r["vvalue"].text};' if vvalued else
                                      f'return ({ret_type})({r["fvalue"].text});' if fvalued else 'return;'))
                elif isinstance(st, list) and st[0] == 'while':
                    cond = st[1]
                    if len(st) > 3:                      # while ((t0 = f(x)), t0 != 0)
                        cond = '(' + ', '.join(x.strip().rstrip(';') for x in lines(st[3], 0)) + ', ' + cond + ')'
                    out.append(pad + f'while ({cond}) {{')
                    out += lines(st[2], indent + 1)
                    out.append(pad + '}')
                elif isinstance(st, list) and st[0] == 'switch':
                    out.append(pad + f'switch ({"(int)" if st[1].startswith("(char*)") else ""}({st[1]})) {{')
                    for cases, body in st[2]:
                        out += [pad + f'case {c}:' for c in cases]
                        out += lines(body, indent + 1)
                        out.append(pad + '    break;')
                    out.append(pad + 'default:')
                    out += lines(st[3], indent + 1)
                    out.append(pad + '    break;')
                    out.append(pad + '}')
                elif isinstance(st, list) and st[0] == 'cfor':
                    n = st[2] if re.fullmatch(r'\d+', st[2]) else f'(int)({st[2]})'
                    if len(st) > 4:
                        out.append(pad + f'for ({st[1]} = 0; (u32){st[1]} < (u32)({st[2]}); {st[1]}++) {{')
                    else:
                        out.append(pad + f'for ({st[1]} = 0; {st[1]} < {n}; {st[1]}++) {{')
                    out += lines(st[3], indent + 1)
                    out.append(pad + '}')
                elif isinstance(st, list) and st[0] == 'seq':
                    out += lines(st[1], indent)
                elif isinstance(st, list) and st[0] == 'for':
                    out.append(pad + 'for (;;) {')
                    out += lines(st[1], indent + 1)
                    out.append(pad + '}')
                elif isinstance(st, list) and st[0] == 'do':
                    out.append(pad + 'do {')
                    out += lines(st[1], indent + 1)
                    out.append(pad + f'}} while ({st[2]});')
                elif isinstance(st, list) and st[0] == 'if':
                    out.append(pad + f'if ({st[1]}) {{')
                    out += lines(st[2], indent + 1)
                    if st[3]:
                        out.append(pad + '} else {')
                        out += lines(st[3], indent + 1)
                    out.append(pad + '}')
                else:
                    out.append(pad + st)
            return out
        body = [l.strip('\n') for l in top] + lines(drop_loop_guards(self.stmts), 0)
        if getattr(self, 'noval', False):
            if body and body[-1].strip() == 'return none_;':
                body.pop()
            if any('return none_;' in x for x in body):
                body.insert(0, f'    {ret_type} none_;')
        body = drop_dead_vars(body, {n for _, n in self.vars})
        # void* names in arithmetic (a call result typed void* only later)
        # do not compile: byte offsets through char*.
        vptrs = [m.group(1) for l in body for m in [re.fullmatch(r'\s*void\* ([tv]\d+);', l)] if m]
        if vptrs:
            pat = re.compile(r'(?<!\(char\*\))(?<![\w.>])(' + '|'.join(vptrs) + r') ([+-]) ')
            body = [l if re.fullmatch(r'\s*void\* [tv]\d+;', l) else pat.sub(r'(char*)\1 \2 ', l) for l in body]
            if any(re.search(r'\(\(char\*\)[tv]\d+ [+-] \d+\) [!=]= \(int\)\(0\)', l) for l in body):
                # GCC 4.1 VRP crashes on it (compare_values): as numbers
                body = [re.sub(r'\(int\)\(\(char\*\)([tv]\d+) ([+-] \d+)\) ([!=]=) \(int\)\(0\)', r'(int)(\1) \2 \3 (int)(0)', l) for l in body]
                body = [re.sub(r'\(\(char\*\)([tv]\d+) ([+-] \d+)\) ([!=]=) \(int\)\(0\)', r'((int)(\1) \2) \3 (int)(0)', l) for l in body]
        # A trailing "return;" in a void function is implicit.
        while body and body[-1] == 'return;':
            body.pop()
        params = []
        structs = []
        nested = [path for path in self.layouts if path[0] in ('g', 'l', 't') or len(path) > 1]
        structs += [f'struct {self.tag(path)};' for path in nested]   # forward declarations
        for path in nested:
            decl = struct_decl(self.tag(path), self.layouts[path], self.pointer_fields(path))
            if path == ('l',):
                decl = self.pad_locals(decl, self.layouts[path])
            structs.append(decl)
        for k in sorted(self.args):
            tag = f'unk_{self.address:08x}_{self.args[k].text}'
            if k in self.byval_of:                  # a struct passed by value, read through its address
                if k in self.byval:
                    if (k,) in self.layouts:
                        raise Fail('struct by value used as a pointer')
                    name, decl = self.byval_type(k)
                    structs.append(decl)
                    params.append(f'{name} {self.args[k].text}')
                continue
            if tag in self.vclasses:
                decl = class_decl(tag, self.vclasses.pop(tag), self.layouts.get((k,), {}), self.pointer_fields((k,)))
                if decl is None:
                    raise Fail('class layout')
                structs.append(decl)
                params.append(f'{tag}* {self.args[k].text}')
            elif (k,) in self.layouts:
                structs.append(struct_decl(tag, self.layouts[(k,)], self.pointer_fields((k,))))
                params.append(f'{tag}* {self.args[k].text}')
            else:
                params.append(f'{CTYPES.get(self.args[k].ctype, "int")} {self.args[k].text}')
        if self.fargs and self.vargs:                      # vectors, then floats (fn_0040bd18)
            params += [f'vector float {self.vargs[k].text}' for k in sorted(self.vargs)]
            params += [f'float {self.fargs[k].text}' for k in sorted(self.fargs)]
        elif self.fargs:
            # A float parameter also takes an integer register's place, so
            # integer parameters the code never reads are where floats sit.
            floats = [f'float {self.fargs[k].text}' for k in sorted(self.fargs)]
            merged = []
            for k, p in zip(sorted(self.args), params):
                read = k in self.read_args or any(re.search(rf'\b{self.args[k].text}\b', l) for l in body)
                merged.append(floats.pop(0) if not read and floats else p)
            params = merged + floats
        if not self.fargs:
            params += [f'vector float {self.vargs[k].text}' for k in sorted(self.vargs)]
        for tag, slots in self.vclasses.items():           # objects that are not arguments
            structs.append(class_decl(tag, slots, {}))
        if any('fn_self\x01' in l for l in body):
            ptypes = [re.sub(r'\s*\w+$', '', p_) for p_ in params]
            def recurse(m):
                given = m.group(1).split('\x02') if m.group(1) else []
                if len(given) < len(ptypes) or any(t == 'float' for t in ptypes):
                    raise Fail('recursive call')
                return f'fn_{self.address:08x}({", ".join(f"({t})({a_})" for t, a_ in zip(ptypes, given))})'
            for _ in range(4):
                body = [re.sub('fn_self\x01([^\x01\x03]*)\x03', recurse, l) for l in body]
        self._guard = self.guard_stores()
        decls = structs + [f'extern {self.tag(("g", d))} {n};' if ('g', d) in self.layouts else f'extern char {n}[];'
                           for d, n in self.globals.items()]
        # A thread pointer address kept in a callee-saved register (addis
        # r14-r31,r13) is an extern __thread variable: GCC holds its GOT
        # load across calls, and the linker relaxes that to the addis. A
        # variable defined in the file has its addis recomputed each time.
        # The same when the addis goes to a scratch register and the addi
        # puts the address in r14-r31 (fn_00c99748: addis r9 / addi r31,r9).
        tp = {(w >> 21) & 31 for w in self.words if w >> 26 == 15 and (w >> 16) & 31 == 13}
        ext = 'extern ' if any(r >= 14 for r in tp) or any(
            w >> 26 == 14 and (w >> 21) & 31 >= 14 and (w >> 16) & 31 in tp - {0} for w in self.words) else ''
        decls += [f'{ext}__thread {self.tag(("t", d))} {n};' if ('t', d) in self.layouts else f'{ext}__thread char {n}[4];'
                  for d, n in self.tls.items()]
        for target in self.noreturn:                       # redeclared so GCC knows before the call
            rtype, types, local = callees[target]
            name = f'{"stub" if local else "fn"}_{target:08x}'
            decls.append(f'{"static " if local else ""}{rtype} {name}({", ".join(types) or "void"}) __attribute__((noreturn));')
        if any('/*vtable slot' in l or '/*virtual*/' in l for l in body):
            raise Fail('vtable internals used as an ordinary value')
        # A void* narrowed to a byte or halfword does not compile: through int.
        ptrs = [m.group(1) for l in body for m in [re.fullmatch(r'\s*(?:void|char)\* ([tv]\d+);', l)] if m]
        ptrs += [m.group(1) for p_ in params for m in [re.fullmatch(r'void\* (a\d+)', p_)] if m]
        if ptrs:
            pat = re.compile(r'\((u8|u16|s8|s16|char|short)\)\((' + '|'.join(ptrs) + r')\)')
            body = [pat.sub(r'(\1)(int)(\2)', l) for l in body]
        sig = f'{ret_type} fn_{self.address:08x}({", ".join(params) if params else "void"})'
        # Its landing pad calls __cxa_call_unexpected: declared throw().
        if any(w >> 26 == 18 and w & 3 == 1 and branch_target(self.address + 4 * i, w) in CXA_CALL_UNEXPECTED
               for i, w in enumerate(self.words)):
            sig += ' throw()'
        guard = self.cleanup_guard()
        if guard is not None:
            gdecl, gfirst, gstores = guard
            decls = decls + [gdecl]
            if gstores:
                done = []
                for line in body:
                    m = re.match(r'( *)return\b', line)
                    if m:
                        done.append(f'{m.group(1)}_g.p = 0;')
                    done.append(line)
                body = [f'guard_{self.address:08x} _g;', f'_g.p = {gfirst};'] + done
                if not re.match(r' *return\b', body[-1]):
                    body.append('_g.p = 0;')
            else:
                body = [f'guard_{self.address:08x} _g;'] + body
        return decls, sig + ' {\n    ' + '\n    '.join(body) + '\n}', callees


ALIAS_HOLD = True


def alias_class(t):
    return {'u32': 'w', 'int': 'w', 'void*': 'p', 'ptr': 'p', 'u16': 'h', 's16': 'h',
            'float': 'f', 'double': 'd', 'u64': 'q'}.get(t, t)


def may_alias(store_type, v):
    """Whether a store of store_type may change what value v read (GCC's
    type-based alias analysis): char accesses alias anything, otherwise the
    types must agree (signedness aside)."""
    m = re.match(r'\(*FIELD\((\w[\w ]*\**), ', v.text)
    t = m.group(1) if m else v.ctype
    if store_type == 'u8' or t in ('u8', 'char'):
        return True
    return alias_class(store_type) == alias_class(t)
WHY = None   # set to a Counter by --why: failure reasons
GUARDS = True  # landing pads as guard objects (Lifter.cleanup_guard); classgen turns them off
LAST = None  # the Lifter of the last successful lift()


def drop_loop_guards(stmts):
    """GCC tests a for loop's count before entering it. Lifted, that test is
    an if around the loop; the source had none, so remove it. Statements in
    the guard's else branch may only set merge variables (dead without it)."""
    out = []
    for st in stmts:
        if isinstance(st, list) and st[0] == 'if':
            st = ['if', st[1], drop_loop_guards(st[2]), drop_loop_guards(st[3])]
            then, other = st[2], st[3]
            loops = [s for s in then if isinstance(s, list)]
            merges = lambda xs: all(isinstance(s, str) and re.match(r'v\d+ = ', s) for s in xs)
            if (len(loops) == 1 and loops[0][0] == 'cfor' and not re.fullmatch(r'\d+', loops[0][2])
                    and loops[0][2] in st[1] and re.search(r'(>|!=) \(\w+\)\(0\)$', st[1])
                    and merges(other) and merges(s for s in then if s is not loops[0])):
                if re.search(r'!= \(\w+\)\(0\)$', st[1]):
                    # The guard was count != 0 (beq): GCC compares the
                    # count unsigned; with a signed one it tests > 0 (ble).
                    then = [s + ['u'] if s is loops[0] and len(s) == 4 else s for s in then]
                out += then
                continue
        elif isinstance(st, list) and st[0] == 'cfor':
            st = ['cfor', st[1], st[2], drop_loop_guards(st[3])] + st[4:]
        elif isinstance(st, list) and st[0] in ('for', 'do'):
            st = [st[0], drop_loop_guards(st[1])] + st[2:]
        elif isinstance(st, list) and st[0] == 'while':
            st = ['while', st[1], drop_loop_guards(st[2])] + st[3:]
        elif isinstance(st, list) and st[0] == 'switch':
            st = ['switch', st[1], [(c, drop_loop_guards(b)) for c, b in st[2]], drop_loop_guards(st[3])]
        out.append(st)
    return out


def drop_dead_vars(body, names, tidy=True):
    """Remove merge variables nobody reads: their declarations and every
    assignment to them. GCC deletes such stores too, but late: left in, they
    change which induction variables it picks for a loop."""
    # Each line once: the variable it assigns or declares (if any) and the
    # variable names it mentions.
    info = []
    for l in body:
        m = re.match(r'^\s*(v\d+) = .*;$', l) or re.fullmatch(r'\s*\w[\w ]*\*? (v\d+);', l)
        info.append((m.group(1) if m else None, set(re.findall(r'\bv\d+\b', l))))
    alive = [True] * len(body)
    while True:
        read = set()
        for keep, (own, mentioned) in zip(alive, info):
            if keep:
                read |= mentioned - {own}            # its own assignment or declaration is not a read
        dead = names - read
        if not dead:
            break
        names = names - dead
        for k, (own, _) in enumerate(info):
            if own in dead:
                alive[k] = False
    body = [l for keep, l in zip(alive, body) if keep]
    if not tidy:
        return body
    # Branches left empty: "} else {" straight before "}", and "if (c) {}".
    out = []
    for l in body:
        if l.strip() == '}' and out and out[-1].strip() == '} else {':
            out[-1] = l
            continue
        if l.strip() == '}' and out and re.fullmatch(r'if \(.*\) \{', out[-1].strip()):
            out.pop()
            continue
        out.append(l)
    return out


def thunk_types(words, result):
    """A this-adjusting thunk (addi on an argument register, then a tail
    branch: GCC's thunk for a virtual function returning a struct, whose
    this is r4) passes the adjusted register on without extending it. With
    int parameters GCC sign-extends the sum (extsw); 64-bit parameters
    give the thunk's bytes."""
    if result is None or len(words) != 2 or words[0] >> 26 != 14 or words[1] >> 26 != 18 or words[1] & 3:
        return result
    if (words[0] >> 21) & 31 != (words[0] >> 16) & 31:
        return result
    decls, code, callees = result
    code = re.sub(r'\bint (a\d+)\b', r'long long \1', code).replace('(int)(', '(long long)(')
    callees = {k: (rtype, ['long long' if ty == 'int' else ty for ty in types], local)
               for k, (rtype, types, local) in callees.items()}
    return decls, code, callees

_TIMER = re.compile(
    r'(?P<i>[ \t]+)if \(\(u32\)\(FIELD\(u32, (?P<s>FIELD\(u32, (?P<t>\w+), 0\)|\(&(?P<t2>\w+)\)->f_0), 48\)\) > '
    r'\(u32\)\(FIELD\(u32, (?P=s), 16\)\)\) \{\n'
    r'(?P<body>(?:(?P=i)    .*\n){5,10}?)'
    r'(?P=i)\}(?: else \{\n(?P<els>(?:(?P=i)    .*\n){1,3}?)(?P=i)\})?\n')


def timer_blocks(result):
    """Havok's HK_TIMER_BEGIN/END (and HK_TIMER_BEGIN_LIST, two names, 16
    bytes): if the thread's monitor stream has room, write the timer's
    name and the time base (a plain mftb) at its end and move the end on.
    Lifted, the end is read again for the move (GCC then reloads it);
    written as the macro (include/wkc2_hktimer.h) it is read once, as in
    the original. A thread-local used only for timers becomes a typed
    pointer (as char[4], GCC zero-extends its address)."""
    if result is None:
        return result
    decls, code, callees = result
    if '"mftb %0"' not in code:
        return result
    dead, tls = set(), set()

    def sub(m):
        t = m['t'] or m['t2']
        S, end = re.escape(m['s']), re.escape(f"FIELD(u32, {m['s']}, 16)")
        names, mftb, h, last, rest = {}, None, None, None, []
        for l in (x.strip() for x in m['body'].splitlines()):
            if (x := re.fullmatch(rf'FIELD\(void\*, {end}, (0|12)\) = \(void\*\)\((\w+)\);', l)):
                names[x[1]] = x[2]
            elif (x := re.fullmatch(r'__asm__ volatile \("mftb %0" : "=r"\((\w+)\)\);', l)):
                mftb = x[1]
            elif (x := re.fullmatch(rf'(\w+) = \(void\*\)\({end}\);', l)):
                h = x[1]
            elif re.fullmatch(rf'(\w+) = \(void\*\)\({S}\);', l):
                dead.add(l.split(' ')[0])
            elif mftb and h and l == f'FIELD(u32, {h}, 4) = (u32)({mftb});':
                pass
            elif (x := re.fullmatch(rf'FIELD\(void\*, (\w+), 16\) = \(void\*\)\(\(char\*\){end} \+ (\d+)\);', l)):
                last = x[2]
            else:
                rest.append(l)
        # if (room) { timer; X } else { X }: X after the timer (GCC's tail merge)
        els = [x.strip() for x in (m['els'] or '').splitlines()]
        if rest != els:
            return m.group(0)
        if not mftb or not h or last is None or '0' not in names:
            return m.group(0)
        n = 16 if '12' in names else 12
        if last != str(n):
            return m.group(0)
        dead.update((mftb, h))
        tls.add(t)
        stream = f'@{t}@'
        after = ''.join(f"{m['i']}{x}\n" for x in els)
        if '12' in names:
            return f"{m['i']}HK_TIMER_LIST({stream}, {names['0']}, {names['12']});\n" + after
        return f"{m['i']}HK_TIMER({stream}, {names['0']}, {n});\n" + after
    code = _TIMER.sub(sub, code)
    if not tls:
        return result
    for v in dead:
        if not re.search(rf'\b{v}\b', code.replace(f' {v};', '')):
            code = re.sub(rf'\n[ \t]+[\w ]+\*? {v};(?=\n)', '', code)
    out = []
    for d in decls:
        # char[4] or a struct whose first member is the stream pointer
        m = re.fullmatch(r'(extern )?__thread (?:char (\w+)\[4\]|\w+ (\w+));', d)
        name = m and (m[2] or m[3])
        if name in tls and not re.search(rf'\b{name}\b', re.sub(rf'@{name}@', '', code)):
            d = f'{m[1] or ""}__thread hk_mon_stream* {name};'
            code = code.replace(f'@{name}@', f'*{name}')
        out.append(d)
    code = re.sub(r'@(\w+)@', r'**(hk_mon_stream**)&(\1)', code)
    return out, code, callees


def mftb_blocks(words):
    """words with the SDK's __mftb() loop (mftb rT; cmpwi cr7,rT,0;
    beq- cr7,.-4) reduced to its mftb, marked with the Rc bit: the loop is
    inside the asm. A plain mftb (Havok's timers) stays as it is."""
    words = list(words)
    for i in range(len(words) - 2):
        w = words[i]
        if w & 0xFC1FFFFF == 0x7C0C42E6:
            rt = (w >> 21) & 31
            if words[i + 1] == 0x2F800000 | rt << 16 and words[i + 2] == 0x41DEFFF8:
                words[i] = w | 1                 # the Rc bit (invalid for mftb) marks the loop form
                words[i + 1] = words[i + 2] = NOP
    return tuple(words)


NO_VPTR_GUESS = False
SHARE = False             # a block several paths share is lifted once, with gotos to it (second try, _lift_any)
GOTOS = False              # a jump out of a loop to a block other paths share becomes a goto
VEC_LIB = 0               # helpers of wkc2_vmath.h for the inlined vector maths: 1 joins single uses, 2 keeps each variable
VEC_SIMPLE = re.compile(r'\(vector float\)\(\(vector unsigned char\)\{[^{}]*\}\)|\w+|\((?:vector \w+(?: int| char)?)\)\{[^{}]*\}|\(vector float\)vec_splat_s32\(-?\d+\)')


def vector_constants(address, words):
    """{index: node} of the lvx that read a constant of the original through the TOC."""
    held, out = {}, {}
    if TOC_WORDS is None:
        return out
    for i, w in enumerate(words):
        op, rt, ra, rb = w >> 26, (w >> 21) & 31, (w >> 16) & 31, (w >> 11) & 31
        if op == 31 and (w >> 1) & 0x3FF in (103, 359) and ra == 0 and rb in held:
            data = TOC_WORDS(address, held[rb], 16, True)
            if data and len(data) == 16:
                h = data.hex()
                out[i] = ('K', h[:8]) if h == h[:8] * 4 else ('M', h)
            continue
        if op == 18 and w & 1 or w == 0x4E800421:
            for r in [0, *range(3, 13)]:
                held.pop(r, None)
            continue
        use = register_use(w)
        for r in (use[1], use[4]) if use else ():
            held.pop(r, None)
        if op == 32 and ra == 2:
            held[rt] = s16(w & 0xFFFF)
    return out


VEC_LONG = 240            # a vector expression longer than this gets a variable (forms.relifts: 0, each does)
_VTL = {}


def vtable_loads(words):
    """Indices of lwz rX,0(rY) whose result is a vtable: soon after, a
    slot is read from it (lwz rZ,d(rX)) and that slot's code and TOC words
    (lwz rC,0(rZ); lwz r2,4(rZ)) are read for an indirect call."""
    hit = _VTL.get('w')
    if hit is not None and hit[0] is words:
        return hit[1]
    out = set()
    for i, w in enumerate(words):
        if w >> 26 != 32 or w & 0xFFFF != 0:
            continue
        rx = (w >> 21) & 31
        slots, live = set(), True                          # live: rX still holds the vtable
        code = toc = False
        for j in range(i + 1, min(i + 16, len(words))):
            u = words[j]
            if u >> 26 in (14, 15):
                slots.discard((u >> 21) & 31)
                live = live and (u >> 21) & 31 != rx
            if u >> 26 == 31 and (u >> 1) & 0x3FF == 444:
                slots.discard((u >> 16) & 31)
                live = live and (u >> 16) & 31 != rx
            if u >> 26 == 32:
                rt_, ra_, d_ = (u >> 21) & 31, (u >> 16) & 31, u & 0xFFFF
                if ra_ not in slots:
                    slots.discard(rt_)
                if ra_ == rx and live:
                    slots.add(rt_)
                elif ra_ in slots and d_ == 0:
                    code = True
                elif ra_ in slots and d_ == 4 and rt_ == 2:
                    toc = True
                live = live and rt_ != rx
            if code and toc:
                out.add(i)
                break
        # Or a function pointer's descriptor: its code word goes to CTR, its TOC to r2.
        near = words[i + 1:i + 8]
        if 0x7C0903A6 | rx << 21 in near and 0x80400004 | w & 0x001F0000 in near:
            out.add(i)
    _VTL['w'] = (words, out)
    return out


def _unpeel(words, blocks, order, succs):
    """GCC copies a loop's first test in front of the loop and enters it
    behind the test, at the step and its bdnz (fn_0001416c). Where the block
    in front of the loop ends with the instructions and the branch of the
    block the bdnz leads to, let it go there instead."""
    def way(b):                                       # where an edge leads: a plain return is one place
        body, term = blocks[b]
        return 'ret' if term[0] == 'ret' and len(body) == 1 else b

    def branch(b):                                    # {(condition, taken?): where}
        t = blocks[b][1]
        if t[0] not in ('cond', 'condret') or (t[1] >> 21) & 0x14 != 4:
            return None
        sense = (t[1] >> 24) & 1
        yes, no = (way(t[2]), way(t[3])) if t[0] == 'cond' else ('ret', way(t[2]))
        return (t[1] >> 16) & 31, *((yes, no) if sense else (no, yes))

    def same(p, mine, sig):
        if mine is None or mine[0] != sig[0]:
            return False
        for x, y in zip(mine[1:], sig[1:]):
            if x == y:
                continue
            # p - start before p has moved: li 0 for the loop's subf (fn_00a43938).
            if 'ret' not in (x, y) and blocks[x][1] == blocks[y][1] and len(blocks[x][0]) == len(blocks[y][0]) == 1:
                lx, ly = words[blocks[x][0][0]], words[blocks[y][0][0]]
                ra, rb = (ly >> 16) & 31, (ly >> 11) & 31
                if lx & 0xFC1FFFFF == 0x38000000 and ly >> 26 == 31 and (ly >> 1) & 0x3FF == 40 and (lx ^ ly) & 0x03E00000 == 0 \
                        and any(z & 0xFC0007FE == 0x7C000378 and {(z >> 21) & 31, (z >> 16) & 31} == {ra, rb} for z in words):
                    continue
            # In front of the loop the counter is still 0: li r3,0 again,
            # then on where the loop's own way out leads (fn_002810e0).
            if x == 'ret' or blocks[x][1] != ['goto', y] or not blocks[x][0] \
                    or any(words[i] >> 26 != 14 or (words[i] >> 16) & 31 or words[i] not in [words[j] for j in blocks[p][0]]
                           for i in blocks[x][0]):
                return False
        return True

    for h in order:                                   # h: the step, with the bdnz to b
        body, term = blocks[h]
        if term[0] != 'cond' or (term[1] >> 21) & 0x16 != 0x10:
            continue
        b = term[2]
        sig = branch(b)
        if b == h or sig is None or h not in succs(b) or not blocks[b][0]:
            continue
        for p in order:
            if p in (b, h):
                continue
            mine, mark = list(blocks[p][0]), branch(p)
            if h not in succs(p):
                # The counter set up between the test's copy and the jump into
                # the loop (fn_00a43938).
                q = next((q for q in succs(p) if blocks[q][1] == ['goto', h] and q != b), None)
                if q is None or mark is None or sum(q in succs(o) for o in order) != 1 \
                        or any(words[i] >> 26 in (18, 19) or words[i] >> 26 in range(32, 56) or words[i] >> 26 in (58, 62)
                               or words[i] >> 26 == 31 and not _simple31(words[i]) for i in blocks[q][0]):
                    continue
                mine += blocks[q][0]
                mark = (mark[0], *(h if x == q else x for x in mark[1:]))
            if not same(p, mark, sig):
                # The same test with the start values folded in: let it be
                # made in the loop.
                if mark is None or mark[0] != sig[0]:
                    continue
                q = None if h in succs(p) else q
                sides = [(x, y) for x, y in zip(mark[1:], sig[1:]) if (x, y) != (h, h)]
                before, k = [], p
                while len(from_ := [o for o in order if k in succs(o)]) == 1 and from_[0] not in before and from_[0] != p:
                    k = from_[0]
                    before.insert(0, k)
                if len(sides) == 1 and h not in sides[0] and _same_test(words, blocks, p, q, b, *sides[0], before):
                    if q is None:
                        blocks[p][1] = ['goto', b]
                    else:
                        blocks[p][1], blocks[q][1] = ['goto', q], ['goto', b]
                continue
            want = [words[i] for i in blocks[b][0]]
            moved, stay, k, give = [], [], len(want) - 1, None
            for i in reversed(mine):
                if k >= 0 and (words[i] == want[k] or sig[0] & 3 == 2 and _swapped_compare(words[i]) == want[k]):
                    moved.append(i)
                    k -= 1
                elif k == 0 and words[i] >> 26 in (32, 34, 40, 42) and words[i] & 0xFFE0FFFF == want[0] & 0xFFE0FFFF \
                        and (words[i] >> 16) & 31 and (want[0] >> 16) & 31:
                    # The copy reads through another address register: hand
                    # its value to the loop's (fn_004b1350).
                    moved.append(i)
                    give = ((words[i] >> 16) & 31, (want[0] >> 16) & 31)
                    k -= 1
                elif k >= 0:
                    stay.append(i)
                    x = words[i]
                    if x >> 26 in (18, 36, 38, 40, 42, 44, 45, 47, 52, 54, 62) or x >> 26 == 31 and not _simple31(x):
                        break
                else:
                    stay.append(i)
            if k >= 0:
                continue
            ok = True
            for m in moved:                           # each moved behind the later ones that stay
                for i in stay:
                    if i > m:
                        a, c = _use(words[m]), _use(words[i])
                        if a is None or c is None or a[1] in c[0] or c[1] is not None and (c[1] in a[0] or c[1] == a[1]):
                            ok = False
            if ok:
                blocks[p][0] = sorted(stay)
                if give is not None:                  # mr
                    words.append(0x7C000378 | give[0] << 21 | give[1] << 16 | give[0] << 11)
                    blocks[p][0].append(len(words) - 1)
                blocks[p][1] = ['goto', b]


class _Sym:
    """The values a block computes, as expressions over the registers it
    starts with: enough to see that two tests are the same one, the first
    with the loop's start values folded in."""
    def __init__(self, regs=None, mem=0):
        self.r, self.mem = dict(regs or {}), mem

    def get(self, k):
        return self.r.get(k, ('r', k))

    def copy(self):
        return _Sym(self.r, self.mem)

    @staticmethod
    def add(a, b):
        if isinstance(a, int) and isinstance(b, int):
            return a + b
        if isinstance(a, int):
            a, b = b, a
        if b == 0:
            return a
        if isinstance(b, int):
            return _Sym.add(a[1], a[2] + b) if a[0] == '+' and isinstance(a[2], int) else ('+', a, b)
        for x, y in ((a, b), (b, a)):
            if x[0] == '+' and isinstance(x[2], int):
                return _Sym.add(_Sym.add(x[1], y), x[2])
        return ('+', *sorted((a, b), key=repr))

    def run(self, w):
        """One instruction; its comparison, if it is one; False if unknown."""
        op, t, a, b = w >> 26, (w >> 21) & 31, (w >> 16) & 31, (w >> 11) & 31
        xo, g = (w >> 1) & 0x3FF, self.get
        if op == 14:
            self.r[t] = self.add(g(a) if a else 0, s16(w & 0xFFFF))
        elif op == 15:
            self.r[t] = self.add(g(a) if a else 0, s16(w & 0xFFFF) << 16)
        elif op in (32, 34, 40, 42, 48, 50):
            self.r[t + 32 * (op >= 48)] = ('ld', op, self.add(g(a) if a else 0, s16(w & 0xFFFF)), self.mem)
        elif op in (36, 38, 44, 52, 54, 62):
            self.mem += 1
        elif op in (10, 11):
            return (op, (w >> 21) & 1, g(a), w & 0xFFFF)
        elif op == 31 and xo in (0, 32):
            return (xo, (w >> 21) & 1, g(a), g(b))
        elif op == 63 and xo == 0:
            return ('f', g(a + 32), g(b + 32))
        elif op == 31 and w & 1 or op == 18:
            return False
        elif op == 31 and xo == 444 and t == b:
            self.r[a] = g(t)
        elif op == 31 and xo == 266:
            self.r[t] = self.add(g(a), g(b))
        elif op == 31 and xo == 40:
            self.r[t] = 0 if g(a) == g(b) else self.add(g(b), -g(a)) if isinstance(g(a), int) else ('-', g(b), g(a))
        elif op == 31 and xo == 467:
            pass
        elif op == 30 and (w >> 2) & 7 == 0 and not w & 1 and w & 0xF802 == 0 and ((w >> 6) & 31 | w & 32) == 32:
            self.r[a] = g(t)                             # clrldi 32: an address
        elif op == 31 and xo == 986 and isinstance(g(t), int):
            self.r[a] = g(t)
        elif op == 21 and not w & 1 and g(t) == 0:
            self.r[a] = 0
        elif op == 7:
            self.r[t] = 0 if g(a) == 0 else ('*', g(a), w & 0xFFFF)
        elif op in (20, 21, 24, 25, 26, 27, 30) and not w & 1 or op == 31 and _simple31(w):
            u = register_use(w)
            if u is None or u[1] is None:
                return False
            self.r[u[1]] = (w & ~(0x3FF << 16) & ~((31 << 11) if op == 31 else 0), *(g(k) for k in u[0]))
        else:
            return False
        return None


def _same_test(words, blocks, p, q, b, x, y, before=()):
    """Whether the test ending block p is the one ending block b on b's first
    run after p and then q (the counter's setup), and the way out x of the
    first gives the same values as the way out y of the second."""
    st, test = _Sym(), None
    for k in before:                                   # the blocks that lead only here: copies made there
        for i in blocks[k][0]:
            if st.run(words[i]) is False:
                st = _Sym(None, st.mem + 1)
    for i in blocks[p][0]:
        c = st.run(words[i])
        if c is False:
            return False
        test = c or test
    out = st.copy()
    for i in blocks[q][0] if q is not None else ():
        if st.run(words[i]) is not None:
            return False
    mine = None
    for i in blocks[b][0]:
        c = st.run(words[i])
        if c is False:
            return False
        mine = c or mine
    if test is None or test != mine:
        return False
    if x == y:
        return True
    if 'ret' in (x, y):
        return False

    def path(k):                                       # the blocks from k on, as far as they are one line
        seen = [k]
        while blocks[k][1][0] == 'goto' and blocks[k][1][1] not in seen:
            k = blocks[k][1][1]
            seen.append(k)
        return seen
    px, py = path(x), path(y)
    meet = next((k for k in px if k in py), None)
    if meet is None:
        if blocks[px[-1]][1] != ['ret'] or blocks[py[-1]][1] != ['ret']:
            return False
        cut = lambda ks: [i for k in ks for i in blocks[k][0]][:-1] if ks else []
    else:
        cut = lambda ks: [i for k in ks[:ks.index(meet)] for i in blocks[k][0]]
    changed = set()
    for s_, ks in ((out, px), (st, py)):
        for i in cut(ks):
            u = _use(words[i])
            if s_.run(words[i]) is not None or u is None:
                return False
            changed.add(u[1])
    return all(out.get(k) == st.get(k) for k in changed if k is not None)


def _use(x):
    if x >> 26 == 31 and (x >> 1) & 0x3FF == 467:        # mtctr, mtlr
        return [(x >> 21) & 31], None
    return register_use(x)


def _swapped_compare(x):
    if x >> 26 == 31 and (x >> 1) & 0x3FF in (0, 32):
        return x & 0xFFE007FF | (x >> 11 & 31) << 16 | (x >> 16 & 31) << 11
    return None


def _simple31(x):
    """An op-31 word without a memory access."""
    xo = (x >> 1) & 0x3FF
    return xo in (0, 32, 28, 40, 104, 124, 235, 266, 316, 339, 444, 467, 824, 826, 922, 954, 986, 24, 536, 792)


def relayout(words):
    """words with the basic blocks reordered so that every loop is one run
    of blocks, its header first and its one latch last, an if's parts come
    before their join, and code that leaves a loop on its way to the exit
    (if (x) { ...; break; }) stands inside it. GCC's block reordering moves
    such parts behind the function's return, and duplicates a counted loop's
    bdnz at the end of each path; the source has neither. None if nothing
    changes or the shape is not handled (jump tables, irreducible loops)."""
    n, given = len(words), words
    words = list(words)
    if n > 4000:
        return None
    # The blocks: {start: (body words' range, terminator, successors)}.
    starts = {0}
    for i, x in enumerate(words):
        op = x >> 26
        if op == 16:
            if x & 3:
                return None
            t = i + (s16(x & 0xFFFC) >> 2)
            if not 0 <= t < n or i + 1 >= n:
                return None
            starts |= {t, i + 1}
        elif op == 18 and not x & 1:
            if x & 2:
                return None
            t = i + (branch_target(0, x) >> 2)
            if 0 <= t < n:
                starts.add(t)
            starts.add(i + 1)
        elif op == 19 and (x >> 1) & 0x3FF in (16, 528) and x != 0x4E800421:
            if (x >> 1) & 0x3FF == 528 or x & 1:
                return None
            starts.add(i + 1)
    order = sorted(s for s in starts if s < n)
    blocks = {}
    for k, b in enumerate(order):
        end = order[k + 1] if k + 1 < len(order) else n
        x = words[end - 1]
        op = x >> 26
        body = list(range(b, end))
        if op == 16:
            term = ['cond', x, end - 1 + (s16(x & 0xFFFC) >> 2), end]
            body.pop()
        elif op == 18 and not x & 1:
            t = end - 1 + (branch_target(0, x) >> 2)
            term = ['goto', t] if 0 <= t < n else ['tail']
            if term[0] == 'goto':
                body.pop()
        elif x == BLR:
            term = ['ret']
        elif op == 19 and (x >> 1) & 0x3FF == 16:
            if end >= n:
                return None
            term = ['condret', x, end]
            body.pop()
        else:
            if end >= n:                               # a call that never returns (_Unwind_Resume)
                if not any(w >> 26 == 18 and w & 1 for w in words[max(b, n - 2):]):
                    return None
                term = ['tail']
            else:
                term = ['goto', end]
        blocks[b] = [body, term]

    def succs(b):
        t = blocks[b][1]
        return t[2:] if t[0] == 'cond' else [t[1]] if t[0] == 'goto' else [t[2]] if t[0] == 'condret' else []

    def retarget(b, old, new):
        t = blocks[b][1]
        for k in range(2 if t[0] in ('cond', 'condret') else 1, len(t)):
            if t[k] == old:
                t[k] = new

    for b in order:                                   # through blocks that only branch on
        for s in set(succs(b)):
            t, k = s, 0
            while not blocks[t][0] and blocks[t][1][0] == 'goto' and k < 8:
                t, k = blocks[t][1][1], k + 1
            if t != s:
                retarget(b, s, t)

    def closure(roots, stop=()):
        seen, work = set(), [r for r in roots if r not in stop]
        while work:
            b = work.pop()
            if b in seen:
                continue
            seen.add(b)
            work += [s for s in succs(b) if s not in seen and s not in stop]
        return seen
    _unpeel(words, blocks, order, succs)
    live = closure([0])
    for b in live:                                    # a tail call or return shares its block's words
        if blocks[b][1][0] == 'cond' and blocks[b][1][2] == blocks[b][1][3]:
            return None
    dead = [b for b in order if b not in live and blocks[b][0]]
    # Dominators.
    post, seen = [], set()
    work = [(0, iter(succs(0)))]
    seen.add(0)
    while work:
        b, it = work[-1]
        for s in it:
            if s not in seen:
                seen.add(s)
                work.append((s, iter(succs(s))))
                break
        else:
            post.append(b)
            work.pop()
    rpo = post[::-1]
    preds = {b: [] for b in live}
    for b in live:
        for s in succs(b):
            preds[s].append(b)
    dom = {b: set(live) for b in live}
    dom[0] = {0}
    changed = True
    while changed:
        changed = False
        for b in rpo[1:]:
            new = set.intersection(*(dom[p] for p in preds[b])) | {b}
            if new != dom[b]:
                dom[b], changed = new, True
    place = {b: k for k, b in enumerate(rpo)}
    loops = {}
    for b in rpo:
        for s in succs(b):
            if s in dom[b]:
                body, work = loops.setdefault(s, {s}), [b]
                while work:
                    x = work.pop()
                    if x not in body:
                        body.add(x)
                        work += preds[x]
            elif place[s] <= place[b]:
                return None                           # irreducible
    if 0 in loops:
        return None
    extra = [n + 1]                                   # ids of new blocks

    def fresh(body, term):
        blocks[extra[0]] = [body, term]
        extra[0] += 1
        return extra[0] - 1

    key = {b: b for b in blocks}                      # the original place, for ties
    shape = {}                                        # header: (nodes, latch, exit)
    for h in sorted(loops, key=lambda h: len(loops[h])):
        body = set(loops[h])
        for h2, (nodes2, _, e2) in shape.items():
            if h2 in body:
                body |= nodes2
                if e2 is not None and blocks[e2][1][1] in body:
                    body.add(e2)
        back = [b for b in body if h in succs(b)]
        counted = [b for b in back if blocks[b][1][0] == 'cond' and (blocks[b][1][1] >> 21) & 0x16 == 0x10]
        outs = {s for b in body for s in succs(b) if s not in body}
        exit_ = None
        if counted:
            if len(counted) != len(back) or len({blocks[b][1][3] for b in counted}) != 1:
                return None
            exit_ = blocks[counted[0]][1][3]
            if exit_ in body:
                return None
        # What only the loop reaches, before the exit, belongs into it.

        def absorbed(e):
            got = set()
            after = closure([e], ()) if e is not None else set()
            for c in outs - {e}:
                part = closure([c], (e,)) - body
                if part & after or any(h not in dom.get(b, ()) for b in part):
                    continue
                if any(b in part and p not in body and p not in part for p in blocks if p in live or p > n for b in succs(p)):
                    continue
                if any(s in body for b in part for s in succs(b)):
                    continue
                got |= part
            return got
        if exit_ is None and outs:
            single = [b for b in back if blocks[b][1][0] == 'cond']
            latch_out = {s for b in single for s in succs(b) if s != h}

            def ends_only(c):                         # a way out that only returns, no loops
                part = closure([c])
                return not part & set(shape) and not part & set(loops) and len(part) <= 6
            exit_ = max(outs, key=lambda e: (len(outs & (absorbed(e) | {c for c in outs - {e} if ends_only(c)})),
                                             not ends_only(e), e in latch_out, e))
        body |= absorbed(exit_)
        inner = set()
        for h2, (nodes2, _, _) in shape.items():
            if h2 != h and h2 in body:
                inner |= nodes2
                body |= nodes2
        ends = [b for b in back if b not in inner and all(s == h or s not in body for s in succs(b))]
        if len(back) == 1 and ends:
            latch = back[0]
        elif counted:
            latch = fresh([], ['cond', blocks[counted[0]][1][1], h, exit_])
            for b in counted:
                blocks[b][1] = ['goto', latch]
        else:
            latch = fresh([], ['goto', h])
            for b in back:
                retarget(b, h, latch)
        key[latch] = key.get(latch, max(body))
        body.add(latch)
        if exit_ is not None:                         # one block right behind the loop
            out = fresh([], ['goto', exit_])
            key[out] = latch
            for b in body:
                retarget(b, exit_, out)
            exit_ = out
        shape[h] = (body, latch, exit_)
        for h2, (nodes2, l2, e2) in shape.items():    # an enclosing loop owns the inner one's exit block
            if h2 != h and h2 in body and e2 is not None:
                body.add(e2)

    out, state = [], set()

    def arrange(nodes, first, last):
        """nodes in order: topological, by original place among the ready."""
        tops = [h for h in shape if h in nodes and h != first]
        owner = {}
        for h in sorted(tops, key=lambda h: -len(shape[h][0])):
            if h in owner:
                continue
            for b in shape[h][0] | ({shape[h][2]} if shape[h][2] is not None else set()):
                owner.setdefault(b, h)
        own = lambda b: owner.get(b, b)
        items = {own(b) for b in nodes}
        inside = {}
        for b in nodes:
            inside.setdefault(own(b), []).append(b)
        need = {i: set() for i in items}
        for b in nodes:
            for s in succs(b):
                if s in nodes and own(s) != own(b) and s != first:
                    need[own(s)].add(own(b))
        ready = []
        left = set(items)
        while left:
            free = [i for i in left if not need[i] & left and (i != own(last) or len(left) == 1)] if last is not None \
                else [i for i in left if not need[i] & left]
            if not free:
                raise Fail('layout')
            i = first if first in free else min(free, key=lambda i: key.get(i, i))
            left.discard(i)
            if i in shape and i != first:
                nodes2, latch2, exit2 = shape[i]
                arrange(nodes2, i, latch2)
                if exit2 is not None:
                    out.append(exit2)
            else:
                out.append(i)
    try:
        every = set(live)
        for nodes, latch, e in shape.values():
            every |= nodes | ({e} if e is not None else set())
        arrange(every, 0, None)
    except (Fail, RecursionError):
        return None
    if len(out) != len(set(out)) or set(out) != every:
        return None
    # The code: each block, then the branches its terminator needs here.
    code, begins = [], {}
    seq = out + dead
    for k, b in enumerate(seq):
        begins[b] = len(code)
        after = seq[k + 1] if k + 1 < len(seq) else None
        body, term = blocks[b]
        code += [('w', i) for i in body]
        if term[0] == 'goto':
            if term[1] != after:
                code.append(('b', term[1]))
        elif term[0] == 'cond':
            _, x, t, f = term
            if f == after:
                code.append(('c', x, t))
            elif t == after and (x >> 21) & 0x14 == 4:
                code.append(('c', x ^ (8 << 21), f))
            else:
                code += [('c', x, t), ('b', f)]
        elif term[0] == 'condret':
            code.append(('r', term[1]))
            if term[2] != after:
                code.append(('b', term[2]))
    if any(c[-1] not in begins for c in code if c[0] in 'bc'):
        return None                                    # a branch to a block no path from the top reaches in this order
    new = []
    for i, c in enumerate(code):
        if c[0] == 'w':
            x = words[c[1]]
            if x >> 26 == 18:                          # bl, or a tail call: the same target from here
                x = x & 0xFC000003 | (branch_target(0, x) + 4 * (c[1] - i)) & 0x3FFFFFC
        elif c[0] == 'r':
            x = c[1]
        elif c[0] == 'b':
            x = 0x48000000 | 4 * (begins[c[1]] - i) & 0x3FFFFFC
        else:
            x = c[1] & 0xFFFF0003 | 4 * (begins[c[2]] - i) & 0xFFFC
        new.append(x)
    return tuple(new) if new != list(given) else None


PEELED_FAILS = ('jump into a loop body', 'branch out of a loop body', 'too much duplicated', 'return path loops back', 'if without a join')
LAYOUT_FAILS = ('counted loop without', 'loop condition field', 'induction variable not', 'offset from an induction', 'if without a join', 'too much duplicated', 'branch out of a loop body', 'jump into a loop body', 'return path loops back', 'bdnz that',
                'if without a join', 'falls off the end', 'too much duplicated', 'counted while loop',
                'counted loop body never', 'BO ', 'bdz outside', 'blocks lost')


def _lift_any(address, words, arity):
    """Lift; if the block layout stopped it, lift again with the blocks in
    source order (relayout)."""
    global WHY
    why, probe = WHY, Counter()
    WHY = probe
    words = alloca_frame(words) or words
    try:
        r = _lift_shapes(address, words, arity)
        if r is None and any(k.startswith(LAYOUT_FAILS) for k in probe):
            new = relayout(words)
            if new is not None:
                WHY = Counter()
                r = _lift_shapes(address, new, arity)
                if WHY:
                    probe = Counter({f'{k} (relaid)': c for k, c in WHY.items()})
        if r is None and any(k.startswith(LAYOUT_FAILS) for k in probe):
            global SHARE, GOTOS
            try:
                for SHARE in (False, True):                # jumps out of loops, then shared blocks too
                    GOTOS = True
                    for ws in (words, relayout(words)):
                        if r is None and ws is not None:
                            WHY = Counter()
                            r = _lift_shapes(address, ws, arity)
            finally:
                SHARE = GOTOS = False
            if WHY:
                probe = Counter({f'{k} (shared)': c for k, c in WHY.items()})
        if r is None and any(k.startswith(('bdnz that', 'bdz outside', 'counted loop without', 'induction variable not')) for k in probe):
            ws = unpeeled(words)
            for w2 in (ws, ws and relayout(ws)):
                if r is None and w2 is not None:
                    WHY = Counter()
                    r = _lift_shapes(address, w2, arity)
            ws = register_counters(words)
            try:
                for GOTOS in (False, True):
                    for w2 in (ws, ws and relayout(ws)):
                        if r is None and w2 is not None:
                            WHY = Counter()
                            r = _lift_shapes(address, w2, arity)
            finally:
                GOTOS = False
            if WHY and ws is not None:
                probe = Counter({f'{k} (counter)': c for k, c in WHY.items()})
        if r is None and any(k.startswith('condition field never set') for k in probe):
            ws = split_tests(words)
            for w2 in (ws, ws and relayout(ws)):
                if r is None and w2 is not None:
                    WHY = Counter()
                    r = _lift_shapes(address, w2, arity)
        if r is None and any(k.startswith(PEELED_FAILS) for k in probe):
            ws, tries = unpeeled_tests(words), 0
            while r is None and ws is not None and tries < 4:
                for w2 in (ws, relayout(ws)):
                    if r is None and w2 is not None:
                        WHY = Counter()
                        r = _lift_shapes(address, w2, arity)
                ws, tries = unpeeled(ws) or unpeeled_tests(ws), tries + 1
        if r is None and any(w == 0x7C21016A for w in words[:12]):
            big = big_frame(words)
            if big is not None:
                WHY = Counter()
                BIG[address] = big[1]
                r = _lift_shapes(address, big[0], arity)
                if WHY:
                    probe = Counter({f'{k} (big frame)': c for k, c in WHY.items()})
        if r is None and any(k.startswith(('red zone', 'address in the linkage', 'frame access in the linkage', 'stack load')) or ' read before it is set' in k
                             for k in probe):
            tried = None
            for addresses in (False, True):                # an address may be a base below the locals (fn_00d9336c)
                new = leaf_frame(words, addresses)
                if r is None and new is not None and new != tried:
                    WHY, tried = Counter(), new
                    r = _lift_shapes(address, new, arity)
                    if WHY:
                        probe = Counter({f'{k} (leaf)': c for k, c in WHY.items()})
    finally:
        WHY = why
    if why is not None and r is None:
        why.update(probe)
    return r


NARROW_ADDR = re.compile(r'\((u8|u16)\)\((?=\(&[^()]*\)\)|\(&\([^()]*\)[^()]*\)\)|\(char\*\))')
PPU = re.compile(r'\b(?:vsplat|__(?:fsqrts?|fsels?|l?w?sync|isync|eieio|lwbrx|stwbrx|dcbt|lwarx|ldarx|stwcx|stdcx))\(')   # needs wkc2_ppu.h
VMATH = re.compile(r'\b(?:' + '|'.join(vmath.HELPERS) + r')\b')          # needs wkc2_vmath.h
SCRATCH = re.compile(r'/\*(vec from|rot64|mulhd|red zone|frame|return address|thread pointer|condition register|thread-local high)\*/')


BIG = {}         # address: size of the locals, for a frame past 32 KB (big_frame)


def big_frame(words):
    """(words with an ordinary prologue, size of the locals) for a frame past
    32 KB: mr r12,r1; lis/ori rX; stdux r1,r1,rX, with the registers saved
    below r12 and restored through ld r11,0(r1) (fn_0071a860)."""
    w = list(words)
    k = w.index(0x7C21016A) if 0x7C21016A in w[:12] else next((i for i, x in enumerate(w[:12]) if x & 0xFFFF07FF == 0x7C21016A), None)
    if k is None:
        return None
    rx = (w[k] >> 11) & 31
    value = None
    for i in range(k):
        x = w[i]
        op, t, a, imm = x >> 26, (x >> 21) & 31, (x >> 16) & 31, x & 0xFFFF
        if op == 15 and t == rx and a == 0:
            value = s16(imm) << 16
            w[i] = NOP
        elif op == 24 and a == rx and t == rx and value is not None:
            value |= imm
            w[i] = NOP
        elif x == 0x7C2C0B78:                          # mr r12,r1
            w[i] = NOP
    if value is None or value >= 0:
        return None
    w[k] = 0xF8218001 | (-32752 & 0xFFFC)
    saves = 0
    for i, x in enumerate(w):
        op, t, a, d = x >> 26, (x >> 21) & 31, (x >> 16) & 31, s16(x & 0xFFFC)
        if i < 40 and a == 12 and op in (54, 62) and (d < 0 or d == 16):
            saves += d < 0
            w[i] = NOP
        elif x == 0xE9610000:                          # ld r11,0(r1): the epilogue
            for j in range(i, min(i + 40, len(w))):
                y = w[j]
                if y == 0x7D615B78:                    # mr r1,r11
                    w[j] = NOP
                    break
                if (y >> 16) & 31 == 11 and y >> 26 in (50, 58) and s16(y & 0xFFFC) <= 16 or y & 0xFC1FFFFF == 0x7C0803A6:
                    w[j] = NOP
            # `bl` right before it has no nop: keep that visible (a same-file callee, fn_0071a860)
            w[i] = 0x60210000 if i and w[i - 1] >> 26 == 18 and w[i - 1] & 3 == 1 else NOP
    return tuple(w), -value - LOCALS - 8 * saves


def leaf_frame(words, addresses=True):
    """A function without a frame keeps its locals below the stack pointer.
    Such words with the locals moved to where a frame would hold them, and
    stw rN,-32(r1) with them; None if there are none or it has a frame."""
    low, homes = 0, False
    for w in words:
        op, ra = w >> 26, (w >> 16) & 31
        if op == 62 and w & 3 == 1 and ra == 1 or op == 31 and ra == 1 and (w >> 1) & 0x3FF in (181, 183):
            return None
        if ra == 1 and (36 <= op <= 39 or op in (44, 52, 54) or op == 62):
            low = min(low, s16(w & 0xFFFF))
        if addresses and ra == 1 and op == 14 and (w >> 21) & 31 != 1:      # an address there (fn_005134c0)
            low = min(low, s16(w & 0xFFFF))
        if ra == 1 and (32 <= op <= 55 or op in (58, 62) or op == 14 and (w >> 21) & 31 != 1) and 48 <= s16(w & 0xFFFC) < 112:
            homes = True                                                    # a parameter in its home slot (fn_0018acd4)
    if not low and not homes:
        return None
    low = low // 16 * 16
    size = LOCALS - low + 15 & ~15
    if homes and any(w >> 26 == 18 and not 0 <= i + (branch_target(0, w) >> 2) < len(words) for i, w in enumerate(words)):
        homes = False
    out = [0xF8210001 | -size & 0xFFFC] if homes else []
    for w in words:
        op, ra = w >> 26, (w >> 16) & 31
        if ra == 1 and (op == 14 or 32 <= op <= 55 or op in (58, 62)):
            low2 = w & 3 if op in (58, 62) else 0
            d = s16(w & 0xFFFF) - low2
            if homes and d >= 48:
                w = w & 0xFFFF0000 | (d + size) & 0xFFFF | low2
            if d < 0:
                w = w & 0xFFFF0000 | (d - low + LOCALS) & 0xFFFF | low2
        out.append(w)
    return tuple(out)


def _lift_shapes(address, words, arity):
    """Lift; a function failing on a jump into a loop body is lifted again
    with those loops rotated (rotated_loops)."""
    global WHY
    why = WHY
    probe = Counter()
    WHY = probe
    try:
        r = None
        sw = search_loops(words) if any(x >> 26 == 16 and (x >> 21) & 0x16 == 0x12 for x in words) else None
        if sw is not None:
            globals()['SEARCH_LOOP'] = True
            try:
                r = _lift_v(address, sw, arity)
            finally:
                globals()['SEARCH_LOOP'] = False
        if r is None:
            r = _lift_v(address, words, arity)
    finally:
        WHY = why
    if r is None and (any(k.startswith(('jump into a loop body', 'BO ')) for k in probe)
                      or any(x >> 26 == 16 and (x >> 21) & 0x16 == 0x12 for x in words)):   # a bdz
        rw = rotated_loops(words)
        if rw is not None:
            return _lift_v(address, rw, arity)
    if r is None and any(k.startswith('counted loop without mtctr') for k in probe):
        uw = unclamped(words)
        if uw is not None:
            probe2 = Counter()
            WHY = probe2
            try:
                r = _lift_v(address, uw, arity)
            finally:
                WHY = why
            if r is not None:
                return r
    if why is not None:
        why.update(probe)
    return r


SHIFT_MUL = re.compile(r'\(int\)\(\(int\)\(\(u32\)\((?P<e>.+?)\) << (?P<a>\d+)\) (?P<op>[-+]) '
                       r'\(int\)\(\(u32\)\((?P=e)\) << (?P<b>\d+)\)\)')


def _shift_mults_x(code):
    """[code] with a multiply the lifter wrote as two shifts of one value,
    `(int)((int)((u32)(E) << 3) - (int)((u32)(E) << 1))`, written as the
    multiply `(int)((u32)(E) * 6)`: GCC expands it to the same shifts but
    allocates the value's register as the original (fn_008c5128, an
    array of 6-byte records). [] if there is none."""
    def rep(m):
        e = m.group('e')
        if e.count('(') != e.count(')'):
            return m.group(0)
        a, b = 1 << int(m.group('a')), 1 << int(m.group('b'))
        return f'(int)((u32)({e}) * {a - b if m.group("op") == "-" else a + b})'
    new = SHIFT_MUL.sub(rep, code)
    return [new] if new != code else []

def lift(address, words, arity):
    """Lift (_lift_any), with a multiply GCC expanded to two shifts written
    as the multiply (permute.shift_mults; WKC2_SHIFT_MULTS=0 turns it off)."""
    r = _lift_any(address, words, arity)
    if r is not None and os.environ.get('WKC2_SHIFT_MULTS', '1') != '0':
        v = _shift_mults_x(r[1])
        if v:
            r = (r[0], v[0], r[2])
    return r


def _wide64(text):
    """text, a negation -X or a sum or difference (A + B) / (A - B) at its
    top level, computed in 64 bits from its 32-bit operands sign-extended:
    -(long long)(int)(X), ((long long)(int)(A) + B). None for anything
    else."""
    t = text.strip()
    while t.startswith('(') and _close(t, 0) == len(t) - 1:
        t = t[1:-1].strip()
    if t.startswith('-') and not t.startswith('--'):
        x = t[1:]
        if x.count('(') == x.count(')') and _top_level_ops(x) == 0:
            return f'-(long long)(int)({x})'
        return None
    inner, depth = t, 0
    for i, c in enumerate(inner):
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
        elif depth == 0 and inner[i:i + 3] in (' + ', ' - '):
            a, op, b = inner[:i], inner[i + 1], inner[i + 3:]
            if re.fullmatch(r'-?\d+', b):
                return f'((long long)(int)({a}) {op} {b})'
            return f'((long long)(int)({a}) {op} (long long)(int)({b}))'
    return None


def _top_level_ops(text):
    """How many binary operators text has outside parentheses."""
    depth, n = 0, 0
    for i, c in enumerate(text):
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
        elif depth == 0 and text[i:i + 3] in (' + ', ' - ', ' * ', ' / ', ' & ', ' | ', ' ^ '):
            n += 1
    return n


def _close(text, i):
    """The index of the parenthesis closing the one at i, or -1."""
    depth = 0
    for j in range(i, len(text)):
        if text[j] == '(':
            depth += 1
        elif text[j] == ')':
            depth -= 1
            if depth == 0:
                return j
    return -1

def unclamped(words):
    """GCC counts a loop of n trips with CTR = max(n, 1): mtctr n; blt
    crN,T ... T: li rX,1; mtctr rX; b back. The source has no such branch
    (for (i = 0; i < n; i++) after n > 0): drop it, and T with it."""
    w = list(words)
    done = False
    for i, x in enumerate(w):
        if x >> 26 != 16 or x & 3:
            continue
        t = i + (s16(x & 0xFFFC) >> 2)
        if not (0 <= t and t + 2 < len(w)):
            continue
        a, b, c = w[t], w[t + 1], w[t + 2]
        if a & 0xFC1FFFFF != 0x38000001 or b & 0xFC1FFFFF != 0x7C0903A6 or (a >> 21) & 31 != (b >> 21) & 31:
            continue                                  # li rX,1; mtctr rX
        if c >> 26 != 18 or c & 3 or t + 2 + (branch_target(0, c) >> 2) != i + 1:
            continue                                  # b back to after the blt
        if not any(y & 0xFC1FFFFF == 0x7C0903A6 for y in w[max(0, i - 4):i]):
            continue                                  # mtctr n just before
        if w[t - 1] != 0x4E800020:                    # T must follow a blr: it becomes three
            continue
        w[i] = NOP
        w[t:t + 3] = [0x4E800020] * 3
        done = True
    return w if done else None


def byval_groups(words):
    """Structs passed by value: parameter registers stored to their home
    slots (std rN,frame+48+8*(N-3)(r1)) where the code reads the slots other
    than as an int's low word (lwz at +4). {first register: registers}."""
    frame = next((-s16(w & 0xFFFC) for w in words[:6] if w >> 26 == 62 and w & 3 == 1 and (w >> 16) & 31 == 1), None)
    if frame is None:
        frame = 0                                      # a leaf function: in the caller's frame
    homes, reads = set(), []
    for w in words:
        op, rt, ra = w >> 26, (w >> 21) & 31, (w >> 16) & 31
        if ra != 1:
            continue
        d = s16(w & 0xFFFF) if op != 58 and op != 62 else s16(w & 0xFFFC)
        if d < frame + 48:
            continue
        if op == 62 and w & 3 == 0 and 3 <= rt <= 10 and d == frame + 48 + 8 * (rt - 3):
            homes.add(rt)
        elif op in (32, 34, 40, 42, 48, 50, 58) and (op != 58 or w & 3 == 0):
            reads.append((op, d - frame - 48))
    if not homes or all(op == 32 and off % 8 == 4 for op, off in reads):
        return {}
    if any(3 + off // 8 not in homes for op, off in reads):
        return {}
    groups, k = {}, None
    for r in range(3, 11):
        if r in homes and k is not None and r == prev + 1:
            groups[k] += 1
        elif r in homes:
            k = r
            groups[k] = 1
        prev = r if r in homes else -9
    return groups


def _branch_t(i, x):
    """The target index of a relative branch at i (bc or b without AA), else None."""
    if x >> 26 == 16 and not x & 2:
        return i + (s16(x & 0xFFFC) >> 2)
    if x >> 26 == 18 and not x & 3:                   # b (not bl)
        return i + (branch_target(0, x) >> 2)
    return None


def _rebuilt(words, code):
    """The words of code: (old index, word, branch target as an old index or
    None, whether it stands for that old index). Relative branches and calls
    keep their targets."""
    at = {}
    for k, (i, x, t, mine) in enumerate(code):
        if mine:
            at.setdefault(i, k)
    at[len(words)] = len(code)
    out = []
    for k, (i, x, t, mine) in enumerate(code):
        if t is not None and t in at:
            d = 4 * (at[t] - k)
            x = x & 0xFFFF0003 | d & 0xFFFC if x >> 26 == 16 else x & 0xFC000003 | d & 0x3FFFFFC
        elif x >> 26 == 18 and not x & 2:              # a call or a tail call: the same target from here
            x = x & 0xFC000003 | (branch_target(0, x) + 4 * (i - k)) & 0x3FFFFFC
        out.append(x)
    return tuple(out)


def _exit_kind(k, x):
    """(kind, condition) of a conditional way out at k: bc or bclr."""
    if x >> 26 == 16 and (x >> 21) & 0x14 in (0x04, 0x0C):
        return (x >> 16) & 0x1FF                       # condition, not the hint
    if x >> 26 == 19 and (x >> 1) & 0x3FF == 16 and (x >> 21) & 0x14 in (0x04, 0x0C):
        return (x >> 16) & 0x1FF
    return None


def _steps(run):
    """({register: step}) of the registers moved on by a constant once in
    run (addi rX,rX,k or a load or store with update), None if one moves
    twice."""
    out = {}
    for w in run:
        r = (w >> 16) & 31
        if w >> 26 == 14 and (w >> 21) & 31 == r or w >> 26 in (33, 35, 41, 43, 49, 51, 37, 39, 45):
            if r in out or r == 0:
                return None
            out[r] = s16(w & 0xFFFF)
    return out


def _unpeeled_tail(words):
    """unpeeled for the two layouts with a bdz: `mtctr n; test0; bdz X; H:
    step; test; bdnz H` (fn_00587a88) and `test0; mtctr n; L: step; bdz X;
    test; bc L`. {index: replacement code} for the first, None if neither."""
    new = {}
    for j, x in enumerate(words):
        if x >> 26 != 16 or (x >> 21) & 0x16 != 0x12:
            continue
        i = next((k for k in range(j - 1, max(-1, j - 24), -1) if words[k] & 0xFC1FFFFF == 0x7C0903A6), None)
        if i is None or any(words[k] >> 26 == 18 for k in range(i, j)):
            continue
        h = j + 1
        l = next((k for k in range(h, min(h + 60, len(words))) if words[k] >> 26 == 16 and _branch_t(k, words[k]) == h
                  and (words[k] >> 21) & 0x16 == 0x10), None)
        if l is not None:
            outs = [k for k in range(h, l) if _exit_kind(k, words[k]) is not None and not h <= (_branch_t(k, words[k]) or -1) <= l]
            firsts = [k for k in range(i, j) if _exit_kind(k, words[k]) is not None]
            steps = _steps(words[h:l])
            if not outs or steps is None or [_exit_kind(k, words[k]) for k in firsts] != [_exit_kind(k, words[k]) for k in outs]:
                continue
            for q in firsts:
                new[q] = [(q, NOP, None, True)]
            new[j] = [(j, 0x38000000 | r << 21 | r << 16 | -d & 0xFFFF, None, n == 0) for n, (r, d) in enumerate(steps.items())] or [(j, NOP, None, True)]
            continue
        # the step first: L: step; bdz X; test; bc L
        l = next((k for k in range(h, min(h + 60, len(words))) if words[k] >> 26 == 16 and (words[k] >> 21) & 0x14 in (4, 12)
                  and i < _branch_t(k, words[k]) <= j), None)
        if l is None:
            continue
        top = _branch_t(l, words[l])
        if any(_branch_t(k, words[k]) is not None or words[k] >> 26 == 19 for k in range(i, j)):
            continue
        q = next((k for k in range(i - 1, max(-1, i - 24), -1) if words[k] >> 26 == 16), None)
        steps = _steps(words[top:j])
        if q is None or not steps or (words[q] >> 16) & 0x1F != (words[l] >> 16) & 0x1F:
            continue
        early = {r for r in steps for n, y in enumerate(words[top:j]) if r in ((y >> 16) & 31, (y >> 11) & 31)
                 and not (y >> 26 == 14 and (y >> 21) & 31 == r) and not any(z >> 26 == 14 and (z >> 21) & 31 == r for z in words[top:top + n])}
        pre = [0x38000000 | r << 21 | r << 16 | -steps[r] & 0xFFFF for r in early]
        pre += [y for y in words[top:j] if not (y >> 26 == 14 and (y >> 21) & 31 == (y >> 16) & 31 and (y >> 16) & 31 not in early)]
        new[q] = [(q, NOP, None, True)]
        new[top] = [(top, w, None, False) for w in pre] + [(top, 0x48000000, h, False), (top, words[top], _branch_t(top, words[top]), True)]
    return new


def unpeeled(words):
    """words with the first test of a counted search put back into its loop.
    GCC takes the first pass out: test0; mtctr n; b M; H: test; M: step;
    bdnz H. Entering at H instead, with the step run backwards and forwards
    once (so that registers it derives are set), tests all n; the branch out
    of test0 is dropped (fn_0028121c, fn_00aaaee8). None if there is none."""
    if any(x >> 26 == 19 and (x >> 1) & 0x3FF == 528 and x != 0x4E800421 for x in words):
        return None
    new = _unpeeled_tail(words)
    for i, x in enumerate(words):
        if x & 0xFC1FFFFF != 0x7C0903A6:
            continue
        j = next((k for k in range(i + 1, min(i + 6, len(words))) if _branch_t(k, words[k]) is not None), None)
        if j is None or words[j] >> 26 != 18 or j in new:
            continue
        m, h = _branch_t(j, words[j]), j + 1
        l = next((k for k in range(m, min(m + 24, len(words))) if words[k] >> 26 in (16, 18, 19)), None) if m > h else None
        if l is None or words[l] >> 26 != 16 or (words[l] >> 21) & 0x16 != 0x10 or _branch_t(l, words[l]) != h:
            continue
        outs = [k for k in range(h, m) if _exit_kind(k, words[k]) is not None and not h <= (_branch_t(k, words[k]) or -1) <= l]
        if not outs:
            continue
        # the step backwards, then forwards
        steps = [w for w in words[m:l] if w >> 26 == 14 and (w >> 21) & 31 == (w >> 16) & 31]
        update = [w for w in words[h:m] if w >> 26 in (33, 35, 41, 43, 49, 51, 37, 39, 45)]
        if len({(w >> 16) & 31 for w in steps + update}) != len(steps + update):
            continue
        # (only for a register the step reads before it moves it on, or that
        # the body moves on itself)
        back, again = [], []
        for w in steps + update:
            r = (w >> 16) & 31
            early = w in update
            for y in words[m:l]:
                if y == w:
                    break
                early = early or r in ((y >> 16) & 31, (y >> 11) & 31)
            if early:
                back.append(0x38000000 | r << 21 | r << 16 | -s16(w & 0xFFFF) & 0xFFFF)
                again.append(w)
        again = back + [w for w in words[m:l] if w not in steps or w in again]
        # the copies of the tests: the last branches before the loop, same kind
        firsts, k = [], i
        for o in outs[::-1]:
            k = next((q for q in range(k - 1, max(-1, i - 40), -1) if q not in new and
                      _exit_kind(q, words[q]) is not None and _exit_kind(q, words[q]) & 0x183 == _exit_kind(o, words[o]) & 0x183), None)
            if k is None:
                break
            firsts.append(k)
        if len(firsts) != len(outs):
            continue
        new[j] = [(j, w, None, n == 0) for n, w in enumerate(again)]
        if not new[j]:
            new[j] = [(j, NOP, None, True)]
        for q in firsts:
            new[q] = [(q, NOP, None, True)]
    if not new:
        return None
    code = []
    for i, x in enumerate(words):
        code += new.get(i, [(i, x, _branch_t(i, x), True)])
    return _rebuilt(words, code)


def unpeeled_tests(words):
    """words with the first test of a loop, which GCC repeats before it
    (`test; bc X; H: step; test; bcn H; X:`), taken away: the loop is
    entered at its own test (fn_005b48b8: a list whose first element is
    looked at before the loop). None when there is no such loop."""
    new = {}
    for p in range(1, len(words) - 1):
        x = words[p]
        if x >> 26 != 16 or (x >> 21) & 0x14 not in (4, 12) or p in new:
            continue
        to, h = _branch_t(p, x), p + 1
        if to is None or to <= h:
            continue
        for _ in range(4):                             # through branches to branches
            if to < len(words) and words[to] >> 26 == 18 and not words[to] & 3 and 0 <= to + (branch_target(0, words[to]) >> 2) < len(words):
                to += branch_target(0, words[to]) >> 2
        best = None
        for q in range(h, min(len(words), h + 400)):
            y = words[q]
            if y >> 26 == 16 and _branch_t(q, y) == h and (y >> 16) & 0x1F == (x >> 16) & 0x1F \
                    and (y >> 21) & 0x1C == (x >> 21) & 0x1C ^ 8 and to > q:
                k = more = 0                           # more: steps the first copy leaves out
                got, steps = None, []
                while p - 1 - k >= 0 and q - 1 - k - more >= h and p - 1 - k not in new:
                    y = words[q - 1 - k - more]
                    if words[p - 1 - k] == y and y >> 26 not in (16, 18, 19):
                        k += 1
                        got = q, k, more, list(steps)
                    elif y >> 26 == 14 and (y >> 21) & 31 == (y >> 16) & 31 > 1:
                        steps.append(0x38000000 | y & 0x03FF0000 | -y & 0xFFFF)
                        more += 1
                    else:
                        break
                if got and (best is None or got[1] > best[1]):
                    best = got
        if best:
            q, k, more, steps = best
            for i in range(p - k, p + 1):
                new[i] = []
            new[p - k] = [(p - k, w, None, n == 0) for n, w in enumerate(steps)] + [(p - k, 0x48000000, q - k - more, not steps)]
            for i in range(p - k + 1, p + 1):
                new[i] = [(i, 0x48000000, q - k - more, True)] if any(_branch_t(z, w) == i for z, w in enumerate(words)) else []
    if not new:
        return None
    code = []
    for i, x in enumerate(words):
        code += new.get(i, [(i, x, _branch_t(i, x), True)])
    return _rebuilt(words, code)


def _sets_field(x, f):
    """Whether the word x may set condition field f."""
    op = x >> 26
    if op in (10, 11) or op == 63 and (x >> 1) & 0x3FF in (0, 32) or op == 31 and (x >> 1) & 0x3FF in (0, 32):
        return (x >> 23) & 7 == f
    return f == 0 and (op in (13, 28, 29) or op in (20, 21, 23, 30, 31) and x & 1) or op == 19 and (x >> 1) & 0x3FF not in (16, 528, 150) \
        or f == 6 and op == 4 or op == 18 and x & 1


def alloca_frame(words):
    """The words of a function that calls alloca (`stdux r0,r1,rN` moves the
    stack pointer, r31 keeps the frame), as of one with a plain frame: r31's
    accesses from r1, the epilogue's back chain gone, the size's rounding
    undone, and the address of the memory as the pseudo word 1 << 26 |
    rT << 21 | rSize << 16 | offset, which step turns into __builtin_alloca.
    None when the function has none or the shape is another."""
    n = len(words)
    at = [i for i, w in enumerate(words) if w >> 26 == 31 and (w >> 1) & 0x3FF == 181 and (w >> 16) & 31 == 1]
    top = next((i for i, w in enumerate(words[:3]) if w >> 16 == 0xF821 and w & 3 == 1), None)
    if not at or top is None:
        return None
    size = -s16(words[top] & 0xFFFC)
    out, extra = list(words), {}
    fp = {(w >> 16) & 31 for w in words[:40] if w >> 26 == 31 and (w >> 1) & 0x3FF == 444 and (w >> 21) & 31 == 1 and (w >> 11) & 31 == 1}
    fp = {r for r in fp if r >= 14}

    def back(i, r):
        """The index of the word above i that sets r, on the only way here."""
        k = i
        for _ in range(80):
            if k and words[k - 1] >> 26 in (18, 19) and not words[k - 1] & 1 and (words[k - 1] >> 26 == 18 or words[k - 1] == BLR):
                ways = [j for j, w in enumerate(words) if w >> 26 in (16, 18) and _branch_t(j, w) == k]
                if len(ways) != 1 or ways[0] > k:
                    return None
                k = ways[0] + 1
            k -= 1
            if k < 0:
                return None
            w = words[k]
            if w >> 26 in (16, 18, 19):
                continue
            if w >> 26 in (14, 15, 32, 33, 34, 35, 40, 41, 58) and (w >> 21) & 31 == r:
                return k
            if w >> 26 in (20, 21, 24, 28, 30) and (w >> 16) & 31 == r:
                return k
            if w >> 26 == 31 and ((w >> 21) & 31 == r and (w >> 1) & 0x1FF in (104, 266, 40, 235) or (w >> 16) & 31 == r and (w >> 1) & 0x3FF in (444, 28, 24)):
                return k
        return None

    def moved(dst, src):
        return NOP if dst == src else 0x7C000378 | src << 21 | dst << 16 | src << 11
    for i in at:
        rb = (words[i] >> 11) & 31
        a = back(i, rb)
        if a is None or words[a] >> 26 != 31 or (words[a] >> 1) & 0x3FF != 104:
            return None
        r1 = (words[a] >> 16) & 31
        b = back(a, r1)
        if b is None or words[b] >> 26 != 30:
            return None
        r2 = (words[b] >> 21) & 31
        c = back(b, r2)
        if c is None:
            return None
        if words[c] >> 26 == 30:
            r3 = (words[c] >> 21) & 31
            d = back(c, r3)
        else:                                          # one rounding: rldicr rN,rN,0,59
            r3, d = r2, c
            c = None
        if d is None or words[d] >> 26 != 14 or words[d] & 0xFFFF != 30 and words[d] & 0xFFFF != 15:
            return None
        base = (words[d] >> 16) & 31
        out[d] = moved((words[d] >> 21) & 31, base) if base else 0x38000000 | words[d] & 0x03E00000
        if c is not None:
            out[c] = moved(r2, r3)
        out[b], out[a], out[i] = moved(r1, r2), moved(rb, r1), NOP
        chain = back(i, (words[i] >> 21) & 31)
        if chain is not None and words[chain] >> 26 == 58:
            out[chain] = NOP
        e = next((k for k in range(i + 1, min(n, i + 60)) if words[k] >> 26 == 14 and (words[k] >> 16) & 31 == 1), None)
        if e is None or any((w >> 21) & 31 == rb and w >> 26 in (14, 15, 32, 34, 58) for w in words[i + 1:e]):
            return None
        off = s16(words[e] & 0xFFFF) - LOCALS
        if not 0 <= off < 1024:
            return None
        out[e] = 1 << 26 | (words[e] >> 21 & 31) << 21 | rb << 16 | off
        extra[e] = True
    for i, w in enumerate(words):
        op, ra = w >> 26, (w >> 16) & 31
        if out[i] != w:
            continue
        if ra in fp and op == 31 and (w >> 1) & 0x3FF == 444 and (w >> 21) & 31 == 1:
            out[i] = NOP
        elif ra in fp and (op == 14 or 32 <= op <= 55 or op in (58, 62)):
            out[i] = w & ~(31 << 16) | 1 << 16
        elif op == 58 and ra == 1 and w & 0xFFFF == 0 and any(x >> 26 == 31 and (x >> 1) & 0x3FF == 444 and (x >> 16) & 31 == 1
                                                             for x in words[i:i + 32]):
            r = (w >> 21) & 31                         # the way out: ld r11,0(r1); ..; mr r1,r11
            out[i] = NOP
            for k in range(i + 1, min(n, i + 40)):
                x = words[k]
                if x >> 26 == 31 and (x >> 1) & 0x3FF == 444 and (x >> 16) & 31 == 1:
                    out[k] = 0x38210000 | size & 0xFFFF
                    break
                if (x >> 16) & 31 == r and (32 <= x >> 26 <= 55 or x >> 26 == 58):
                    low = x & 3 if x >> 26 == 58 else 0
                    out[k] = x & 0xFFE00000 | 1 << 16 | (s16(x & 0xFFFF) - low + size) & 0xFFFF | low
    return tuple(out)


def split_tests(words):
    """words with a test that several paths share, each with its own compare
    (`cmpwi cr7,r4,2; ble cr6,L; cmpwi cr7,r4,782; ..; L: beq cr7,X`), given
    to every path: GCC merges the equal branches of a switch's tree
    (fn_002f26e0). None if there is none."""
    n = len(words)
    into = {}
    for i, x in enumerate(words):
        t = _branch_t(i, x) if x >> 26 in (16, 18) and not (x >> 26 == 18 and x & 1) else None
        if t is not None and 0 <= t < n:
            into.setdefault(t, []).append(i)
    new = {}
    for j, x in enumerate(words):
        if x >> 26 != 16 or (x >> 21) & 0x14 not in (4, 12) or j + 1 >= n:
            continue
        f, b = (x >> 18) & 7, j
        while b not in into and b > 0 and j - b < 3 and not _sets_field(words[b - 1], f) and words[b - 1] >> 26 not in (16, 18, 19):
            b -= 1
        if b not in into or any(_sets_field(w, f) for w in words[b:j]):
            continue
        copy = [(k, words[k], None, False) for k in range(b, j)] + [(j, x & 0xFFFF0003, _branch_t(j, x), False), (j, 0x48000000, j + 1, False)]
        for i in into[b]:
            y = words[i]
            if i >= b or i in new or y >> 26 == 16 and (y >> 21) & 0x14 not in (4, 12):
                continue
            new[i] = ([(i, y ^ (8 << 21), i + 1, True)] if y >> 26 == 16 else [])
            new[i] += [(k, w, t, m or not new[i] and q == 0) for q, (k, w, t, m) in enumerate(copy)]
            if y >> 26 != 16:
                new[i] = [(i, *new[i][0][1:3], True)] + [(k, w, t, False) for k, w, t, m in new[i][1:]]
    if not new:
        return None
    code = []
    for i, x in enumerate(words):
        code += new.get(i, [(i, x, _branch_t(i, x) if x >> 26 in (16, 18) else None, True)])
    return _rebuilt(words, code)


def register_counters(words):
    """words with a loop counted in CTR counted in a free register instead:
    mtctr rX -> mr rF,rX; bdnz H -> addi rF,rF,-1; cmpwi cr5,rF,0; bne cr5,H
    (bdz likewise). For the loops the counted forms can't express: a search
    whose first test was peeled off and that is entered at its step
    (fn_0028121c). None if there is none, or no free register."""
    if any(x >> 26 == 19 and (x >> 1) & 0x3FF == 528 for x in words):
        return None                                    # bctr/bctrl: CTR is an address, or tables
    count = [i for i, x in enumerate(words) if x >> 26 == 16 and (x >> 21) & 0x16 in (0x10, 0x12)]
    sets = [i for i, x in enumerate(words) if x & 0xFC1FFFFF == 0x7C0903A6]
    if not count or not sets:
        return None
    used = {f for x in words for f in ((x >> 21) & 31, (x >> 16) & 31, (x >> 11) & 31)}
    free = [r for r in (12, 11, 10, 9, 8, 7, 6, 5, *range(30, 13, -1)) if r not in used]
    if not free or any(x >> 26 in (10, 11) and (x >> 23) & 7 == 5 for x in words):
        return None
    r, code, at = free[0], [], {}
    for i, x in enumerate(words):
        at[i] = len(code)
        if i in sets:
            code.append((i, 0x7C000378 | ((x >> 21) & 31) << 21 | r << 16 | ((x >> 21) & 31) << 11, None))
        elif i in count:
            code += [(i, 0x38000000 | r << 21 | r << 16 | 0xFFFF, None), (i, 0x2C000000 | 5 << 23 | r << 16, None)]
            zero = (x >> 21) & 0x16 == 0x12
            code.append((i, 0x40000000 | (12 if zero else 4) << 21 | 22 << 16, _branch_t(i, x)))
        else:
            code.append((i, x, _branch_t(i, x)))
    at[len(words)] = len(code)
    out = []
    for k, (i, x, t) in enumerate(code):
        if t is not None and t in at:
            d = 4 * (at[t] - k)
            x = x & 0xFFFF0003 | d & 0xFFFC if x >> 26 == 16 else x & 0xFC000003 | d & 0x3FFFFFC
        elif x >> 26 == 18 and not x & 2:              # a call or a tail call: the same target from here
            x = x & 0xFC000003 | (branch_target(0, x) + 4 * (i - k)) & 0x3FFFFFC
        out.append(x)
    return tuple(out)


def _falls_through(x):
    if x >> 26 == 18:
        return bool(x & 1)                             # bl returns; b does not
    if x >> 26 == 16:
        return (x >> 21) & 0x14 != 0x14
    if x >> 26 == 19 and (x >> 1) & 0x3FF in (16, 528):   # bclr / bcctr
        return (x >> 21) & 0x14 != 0x14
    return True


def _dead_at(words, reg, x):
    """Whether register reg is written before it is read on the straight
    path from index x (conservative: anything unclear is a read)."""
    for k in range(x, min(x + 12, len(words))):
        w = words[k]
        op, rt, ra, rb = w >> 26, (w >> 21) & 31, (w >> 16) & 31, (w >> 11) & 31
        if op in (14, 15, 32, 34, 40, 42) and rt == reg and ra != reg:
            return True                              # addi/addis/lwz/lbz/lhz/lha into reg
        if w == 0x4E800020:
            return reg != 3
        if op in (16, 18, 19):
            return False
        if reg in (rt, ra, rb):
            return False
    return False


def _bdz_latches(words):
    """bdz X; S; b H (a loop latch, S a few addi on registers dead at X)
    becomes S; bdnz H; b X: the counted loop's usual bdnz latch. Returns the
    layout ([index or synthetic item]) and {old bdz index: its new target}."""
    order, alias = list(range(len(words))), {}
    targets = {}
    for j, y in enumerate(words):
        t = _branch_t(j, y)
        if t is not None:
            targets.setdefault(t, []).append(j)
    for i, x in enumerate(words):
        if not (x >> 26 == 16 and (x >> 21) & 0x16 == 0x12 and not x & 3):
            continue                                 # bdz (no condition)
        X = _branch_t(i, x)
        k = i + 1
        while k < len(words) and words[k] >> 26 in (14, 15) and k - i <= 3:
            k += 1
        if k >= len(words) or words[k] >> 26 != 18 or words[k] & 3:
            continue
        H = _branch_t(k, words[k])
        if H > i or any(m in targets for m in range(i + 1, k + 1)):
            continue
        if not all(_dead_at(words, (words[m] >> 21) & 31, X) for m in range(i + 1, k)):
            continue
        p = order.index(i)
        order[p:p + (k - i) + 1] = list(range(i + 1, k)) + [('flip', i, H), ('b', X)]
        if k > i + 1:
            alias[i] = i + 1
    return order, alias


SEARCH_LOOP = False                 # lifting words search_loops rewrote


_UPDATE_OPS = {33, 35, 41, 43, 49, 51, 37, 39, 45, 53, 55}    # lwzu lbzu lhzu lhau lfsu lfdu stwu stbu sthu stfsu stfdu


def _is_update(x):
    return x >> 26 in _UPDATE_OPS or (x >> 26 in (58, 62) and x & 3 == 1)


def _disp(x):
    return s16(x & 0xFFFC) if x >> 26 in (58, 62) else s16(x & 0xFFFF)


def _mentions(x):
    """Registers an instruction may read or write (conservative)."""
    op, rt, ra, rb = x >> 26, (x >> 21) & 31, (x >> 16) & 31, (x >> 11) & 31
    if op == 31 and (x >> 1) & 0x3FF in (467, 339):  # mtspr / mfspr: one GPR
        return {rt}
    if op in (14, 15, 24, 25, 26, 27, 28, 29, 30, 21, 20) or 32 <= op <= 55 or op in (58, 62):
        return {rt, ra}
    return {rt, ra, rb}


def _writes(x):
    op, rt, ra = x >> 26, (x >> 21) & 31, (x >> 16) & 31
    if op in (10, 11) or (op == 31 and (x >> 1) & 0x3FF in (0, 32)):
        return {'cr'}
    if op == 31 and (x >> 1) & 0x3FF == 467:
        return {'ctr'}
    out = set()
    if _is_update(x) or op == 14 and False:
        out.add(ra)
    if op in (24, 25, 26, 27, 28, 29, 30, 21, 20) or op == 31 and (x >> 1) & 0x3FF not in (151, 215, 407, 150, 183, 662, 918):
        out.add(ra if op != 31 or (x >> 1) & 0x3FF in (26, 28, 60, 124, 284, 316, 412, 444, 476, 24, 536, 792, 824, 954, 922, 986, 27, 539, 794, 58) else rt)
    elif not (37 <= op <= 55 and op not in (40, 41, 42, 43, 48, 49, 50, 51)) and op not in (62,):
        out.add(rt)
    return out


def _reads(x):
    """Registers an instruction reads (conservative: unknown forms read
    every register they name)."""
    op, rt, ra, rb = x >> 26, (x >> 21) & 31, (x >> 16) & 31, (x >> 11) & 31
    base = {ra} if ra else set()
    if op in (14, 15, 32, 33, 34, 35, 40, 41, 42, 43, 48, 49, 50, 51, 58, 10, 11, 7, 8, 12, 13):
        return {ra} if op in (33, 35, 41, 43, 49, 51) or op not in (14, 15, 32, 34, 40, 42, 48, 50, 58) else base
    if op in (36, 37, 38, 39, 44, 45, 62):
        return {rt} | base
    if op in (52, 53, 54, 55):
        return base
    if op in (24, 25, 26, 27, 28, 29, 21):
        return {rt}
    if op in (20, 30):
        return {rt, ra}
    if op == 31:
        xo = (x >> 1) & 0x3FF
        if xo in (266, 40, 235, 10, 8, 138, 136, 491, 459):
            return {ra, rb}
        if xo == 104:
            return {ra}
        if xo in (444, 28, 60, 316, 24, 536, 792, 412, 124, 27, 539, 794):
            return {rt, rb}
        if xo in (824, 954, 922, 986, 26, 58, 413):
            return {rt}
        if xo == 467:
            return {rt}
    return {rt, ra, rb}


def _dead_from(words, reg, x, depth=3, steps=40):
    """Whether reg is written before it is read on every path from x,
    following branches (conservative: anything unclear is a read)."""
    k = x
    seen = set()                                     # registers written on the way
    while 0 <= k < len(words) and steps > 0:
        steps -= 1
        w = words[k]
        op = w >> 26
        if w == 0x4E800020:
            return reg != 3
        if op == 18 and w & 3 == 1:                  # bl: reads the arguments set before it,
            args = [r for r in range(3, 11) if r in seen]      # clobbers r0 and r3-r12
            if not args or reg in range(3, max(args) + 1):
                return False
            if reg == 0 or 3 <= reg <= 12:
                return True
            k += 1
            continue
        if op == 18 and not w & 3:
            k = _branch_t(k, w)
            continue
        if op == 16 and not w & 3:
            if depth == 0 or not _dead_from(words, reg, _branch_t(k, w), depth - 1, steps):
                return False
            k += 1
            continue
        if op in (17, 18, 19):
            return False
        if reg in _reads(w):
            return False
        wr = _writes(w)
        if reg in wr:
            return True
        seen |= {r for r in wr if isinstance(r, int)}
        k += 1
    return False


def search_loops(words):
    """GCC's layout of a counted search loop (for (i = 0; i < n; i++, p++)
    if (p->k == key) ...; fn_002389a0): the first element's test before the
    loop, then H: bdz X; T; bc H, T the test of the next element. Rewritten
    as the plain counted loop H': T; bc! F; bdnz H'; b X, the test before
    the loop removed (its update-form loads become addi, so the pointer
    starts one step back). None if there is no such loop."""
    if any(x >> 26 == 19 and (x >> 1) & 0x3FF == 528 and x != 0x4E800421 for x in words):
        return None
    n = len(words)
    targets = {}
    for j, y in enumerate(words):
        t = _branch_t(j, y)
        if t is not None:
            targets.setdefault(t, []).append(j)
    for L, x in enumerate(words):
        if x >> 26 != 16 or x & 3 or (x >> 21) & 0x14 != 0x04:
            continue                                 # the latch: a plain conditional branch back
        H0 = _branch_t(L, x)
        if H0 is None or H0 >= L or H0 < 2 or targets.get(H0) != [L]:
            continue
        bz = [k for k in range(H0, L) if words[k] >> 26 == 16 and not words[k] & 3
              and (words[k] >> 21) & 0x16 == 0x12]
        if len(bz) != 1:
            continue
        H = bz[0]                                    # S = [H0, H): steps before the bdz
        z = words[H]
        X, F = _branch_t(H, z), L + 1
        if X is None or H0 <= X <= L or F >= n:
            continue
        S = list(range(H0, H))
        T = list(range(H + 1, L))
        if not T or any(words[k] >> 26 in (16, 17, 18, 19) or k in targets for k in S + T if k != H0):
            continue
        if any(not isinstance(r, int) or not _dead_from(words, r, X) for k in S for r in _writes(words[k])):
            continue                                 # S runs once more before X in the new loop
        if S and any(_is_update(words[k]) for k in T):
            continue
        y = words[H0 - 1]
        Fp = _branch_t(H0 - 1, y)
        if y >> 26 != 16 or y & 3 or Fp is None or not F <= Fp <= F + 3 or (y >> 16) & 31 != (x >> 16) & 31 \
                or ((y >> 21) & 0x1C) ^ ((x >> 21) & 0x1C) != 0x08 or H0 - 1 in targets:
            continue                                 # before it: the same test, branching to F
        p0 = H0 - 2
        while p0 >= 0 and words[p0] >> 26 not in (16, 17, 18, 19) and p0 + 1 not in targets:
            p0 -= 1
        p0 += 1                                      # the pre-block: [p0, H - 1)
        P = list(range(p0, H0 - 1))
        # The test before the loop may skip the first instructions at F
        # when the pre-block computed the same already (add r8,r31,r10;
        # fn_0001e5ec): then reaching F from the first test is the same.
        ok = True
        for k in range(F, Fp):
            q = next((q for q in reversed(P) if words[q] == words[k]), None)
            regs = {r for r in _reads(words[k]) | _writes(words[k]) if isinstance(r, int)}
            if q is None or words[k] >> 26 in (16, 17, 18, 19) or any(
                    regs & {r for r in _writes(words[u]) if isinstance(r, int)} for u in P if u > q):
                ok = False
        if not ok:
            continue
        match, j = {}, 0
        for t in T:
            w = words[t]
            while j < len(P):
                v = words[P[j]]
                if v == w:
                    match[P[j]] = None
                    break
                if v >> 26 == w >> 26 and (v >> 16) & 0x3FF == (w >> 16) & 0x3FF and (
                        _is_update(w) or w >> 26 == 14 and (w >> 21) & 31 == (w >> 16) & 31):
                    if (w >> 26 in (58, 62)) == (w >> 26 in (58, 62)) and _is_update(v) == _is_update(w):
                        match[P[j]] = _disp(v) - _disp(w)
                        break
                j += 1
            else:
                break
            j += 1
        if len(match) != len(T):
            continue
        # A removed instruction m runs again as the loop's first T, after
        # every kept instruction: one after m must not read what m wrote
        # or write what m reads or writes.
        ok = True
        for m in match:
            wm = _writes(words[m]) | ({(words[m] >> 16) & 31} if _is_update(words[m]) else set())
            rm = _reads(words[m])
            for u in P:
                if u > m and u not in match and (_reads(words[u]) & wm or _writes(words[u]) & (rm | wm)):
                    ok = False
        if not ok:
            continue
        # Update-form loads in T whose register nothing else in T reads
        # before them and the exits do not read: a plain load at 0 and the
        # step after the exit test (p->k == key; p++), as GCC was given them.
        late = {}
        for t in T:
            w = words[t]
            if not _is_update(w) or w >> 26 in (58, 62):
                continue
            R = (w >> 16) & 31
            if any(R in _mentions(words[u]) or R in _writes(words[u]) for u in T if u != t) \
                    or R in late or not _dead_at(words, R, X):
                continue
            late[R] = (t, _disp(w))
        late_t = {t: R for R, (t, _) in late.items()}
        # Lay out the new words.
        items = []
        for k in range(n):
            if k in late_t:
                w = words[k]
                items.append(('w', ((w >> 26) - 1) << 26 | (w & 0x03FF0000), k))   # lwzu rT,d(rA) -> lwz rT,0(rA)
                continue
            if k in match and k < H0 - 1 and (words[k] >> 16) & 31 in late and _is_update(words[k]):
                ra = (words[k] >> 16) & 31
                d = _disp(words[k])
                items.append(('w', 0x38000000 | ra << 21 | ra << 16 | (d & 0xFFFF)))   # the first element
                continue
            if k in match:
                d = match[k]
                if d:
                    ra = (words[k] >> 16) & 31
                    if not -0x8000 <= d < 0x8000:
                        ok = False
                    items.append(('w', 0x38000000 | ra << 21 | ra << 16 | (d & 0xFFFF)))
                continue
            if k in (H0 - 1, H) or k in S:
                continue
            if k == L:
                items.append(('bc', (x & ~0x00200001 & ~(31 << 21)) | ((((x >> 21) & 31) ^ 0x08) & ~1) << 21, F))
                for R, (_, d) in sorted(late.items()):
                    items.append(('w', 0x38000000 | R << 21 | R << 16 | (d & 0xFFFF)))
                for k2 in S:
                    items.append(('w', words[k2]))
                items.append(('bdnz', H + 1))
                items.append(('b', X))
                continue
            items.append(('o', k))
        if not ok:
            continue
        pos = {}
        for q, it in enumerate(items):
            if it[0] == 'o' or it[0] == 'w' and len(it) > 2:
                pos[it[-1] if it[0] == 'w' else it[1]] = q
        out = []
        for q, it in enumerate(items):
            if it[0] == 'w':
                out.append(it[1])
                continue
            if it[0] in ('bc', 'bdnz', 'b'):
                t = it[-1]
                if t not in pos:
                    return None
                d = (pos[t] - q) * 4
                if it[0] == 'b':
                    out.append(0x48000000 | (d & 0x03FFFFFC))
                    continue
                if not -0x8000 <= d < 0x8000:
                    return None
                base = it[1] if it[0] == 'bc' else 0x42000000
                out.append((base & ~0xFFFC) | (d & 0xFFFC))
                continue
            k = it[1]
            v = words[k]
            t = _branch_t(k, v)
            if t is not None:
                if t not in pos:
                    return None
                d = (pos[t] - q) * 4
                if v >> 26 == 16:
                    if not -0x8000 <= d < 0x8000:
                        return None
                    v = (v & ~0xFFFC) | (d & 0xFFFC)
                else:
                    v = (v & ~0x03FFFFFC) | (d & 0x03FFFFFC)
            elif v >> 26 == 18 and v & 1 and not v & 2:   # bl: same absolute target
                d = branch_target(0, v) + (k - q) * 4
                v = (v & ~0x03FFFFFC) | (d & 0x03FFFFFC)
            out.append(v)
        rest = search_loops(out)                     # more such loops
        out = rest if rest is not None else out
        return tuple(out) if isinstance(words, tuple) else out
    return None


def rotated_loops(words):
    """The words with each loop that is entered by a jump into its body
    (GCC's layout of a search loop: the step and test first, the body
    after, entered past the test) rotated so the body comes first and the
    step and test follow it: the jump becomes the way in at the header.
    Branches are retargeted, fall-throughs that no longer hold get a b,
    and calls keep their absolute targets. None if nothing was rotated."""
    if any(x >> 26 == 19 and (x >> 1) & 0x3FF == 528 and x != 0x4E800421 for x in words):
        return None                                  # switch tables: absolute addresses
    order, alias = _bdz_latches(words)
    glue = {order[k] for k in range(len(order) - 1) if isinstance(order[k], int) and isinstance(order[k + 1], tuple)}
    changed = bool(alias) or any(isinstance(o, tuple) for o in order)
    for _ in range(4):
        pos = {o: k for k, o in enumerate(order) if isinstance(o, int)}
        found = None
        for k, o in enumerate(order):
            if not isinstance(o, int):
                continue
            t = _branch_t(o, words[o])
            if t is None or t > o or t not in pos:
                continue
            h, l = pos[t], k                         # a back edge in the current layout
            ins = set()
            for j in range(h):
                oj = order[j]
                tj = _branch_t(oj, words[oj]) if isinstance(oj, int) else (oj[-1] if oj else None)
                if tj is not None and tj in pos and h < pos[tj] <= l:
                    ins.add(pos[tj])
            if len(ins) == 1:
                found = (h, l, ins.pop())
                break
        if not found:
            break
        h, l, e = found
        order = order[:h] + order[e:l + 1] + order[h:e] + order[l + 1:]
        changed = True
        # Fall-throughs: insert b where the next instruction changed.
        fixed = []
        for k, o in enumerate(order):
            fixed.append(o)
            src = o if isinstance(o, int) else None
            if src is None or not _falls_through(words[src]):
                continue
            nxt = order[k + 1] if k + 1 < len(order) else None
            if src in glue and isinstance(nxt, tuple) and nxt[0] == 'flip':
                continue                                 # S; bdnz from _bdz_latches
            if nxt != src + 1 and nxt != alias.get(src + 1) and src + 1 < len(words):
                fixed.append(('b', alias.get(src + 1, src + 1)))
        order = fixed
    if not changed:
        return None
    # Latches now followed by their own target: invert them to branch to the
    # old fall-through and drop the b after them.
    pos = {o: k for k, o in enumerate(order) if isinstance(o, int)}
    out_order = []
    k = 0
    flip = set()
    while k < len(order):
        o = order[k]
        out_order.append(o)
        if isinstance(o, int) and words[o] >> 26 == 16 and k + 1 < len(order) and \
                isinstance(order[k + 1], tuple) and k + 2 < len(order) and \
                order[k + 2] == _branch_t(o, words[o]) and (words[o] >> 21) & 0x14 in (0x04, 0x10):
            flip.add(o)                              # bc T; b F; T:  ->  bc! F; T:
            out_order[-1] = ('flip', o, order[k + 1][1])
            k += 2
            continue
        if isinstance(o, int) and words[o] >> 26 == 16 and k + 1 < len(order) and \
                isinstance(order[k + 1], tuple) and order[k + 1][0] == 'b' and \
                order.index(order[k + 1][1]) < k and (words[o] >> 21) & 0x14 in (0x04, 0x10):
            # bc X; b H (H the loop head, a back edge)  ->  bc! H; b X: the
            # loop keeps a conditional latch, as the lifter's loops need.
            out_order[-1] = ('flip', o, order[k + 1][1])
            out_order.append(('b', _branch_t(o, words[o])))
            k += 2
            continue
        k += 1
    order = out_order
    pos = {}
    for k, o in enumerate(order):
        if isinstance(o, int):
            pos[o] = k
        elif o[0] == 'flip':
            pos[o[1]] = k
    for i, j in alias.items():                       # a moved bdz: branches to it reach the step
        if j in pos:
            pos[i] = pos[j]
    while order and isinstance(order[-1], tuple) and order[-1][0] == 'b' and order[-1][1] >= len(words):
        order.pop()
    out = []
    for k, o in enumerate(order):
        if isinstance(o, tuple) and o[0] == 'b':
            out.append(0x48000000 | ((pos[o[1]] - k) * 4) & 0x03FFFFFC)
            continue
        if isinstance(o, tuple):                      # flipped conditional branch
            _, src, target = o
            x = words[src] & ~0x00200001              # drop the hint bit (y) and LK
            bo = (x >> 21) & 31
            bo ^= 0x08 if bo & 0x14 == 0x04 else 0x02  # branch on the other condition / ctr == 0
            x = (x & ~(31 << 21)) | (bo << 21)
            d = (pos[target] - k) * 4
            if not -0x8000 <= d < 0x8000:
                return None
            out.append((x & ~0xFFFC) | (d & 0xFFFC))
            continue
        x = words[o]
        t = _branch_t(o, x)
        if t is not None:
            if t not in pos:
                return None
            d = (pos[t] - k) * 4
            if x >> 26 == 16:
                if not -0x8000 <= d < 0x8000:
                    return None
                x = (x & ~0xFFFC) | (d & 0xFFFC)
            else:
                x = (x & ~0x03FFFFFC) | (d & 0x03FFFFFC)
        elif x >> 26 == 18 and x & 1 and not x & 2:   # bl: same absolute target
            d = branch_target(0, x) + (o - k) * 4
            x = (x & ~0x03FFFFFC) | (d & 0x03FFFFFC)
        out.append(x)
    return tuple(out) if isinstance(words, tuple) else out


def _lift_v(address, words, arity):
    """Lift; when word 0 of an object that is not a parameter was taken
    for a vtable but is used as data, again without that guess."""
    global NO_VPTR_GUESS
    why = WHY
    probe = Counter()
    globals()['WHY'] = probe
    try:
        r = _lift(address, words, arity)
    finally:
        globals()['WHY'] = why
    if r is None and any(k.startswith('vtable internals') for k in probe):
        NO_VPTR_GUESS = True
        try:
            r = _lift(address, words, arity)
        finally:
            NO_VPTR_GUESS = False
    elif why is not None:
        why.update(probe)
    return r


def _lift(address, words, arity):
    words = mftb_blocks(words)
    try:
        first = Lifter(address, words, arity).run()
        preset = {k: v.ctype for k, v in first.args.items()}
        typed = Lifter(address, words, arity, preset, poly=first.polymorphic).run()
        layouts = {}
        paths = set(typed.access) | set(typed.addressed)
        for path, fields in sorted(((p_, typed.access.get(p_, set())) for p_ in paths),
                                   key=lambda kv: (len(kv[0]), str(kv[0]))):
            if len(path) > 1 and path[0] not in ('g', 't') or len(path) > 2:
                parent = path[:-1]
                if layouts.get(parent, {}).get(path[-1]) != 'u32':
                    continue                      # loaded from something without a struct
            by_offset = {}
            if path == ('l',):
                # A local slot used with several types is a union of them.
                types = defaultdict(set)
                for off, ctype in fields:
                    types[off].add(ctype)
                by_offset = {off: ts.pop() if len(ts) == 1 else ('union', tuple(sorted(ts)))
                             for off, ts in types.items()}
                fields = ()
            for off, ctype in fields:
                if by_offset.get(off, ctype) != ctype:
                    break
                by_offset[off] = ctype
            else:
                # Offsets whose address is taken get a byte member where nothing overlaps.
                for off in sorted(typed.addressed.get(path, ())):
                    if off not in by_offset and all(not o <= off < o + tsize(t) for o, t in by_offset.items()):
                        by_offset[off] = 'u8'
                if by_offset and struct_decl('x', by_offset) is not None:
                    layouts[path] = by_offset
        second = Lifter(address, words, arity, preset, layouts, poly=first.polymorphic).run()
        if not second.stmts and not second.args:
            return None
        global LAST
        LAST = second                          # for tools that need more than the source
        r = second.render()
        r = (r[0], NARROW_ADDR.sub(r'(\1)(u32)(', r[1]), r[2])
        for name in set(re.findall(r'\((?:u8|u16)\)\(?(\w+)\b', r[1])):         # a pointer's low half
            if re.search(rf'\*\)? ?{name}(?=[,);])', r[1].split('=', 1)[0]) or \
                    re.search(rf'^ +\w+\* {name};', r[1], re.M):
                r = (r[0], re.sub(rf'\((u8|u16)\)(?:\({name}\)|{name}\b)', rf'(\1)(u32)({name})', r[1]), r[2])
        code = r[1].replace('(short)((char*)', '(short)(u32)((char*)')
        for name in set(re.findall(r'\(char\*\)(v\d+) \+ -?\d', code)):   # a counter, taken for a pointer
            if re.search(rf'^ +(?:int|u32) {name};', code, re.M) and re.search(rf'\b{name} = \((?:int|u32)\)\(-?\d+\);', code):
                code = re.sub(rf'\(char\*\){name} \+ (?=-?\d)', f'{name} + ', code)
        if VEC_LIB:
            code = vmath.tidy_vectors(code, VEC_LIB == 1)
        if VMATH.search(code):
            r = (['#include "wkc2_vmath.h"'] + list(r[0]), code, r[2])
        elif PPU.search(code):
            r = (['#include "wkc2_ppu.h"'] + list(r[0]), code, r[2])
        else:
            r = (r[0], code, r[2])
        left = SCRATCH.search(r[1])
        if left:
            raise Fail(f'{left.group(1)} used as a value')
        return thunk_types(words, timer_blocks(r))
    except RecursionError:
        return None
    except Fail as e:
        if WHY is not None:
            WHY[re.sub(r'\d+', 'N', str(e))] += 1
        return None


TOC_WORDS = None    # (function, TOC offset, size) -> bytes at the address the TOC slot holds; set by arity_finder


def vector_slots(address, words):
    """GCC moves one element between a vector and a float register through a
    16-byte stack slot: stvewx + lfsx (vec_extract), stfs + lvewx (vec_splats,
    or vec_insert with a vperm mask from the TOC). {word index: ('ext', store
    index, element) | ('in', store index) | ('store',) | ('insert', element) |
    ('address',)}; an ('address',) word only computes such a slot's address."""
    if not any(w >> 26 == 31 and (w >> 1) & 0x3FF in (71, 199) for w in words):
        return {}
    reg = {1: ('sp', 0, None)}           # register -> (kind, value, defining word)
    vec, stores, out = {}, {}, {}
    plain, defs = set(), {}              # definers used by other instructions; definer -> its own source definer
    for i, w in enumerate(words):
        op, rt, ra, rb, xo = w >> 26, (w >> 21) & 31, (w >> 16) & 31, (w >> 11) & 31, (w >> 1) & 0x3FF
        d = s16(w & 0xFFFF)
        at, used = None, []
        if op == 31 and xo in (71, 199, 535, 663, 103, 231, 599):
            a = reg.get(ra) if ra else ('c', 0, None)
            b = reg.get(rb)
            if a and b and {a[0], b[0]} == {'sp', 'c'}:
                at, used = a[1] + b[1], [a[2], b[2]]
        elif op in (48, 52) and reg.get(ra, ('',))[0] == 'sp':
            at, used = reg[ra][1] + d, [reg[ra][2]]
        hit = None
        if at is not None:
            if op == 31 and xo == 199 and at % 4 == 0:
                stores[at] = (i, 'ext')
                hit = ()
            elif op == 52 or op == 31 and xo == 663:
                stores[at] = (i, 'in')
                hit = ()
            elif (op == 48 or op == 31 and xo == 535) and stores.get(at, (0, ''))[1] == 'ext':
                hit = ('ext', stores[at][0], at % 16 // 4)
            elif op == 31 and xo == 71 and at % 16 == 0 and stores.get(at, (0, ''))[1] == 'in':
                hit = ('in', stores[at][0])
                vec[rt] = ('element', i)
        if hit:
            out[i] = hit
            out[stores[at][0]] = ('store',)
        if hit is not None:
            defs[i] = [u for u in used if u is not None]
        if op == 31 and xo == 103:                       # lvx: a permute mask?
            m = reg.get(rb) if ra == 0 else None
            vec[rt] = ('mask', m[1]) if m and m[0] == 'toc' else None
        elif op == 4:
            va, vb, vc = ra, rb, (w >> 6) & 31
            if w & 0x3F == 43 and va != vb and (vec.get(vb) or ('',))[0] == 'element' and (vec.get(vc) or ('',))[0] == 'mask' \
                    and TOC_WORDS is not None:
                mask = TOC_WORDS(address, vec[vc][1], 16)
                n = [k for k in range(4) if mask is not None and mask[4 * k:4 * k + 4] == bytes((16, 17, 18, 19))]
                if len(n) == 1 and all(mask[k] == k for k in range(16) if k // 4 != n[0]):
                    out[i] = ('insert', n[0])
            vec.pop(rt, None)
        elif op == 31 and xo not in (71, 103, 199, 231, 535, 663) and xo in (7, 39, 359, 519, 551, 775, 807):
            vec.pop(rt, None)
        # what the word does to the general registers
        use = register_use(w)
        if op == 18 and w & 1 or op == 19 and w & 1 or op == 16 and w & 1:
            for r in (0, *range(3, 13)):
                reg.pop(r, None)
            for r in list(vec):
                if r < 20:
                    vec.pop(r)
            continue
        if use is None:
            if hit is None:
                plain.update(v[2] for r, v in reg.items() if r != 1)
            continue
        srcs, dst, _, _, extra = use
        new = None
        if op == 14 and ra == 0:
            new = ('c', d, i)
        elif op == 14 and ra in reg and reg[ra][0] in ('sp', 'c') and rt != 1:
            new = (reg[ra][0], reg[ra][1] + d, i)
            defs[i] = [reg[ra][2]] if reg[ra][2] is not None else []
        elif op == 32 and ra == 2:
            new = ('toc', d, i)
        elif (op == 30 and w & 0xFFFF == 0x0020 or op == 31 and xo == 444 and rt == rb) and reg.get(rt, ('',))[0] in ('sp', 'c'):
            new = (reg[rt][0], reg[rt][1], i)            # clrldi rA,rS,32 / mr
            defs[i] = [reg[rt][2]] if reg[rt][2] is not None else []
        if hit is None and new is None:
            plain.update(reg[r][2] for r in srcs if r in reg and r != 1)
        for r in (dst, extra):
            if r is not None and r != 1:
                reg.pop(r, None)
        if new is not None:
            reg[ra if op in (30, 31) else rt] = new
    # definers reached only from slot accesses
    bad = set(plain)
    for i, src in defs.items():
        if i not in out and words[i] >> 26 not in (14, 30) and not (words[i] >> 26 == 31 and (words[i] >> 1) & 0x3FF == 444):
            bad.update(src)                              # a store or load that is no such slot
    live = {s for i, src in defs.items() if i in out for s in src}
    while True:
        more = {s for i, src in defs.items() if i in bad for s in src} - bad
        grown = {s for i, src in defs.items() if i in live for s in src} - live
        if not more and not grown:
            break
        bad |= more
        live |= grown
    for i in live - bad:
        out.setdefault(i, ('address',))
    return out


VECTOR_SLOTS = True
CONSTANTS = None    # (function, TOC offset, 'float'/'double') -> C literal; set by arity_finder


def arity_finder(orig, functions):
    """arity(target) for Lifter: (integer, float) argument counts the callee
    reads. A TOC-switching linker stub (std r2,40(r1); addis/addi r2; b f)
    has the arity of the function it jumps to."""
    global CONSTANTS, TOC_WORDS
    opd = orig.read(*OPD)
    toc_of = {}
    for i in range(0, len(opd) - 7, 8):
        code, toc = struct.unpack_from('>II', opd, i)
        toc_of[code] = toc
    def constant(function, d, ctype):
        if function not in toc_of:
            return None
        size = 4 if ctype == 'float' else 8
        value = struct.unpack('>f' if size == 4 else '>d', orig.read(toc_of[function] + d, size))[0]
        if value != value or abs(value) == float('inf'):
            return None
        return f'{float(value)!r}f' if size == 4 else repr(float(value))
    CONSTANTS = constant

    def toc_words(function, d, size, constant=False):
        if function not in toc_of:
            return None
        try:
            at = struct.unpack('>I', orig.read(toc_of[function] + d, 4))[0]
            if constant and not 0x1100000 <= at < 0x1370000:
                return None
            return orig.read(at, size)
        except Exception:
            return None
    TOC_WORDS = toc_words
    cache = {}
    rcache = {}
    global RETURNS
    RETURNS = rcache
    def arity(target):
        if target not in cache:
            size = functions.get(target)
            known = bool(size)
            words = struct.unpack(f'>{size // 4}I', orig.read(target, size)) if size else ()
            if not words:                                    # linker stubs are not in the function list
                words = struct.unpack('>4I', orig.read(target, 16))
            if len(words) == 4 and words[0] == 0xF8410028 and words[1] >> 16 == 0x3C42 \
                    and words[2] >> 16 == 0x3842 and words[3] >> 26 == 18 and not words[3] & 3:
                real = target + 12 + branch_target(0, words[3])
                size = functions.get(real)
                known = bool(size)
                words = struct.unpack(f'>{size // 4}I', orig.read(real, size)) if size else ()
            result = reads_before_writes(words) if words else (None, None, False)
            rcache[target] = bool(words) and known and returns_value(words)
            if VARARGS_CALLS and known and words:
                named = varargs_named(words)
                if named is not None:
                    VARARGS[target] = named
            if STACK_ARGS and known and words and result[0] is not None and not result[1]:
                extra = stack_args(words)
                if extra:
                    result = (8 + extra, 0, result[2])
            if not known and words:
                # Outside the game's code (a system library's import stub):
                # its words say nothing about the real function's arguments.
                result = (result[0], result[1], False)
            cache[target] = result
        if cache[target][0] is None:
            raise Fail('unknown callee')
        return cache[target]
    return arity


class _ExternPure(str):
    """The 'local' mark of an extern callee declared pure (permute.pure_stubs):
    false like any extern's, so the callee keeps its fn_ name and TOC call."""
    def __bool__(self):
        return False

    def __reduce__(self):
        return (_ExternPure, (str(self),))


EXTERN_PURE = _ExternPure('xpure')
# an extern callee declared throw() (permute.local_vtables: no landing
# pad for the destructor of a local object with a vtable)
EXTERN_NOTHROW = _ExternPure('xnothrow')


def callee_name(key, local):
    """fn_<address> (stub_ for a callee in the same file), with _<k> for the
    k-th declaration of the same callee under another signature."""
    target, k = (key, None) if isinstance(key, int) else key
    return f'{"stub" if local else "fn"}_{target:08x}' + (f'_{k}' if k else '')


def _whole_call(text, names):
    """The callee name if text is exactly one call of a known callee, else None."""
    m = re.match(r'((?:fn|stub)_[0-9a-f]{8}(?:_\d+)?)\(', text)
    if not m or m.group(1) not in names:
        return None
    depth = 0
    for i in range(m.end() - 1, len(text)):
        depth += {'(': 1, ')': -1}.get(text[i], 0)
        if depth == 0:
            return m.group(1) if i == len(text) - 1 else None
    return None


def unread_results(code, callees):
    """(code, callees) with the results of calls that nothing reads dropped,
    and each callee none of whose results is read any more declared void;
    None if that changes no declaration. The lifter keeps a result that a
    merge needs even when nothing reads the merged value, and GCC schedules
    the call of an int function differently from a void one (fn_00de2708)."""
    names = {callee_name(key, c[2]): key for key, c in callees.items()}
    lines = code.split('\n')
    dropped = set()
    for temp in re.findall(r'^\s*\S+ (t\d+);$', code, re.M):
        decl = re.compile(rf'\s*\S+ {temp};')
        edits, ok = {}, True
        for i, l in enumerate(lines):
            if not re.search(rf'\b{temp}\b', l) or decl.fullmatch(l):
                continue
            m = re.fullmatch(rf'(\s*){temp} = (.*);', l)
            rhs = m.group(2) if m else ''
            c = re.match(r'\(\w+\)\(', rhs)
            if c and rhs.endswith(')'):
                rhs = rhs[c.end():-1]
            name = _whole_call(rhs, names) if m and len(re.findall(rf'\b{temp}\b', l)) == 1 else None
            if name is None:
                ok = False
                break
            edits[i] = (f'{m.group(1)}{rhs};', name)
        if not ok or not edits:
            continue
        for i, (line, name) in edits.items():
            lines[i] = line
            dropped.add(names[name])
        lines = [l for l in lines if not decl.fullmatch(l)]
    text = '\n'.join(lines)
    out, changed = dict(callees), False
    for key in dropped:
        name = callee_name(key, callees[key][2])
        # Still void only if every call of it is a statement of its own.
        calls = len(re.findall(rf'\b{name}\(', text))
        alone = len(re.findall(rf'^\s*{name}\(.*\);$', text, re.M))
        if calls == alone and out[key][0] != 'void':
            out[key] = ('void',) + tuple(out[key][1:])
            changed = True
    return (text, out) if changed else None

def passed_results(code, callees):
    """(code, callees) with each call whose one argument is the result of
    the call just before it (nothing else reading that result) as two
    calls without arguments or results; None if there is none. The lifter
    sees r3 still holding the first result when the second callee reads
    r3, but the source may be f(); g(); (fn_0007bb54: the int result
    otherwise gets an extsw)."""
    names = {callee_name(key, c[2]): key for key, c in callees.items()}
    lines = code.split('\n')
    out, changed = dict(callees), False
    for i in range(len(lines) - 1):
        m = re.fullmatch(r'(\s*)(t\d+) = (?:\(\w+\)\()?((?:fn|stub)_[0-9a-f]{8}(?:_\d+)?)\(\)\)?;', lines[i])
        if not m or m.group(3) not in names:
            continue
        temp = m.group(2)
        n = re.fullmatch(rf'(\s*)((?:fn|stub)_[0-9a-f]{{8}}(?:_\d+)?)\((?:\(\w+\*?\)\()?{temp}\)?\);', lines[i + 1])
        if not n or n.group(2) not in names or len(re.findall(rf'\b{temp}\b', code)) != 3:
            continue
        first, second = names[m.group(3)], names[n.group(2)]
        if len(out[second][1]) != 1 or out[first][1]:
            continue
        lines[i] = f'{m.group(1)}{m.group(3)}();'
        lines[i + 1] = f'{n.group(1)}{n.group(2)}();'
        out[first] = ('void', [], out[first][2])
        out[second] = (out[second][0], [], out[second][2])
        changed = True
    if not changed:
        return None
    text = '\n'.join(lines)
    for key in out:
        name = callee_name(key, out[key][2])
        if out[key] != callees[key] and re.search(rf'\b{name}\([^)]', text):
            return None                                  # called elsewhere with arguments
    text = '\n'.join(l for l in text.split('\n')
                     if not (re.fullmatch(r'\s*\S+ (t\d+);', l)
                             and len(re.findall(rf'\b{re.fullmatch(r"\s*\S+ (t\d+);", l).group(1)}\b', text)) == 1))
    return text, out

def _call_spans(text, name):
    """(start, end, [argument texts]) of each call of name in text."""
    out = []
    for m in re.finditer(rf'\b{name}\(', text):
        depth, args, cur = 0, [], m.end()
        for i in range(m.end() - 1, len(text)):
            ch = text[i]
            if ch == '(':
                depth += 1
            elif ch == ')':
                depth -= 1
                if depth == 0:
                    if text[cur:i].strip():
                        args.append(text[cur:i].strip())
                    out.append((m.start(), i + 1, args))
                    break
            elif ch == ',' and depth == 1:
                args.append(text[cur:i].strip())
                cur = i + 1
    return out


def fewer_args(code, callees, limit=6):
    """[(code, callees)] with the calls of one callee given fewer trailing
    arguments (down to none) and the callee declared so: the arity finder
    counts a register the callee reads as a parameter, but the value may be
    a leftover (fn_0041c0dc: the caller compared it a moment before). Only
    arguments without side effects are dropped."""
    out = []
    for key, (rtype, types, local) in callees.items():
        if not types:
            continue
        name = callee_name(key, local)
        spans = _call_spans(code, name)
        if not spans or any(len(a) != len(types) for _, _, a in spans):
            continue
        for k in range(len(types) - 1, -1, -1):
            if any(re.search(r'\b(?:fn|stub)_[0-9a-f]{8}\(|\+\+|--', ' '.join(a[k:])) for _, _, a in spans):
                break
            text = code
            for s, e, a in reversed(spans):
                text = text[:s] + f'{name}({", ".join(a[:k])})' + text[e:]
            new = dict(callees)
            new[key] = (rtype, types[:k], local)
            out.append((text, new))
            if len(out) >= limit:
                return out
    return out

def int_args(code, callees, limit=4):
    """[(code, callees)] with one callee's unsigned parameters declared int
    (all of them, then each one alone): the type a parameter gets is a
    guess, and the original sign-extends an argument it passes as int
    (extsw) where an unsigned one is zero-extended (fn_00f47280)."""
    out = []
    for key, (rtype, types, local) in callees.items():
        ks = [k for k, ty in enumerate(types) if ty in ('u32', 'u16', 'u8')]
        if not ks or not re.search(rf'\b{callee_name(key, local)}\(', code):
            continue
        for sel in ([ks] if len(ks) == 1 else [ks] + [[k] for k in ks]):
            new = dict(callees)
            new[key] = (rtype, tuple('int' if k in sel else ty for k, ty in enumerate(types))
                        if isinstance(types, tuple) else ['int' if k in sel else ty for k, ty in enumerate(types)], local)
            out.append((code, new))
            if len(out) >= limit:
                return out
    return out

def wide_params(code, callees, limit=4):
    """[(code, callees)] with an int parameter that the function only passes
    on to calls declared long long, in the function and at those callees'
    positions: the original then passes the register on as it came
    (mr where ours has extsw, fn_009bf968). Each such parameter alone, then
    all of them."""
    m = re.match(r'^(.*?\w+\()(.*?)(\)(?: throw\(\))? \{)$', code.split('\n', 1)[0])
    if not m or not m.group(2) or m.group(2) == 'void':
        return []
    params = [s.strip() for s in m.group(2).split(',')]
    first, body = code.split('\n', 1)
    names = {key: callee_name(key, local) for key, (_, _, local) in callees.items()}
    found = {}                                           # param index -> [(key, position)]
    for k, s in enumerate(params):
        pm = re.fullmatch(r'(int|u32) (a\d+)', s)
        if not pm:
            continue
        ty, name = pm.groups()
        uses, total = [], len(re.findall(rf'\b{name}\b', body))
        for key, fname in names.items():
            for _, _, args in _call_spans(body, fname):
                uses += [(key, i) for i, arg in enumerate(args) if arg == f'({ty})({name})']
        if uses and len(uses) == total:
            found[k] = uses
    sets = [[k] for k in found] + ([list(found)] if len(found) > 1 else [])
    out = []
    for sel in sets:
        ps, new, text = list(params), dict(callees), body
        for k in sel:
            ty, name = params[k].split()
            ps[k] = f'long long {name}'
            text = text.replace(f'({ty})({name})', name)
            for key, i in found[k]:
                rtype, types, local = new[key]
                types = list(types)
                types[i] = 'long long'
                new[key] = (rtype, tuple(types) if isinstance(callees[key][1], tuple) else types, local)
        out.append(('\n'.join([m.group(1) + ', '.join(ps) + m.group(3), text]), new))
    return out[:limit]

def pointer_params(code, callees):
    """[(code, callees)] with a callee's int parameter declared void* when
    the function passes it a pointer parameter in one call and an int
    parameter in another, and the int parameters only passed on there
    declared void* too: the lifter takes the first call's types, so the
    pointer is passed with extsw where the original has clrldi
    (fn_0048699c: two lookups through fn_000769b4)."""
    m = re.match(r'^(.*?\w+\()(.*?)(\)(?: throw\(\))? \{)$', code.split('\n', 1)[0])
    if not m or not m.group(2) or m.group(2) == 'void':
        return []
    params = [s.strip() for s in m.group(2).split(',')]
    ptype = {}
    for s in params:
        pm = re.fullmatch(r'(.+?)\s*(a\d+)', s)
        if pm:
            ptype[pm.group(2)] = pm.group(1).strip()
    first, body = code.split('\n', 1)
    sel = []                                              # (key, position)
    for key, (rtype, types, local) in callees.items():
        spans = _call_spans(body, callee_name(key, local))
        if len(spans) < 2:
            continue
        for i, ty in enumerate(types):
            if ty != 'int':
                continue
            args = [a[i] for _, _, a in spans if len(a) > i]
            names = [re.fullmatch(r'\(int\)\((a\d+)\)', a) for a in args]
            if not all(names):
                continue
            kinds = {ptype.get(n.group(1), '').endswith('*') for n in names}
            if kinds == {True, False}:
                sel.append((key, i))
    if not sel:
        return []
    new, text = dict(callees), body
    for key, i in sel:
        rtype, types, local = new[key]
        t = list(types)
        t[i] = 'void*'
        new[key] = (rtype, tuple(t) if isinstance(types, tuple) else t, local)
        for s, e, a in reversed(_call_spans(text, callee_name(key, local))):
            if len(a) > i:
                a = list(a)
                a[i] = re.sub(r'^\(int\)', '(void*)', a[i])
                text = text[:s] + f'{callee_name(key, local)}({", ".join(a)})' + text[e:]
    ps = list(params)
    for k, s in enumerate(params):
        pm = re.fullmatch(r'int (a\d+)', s)
        if not pm:
            continue
        n = pm.group(1)
        if len(re.findall(rf'\b{n}\b', text)) == len(re.findall(rf'\(void\*\)\({n}\)', text)):
            ps[k] = f'void* {n}'
    return [('\n'.join([m.group(1) + ', '.join(ps) + m.group(3), text]), new)]

def typed_results(code, callees):
    """[(code, callees)] with a callee whose result is only used as an
    object for virtual calls declared to return that class: cast from
    void* the object pointer is extended later and GCC sets up the call's
    arguments in another order (clrldi r3 after r5, fn_00317a44)."""
    out = []
    for key, (rtype, types, local) in callees.items():
        if rtype not in ('void*', 'int', 'u32'):
            continue
        name = callee_name(key, local)
        ms = list(re.finditer(rf'^(\s*)(t\d+) = {re.escape(name)}\(', code, re.M))
        if len(ms) != 1 or len(_call_spans(code, name)) != 1:
            continue
        t = ms[0].group(2)
        casts = set(re.findall(rf'\(\((unk_[0-9a-f]{{8}}_vc\d+)\*\)\({t}\)\)', code))
        if len(casts) != 1:
            continue
        cls = casts.pop()
        text = re.sub(rf'^(\s*)(?:void\*|int|u32) {t};$', rf'\1{cls}* {t};', code, count=1, flags=re.M)
        if text == code:
            continue
        text = text.replace(f'(({cls}*)({t}))', t)
        new = dict(callees)
        new[key] = (f'struct {cls}*', types, local)
        out.append((text, new))
    return out

def u32_objects(code, callees):
    """[(code, callees)] with an object parameter declared u32 and cast at
    each use: the original zero-extends it on entry (clrldi r3,r3,32
    before a virtual call through it, fn_00f45ad8). Each such parameter
    alone, then all of them."""
    m = re.match(r'^(.*?\w+\()(.*?)(\)(?: throw\(\))? \{)$', code.split('\n', 1)[0])
    if not m or not m.group(2) or m.group(2) == 'void':
        return []
    params = [s.strip() for s in m.group(2).split(',')]
    first, body = code.split('\n', 1)
    found = []
    for k, s in enumerate(params):
        pm = re.fullmatch(r'(unk_[0-9a-f]{8}_a\d+)\* (a\d+)', s)
        if pm and re.search(rf'\b{pm.group(2)}->', body):
            found.append(k)
    sets = [[k] for k in found] + ([found] if len(found) > 1 else [])
    out = []
    for sel in sets:
        ps, text = list(params), body
        for k in sel:
            ty, name = params[k].rsplit(' ', 1)
            ps[k] = f'u32 {name}'
            text = re.sub(rf'\b{name}->', f'(({ty})({name}))->', text)
        out.append(('\n'.join([m.group(1) + ', '.join(ps) + m.group(3), text]), callees))
    return out[:4]

def u32_voids(code, callees):
    """[(code, callees)] with void* parameters declared u32, each alone
    then all: the original zero-extends the parameter on entry (as
    u32_objects for struct pointers)."""
    m = re.match(r'^(.*?\w+\()(.*?)(\)(?: throw\(\))? \{)$', code.split('\n', 1)[0])
    if not m or not m.group(2) or m.group(2) == 'void':
        return []
    params = [s.strip() for s in m.group(2).split(',')]
    first, body = code.split('\n', 1)
    found = [k for k, s in enumerate(params) if re.fullmatch(r'void\* a\d+', s)]
    sets = [[k] for k in found] + ([found] if len(found) > 1 else [])
    out = []
    for sel in sets:
        ps = list(params)
        for k in sel:
            ps[k] = 'u32 ' + params[k].split()[1]
        out.append(('\n'.join([m.group(1) + ', '.join(ps) + m.group(3), body]), callees))
    return out[:4]

def wide_returns(code, callees):
    """[(code, callees)] with an int function whose result comes from a
    call declared long long, together with the callee and the variables on
    the way: the original returns the callee's register as it came (mr
    where ours has extsw, fn_0001cff8). [] if no call result reaches the
    return."""
    first, body = code.split('\n', 1)
    m = re.match(r'^(int|u32) (fn_[0-9a-f]{8}\(.*)$', first)
    if not m:
        return []
    rets = re.findall(r'^ +return (.*);$', body, re.M)
    todo = [v for r in rets for v in re.findall(r'\b([vt]\d+)\b', r)]
    chain = set()
    while todo:
        v = todo.pop()
        if v in chain:
            continue
        chain.add(v)
        for rhs in re.findall(rf'^ +{v} = (.*);$', body, re.M):
            if not re.search(r'\b(?:fn|stub)_[0-9a-f]{8}\(', rhs):   # a call's arguments stay as they are
                todo += re.findall(r'\b([vt]\d+)\b', rhs)
    names = {key: callee_name(key, local) for key, (_, _, local) in callees.items()}
    fed = [key for key, fname in names.items()
           if callees[key][0] in ('int', 'u32') and any(re.search(rf'^ +{v} = {fname}\(', body, re.M) for v in chain)]
    if not fed or not chain:
        return []
    for v in chain:
        body = re.sub(rf'^    (?:int|u32) {v};$', f'    long long {v};', body, flags=re.M)
        body = re.sub(rf'\((?:int|u32)\)\({v}\)', f'({v})', body)
    for v in chain:                                      # v = (int)(f(...)); keeps the full value
        body = re.sub(rf'^( +{v} = )\((?:int|u32)\)\((.*)\);$', r'\1(\2);', body, flags=re.M)
    body = re.sub(r'^( +return )\((?:int|u32)\)\((.*)\);$', r'\1(\2);', body, flags=re.M)
    new = dict(callees)
    for key in fed:
        rtype, types, local = new[key]
        new[key] = ('long long', types, local)
    return [(f'long long {m.group(2)}\n{body}', new)]

def wide_tests(code, callees):
    """[(code, callees)], one for each call result tested against zero,
    with the result read through a block-scope long long declaration of
    the callee (same symbol, by asm label): the original tests the whole
    register (cmpdi r3,0 on cr0) where another call of the same callee is
    tested as int (fn_00a0b1bc). [] if there is none."""
    first, body = code.split('\n', 1)
    names = {callee_name(key, local): key for key, (_, _, local) in callees.items() if not local}
    out = []
    for m in re.finditer(r'^ +([tv]\d+) = (fn_[0-9a-f]{8})\((.*)\);$', body, re.M):
        v, fname = m.group(1), m.group(2)
        key = names.get(fname)
        if key is None or callees[key][0] not in ('void*', 'int', 'u32'):
            continue
        if len(re.findall(rf'^ +{v} = ', body, re.M)) != 1:
            continue
        dm = re.search(rf'^    (void\*|int|u32) {v};$', body, re.M)
        if not dm:
            continue
        test = rf'(?:\((?:int|u32|void\*)\)\({v}\)|\b{v}\b) ([!=]=) (?:\((?:int|u32|void\*)\)\(0\)|0)'
        if not re.search(test, body):
            continue
        new = re.sub(test, rf'@W@ \1 0', body)
        new = re.sub(rf'\((?:void\*|int|u32)\)\({v}\)', rf'@C@', new)
        new = re.sub(rf'^( +){v} = {fname}\(', rf'\1@A@ = wide_{fname[3:]}(', new, flags=re.M)
        new = re.sub(rf'^    {re.escape(dm.group(1))} {v};$', '    long long @A@;', new, flags=re.M)
        new = re.sub(rf'\b{v}\b', f'(({dm.group(1)})({v}))', new)
        new = new.replace('@W@', v).replace('@C@', f'({dm.group(1)})({v})').replace('@A@', v)
        types = callees[key][1]
        decl = f'    long long wide_{fname[3:]}({", ".join(types) if types else "void"}) __asm__("{fname}");'
        # the declaration goes after the variable declarations
        lines = new.split('\n')
        k = 0
        while k < len(lines) and re.match(r'^    [\w* ]+ [\w\[\]]+;$', lines[k]):
            k += 1
        lines.insert(k, decl)
        out.append((f'{first}\n' + '\n'.join(lines), callees))
    return out


BUILTINS = {                      # shape of the lifted callee -> C library functions GCC treats as builtins
    ('void*', 'int', 'int'): [('memset', 'void*', ['void*', 'int', 'unsigned int'])],
    ('void*', 'void*', 'int'): [('memcpy', 'void*', ['void*', 'const void*', 'unsigned int']),
                                ('memmove', 'void*', ['void*', 'const void*', 'unsigned int']),
                                ('memcmp', 'int', ['const void*', 'const void*', 'unsigned int'])],
    ('void*', 'void*'): [('strcpy', 'char*', ['char*', 'const char*']),
                         ('strcmp', 'int', ['const char*', 'const char*']),
                         ('strcat', 'char*', ['char*', 'const char*'])],
    ('void*',): [('strlen', 'unsigned int', ['const char*'])],
}


def builtin_calls(code, callees):
    """[(code, callees)], one for each call of a C library function (a
    trampoline at 0xbc0000-0xbd0000 of a fitting shape) and each builtin it
    could be, called by the builtin's own name with a block-scope asm label
    for the callee's symbol: GCC sets up a builtin's arguments in another
    order (li r5 before mr r3 for memset, fn_001d12bc). Then every such call
    converted at once, a few combinations of candidates (memset then strcpy,
    fn_007abbb0). [] if there is none."""
    first, body = code.split('\n', 1)
    per = []                                           # [(fname, rtype, [(name, ret, params)])]
    for key, (rtype, types, local) in callees.items():
        address = callee_address(key)
        if local or not 0xbc0000 <= address < 0xbd0000:
            continue
        fname = callee_name(key, False)
        if not re.search(rf'\b{fname}\(', body):
            continue
        shape = tuple('int' if t == 'u32' else t for t in types)     # unsigned sizes too
        cands = [c for c in BUILTINS.get(tuple(types), BUILTINS.get(shape, []))
                 if rtype == 'void' or c[0] in ('memset', 'memcpy', 'memmove', 'strcpy', 'strcat')
                 or rtype in ('int', 'u32')]
        if cands:
            per.append((fname, rtype, cands))
    out = []
    for fname, rtype, cands in per:
        for cand in cands:
            new = _builtin(body, fname, rtype, cand)
            if new is not None:
                out.append((f'{first}\n{new}', callees))
    if len(per) > 1:
        for combo in list(itertools.product(*[c for _, _, c in per]))[:8]:
            new = body
            for (fname, rtype, _), cand in zip(per, combo):
                new = _builtin(new, fname, rtype, cand) or new
            if new != body:
                out.append((f'{first}\n{new}', callees))
    return out


def _builtin(body, fname, rtype, cand):
    """body with the calls of fname written as the builtin cand (name, return
    type, parameter types) and its asm-labelled declaration; None if no call
    has the builtin's arity."""
    name, ret, params = cand
    # Balanced parsing: an argument like (void*)(((int)(a0) + 65536) + -26384)
    # nests deeper than a regular expression follows (fn_007564f4).
    new = body
    for start, end, args in reversed(_call_spans(body, fname)):
        if len(args) != len(params):
            continue
        new = new[:start] + f'{name}(' + ', '.join(f'({pt})({a})' for pt, a in zip(params, args)) + ')' + new[end:]
    if new == body:
        return None
    decl = f'    {ret} {name}({", ".join(params)}) __asm__("{fname}");'
    lines = new.split('\n')
    k = 0
    while k < len(lines) and re.match(r'^    [\w* ]+ [\w\[\]]+;$', lines[k]):
        k += 1
    lines.insert(k, decl)
    new = '\n'.join(lines)
    if ret != 'void*' and ret not in ('int',):     # results kept as the lifted type
        new = re.sub(rf'= {name}\(', f'= ({rtype if rtype != "void" else "void*"}){name}(', new)
    return new

def _split_args(text):
    """The top-level comma-separated arguments of a call. None if unbalanced."""
    args, depth, cur = [], 0, ''
    for ch in text:
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
            if depth < 0:
                return None
        if ch == ',' and depth == 0:
            args.append(cur.strip())
            cur = ''
        else:
            cur += ch
    if cur.strip():
        args.append(cur.strip())
    return args


def wide_passes(code, callees):
    """[(code, callees)], one for each int call result used only as an
    argument of other calls, with the result, the callee's return and the
    parameters it is passed to declared long long: the original passes the
    register on as it came (mr where ours has extsw, fn_006ae968). [] if
    there is none."""
    first, body = code.split('\n', 1)
    names = {callee_name(key, local): key for key, (_, _, local) in callees.items()}
    out = []
    for m in re.finditer(r'^ +([tv]\d+) = (?:\((?:int|u32)\)\()?((?:fn|stub)_[0-9a-f]{8})\(', body, re.M):
        v, fname = m.group(1), m.group(2)
        key = names.get(fname)
        if key is None or callees[key][0] not in ('int', 'u32'):
            continue
        if len(re.findall(rf'^ +{v} = ', body, re.M)) != 1 or not re.search(rf'^    (?:int|u32) {v};$', body, re.M):
            continue
        uses = len(re.findall(rf'\b{v}\b', body)) - 2           # the declaration and the assignment
        if uses < 1:
            continue
        new_callees = dict(callees)
        rtype, types, local = new_callees[key]
        new_callees[key] = ('long long', types, local)
        found, ok = 0, True
        for cm in re.finditer(r'\b((?:fn|stub)_[0-9a-f]{8})\(((?:[^()]|\((?:[^()]|\([^()]*\))*\))*)\)', body):
            args = _split_args(cm.group(2)) or []
            for i, a in enumerate(args):
                if re.fullmatch(rf'(?:\((?:int|u32)\)\()?{v}\)?', a):
                    ck = names.get(cm.group(1))
                    if ck is None or i >= len(new_callees[ck][1]) or new_callees[ck][1][i] not in ('int', 'u32', 'long long'):
                        ok = False
                        continue
                    r2, t2, l2 = new_callees[ck]
                    t2 = list(t2)
                    t2[i] = 'long long'
                    new_callees[ck] = (r2, t2, l2)
                    found += 1
        if not ok or found != uses:
            continue
        new = re.sub(rf'^    (?:int|u32) {v};$', f'    long long {v};', body, flags=re.M)
        new = re.sub(rf'\((?:int|u32)\)\({v}\)', f'({v})', new)
        new = re.sub(rf'^( +{v} = )\((?:int|u32)\)\((.*)\);$', r'\1(\2);', new, flags=re.M)
        out.append((f'{first}\n{new}', new_callees))
    return out


NARROW_ARG = re.compile(r'\(int\)\(\(int\)\((short|signed char)\)\((.*)\)\)|\(int\)\((short|signed char)\)\((.*)\)')


def short_args(code, callees):
    """[(code, callees)] with each callee's arguments that are sign-extended
    from a short or signed char ((int)((int)(short)(x))) passed as that
    type, the callee's parameter declared so: the original extends the
    argument as the narrow type (extsh where ours has extsw, fn_00043250).
    One variant for each callee. [] if there is none."""
    first, body = code.split('\n', 1)
    out = []
    for key, (rtype, types, local) in callees.items():
        fname = callee_name(key, local)
        spans = _call_spans(body, fname)
        if not spans:
            continue
        narrow = {}
        for _, _, args in spans:
            for i, arg in enumerate(args):
                m = NARROW_ARG.fullmatch(arg)
                if m and i < len(types) and types[i] in ('int', 'u32'):
                    narrow.setdefault(i, set()).add(m.group(1) or m.group(3))
        narrow = {i: next(iter(s)) for i, s in narrow.items() if len(s) == 1}
        if not narrow:
            continue
        new = body
        for start, end, args in sorted(spans, key=lambda s: -s[0]):
            rebuilt = []
            for i, arg in enumerate(args):
                m = NARROW_ARG.fullmatch(arg)
                if i in narrow and m:
                    rebuilt.append(f'({narrow[i]})({m.group(2) if m.group(2) is not None else m.group(4)})')
                else:
                    rebuilt.append(arg)
            new = new[:start] + f'{fname}(' + ', '.join(rebuilt) + ')' + new[end:]
        changed = dict(callees)
        nt = [narrow.get(i, ty) for i, ty in enumerate(types)]
        changed[key] = (rtype, tuple(nt) if isinstance(types, tuple) else nt, local)
        out.append((f'{first}\n{new}', changed))
    return out


def callee_address(key):
    return key if isinstance(key, int) else key[0]


_DECL_LINE = re.compile(r'^    (?:(?:unsigned |signed |long |vector )*\w+\*?) (\w+)(?:\[\d+\])?(?: __attribute__.*)?;$')


def render_dtor(address, decls, lines, at):
    """render_base for a `    //based OFFSET DTOR` line: the function is the
    virtual destructor of a class (the vtable store is the compiler's) with a
    member at OFFSET whose destructor DTOR the landing pad runs (fn_00537cb4).
    `cu_m` in the body is that member."""
    offset, dtor = lines[at].split(' ', 6)[5:7]
    offset = int(offset)
    head = lines[0]
    params = [x.strip() for x in head[head.index('(') + 1:head.rindex(')')].split(',')]
    name = re.search(r'(\w+)$', params[0]).group(1)
    a0 = params[0][:-len(name)].strip()
    end = max(n for n, x in enumerate(lines) if x == '}')
    after = [x.split('//after ')[1] for x in lines if x.startswith('    //after ')]
    body = [x for x in lines[1:at] + lines[at + 1:end] if x.strip() != 'return;' and '//' not in x]
    text0 = ' '.join(body)
    text = re.sub(r'\bcu_m\b', '(&m)', re.sub(rf'\b{name}\b', f'(({a0})this)', ' '.join(x.strip() for x in body)))
    tag, inline = f'{address:08x}', '__attribute__((always_inline))'
    pad = f'char q[{offset - 4}]; ' if offset > 4 else ''
    kind = 'void*' if 'cu_m->p = (void*)' in text0 or '(void*)(0)' in dtor else 'u32'
    base = f'struct cub_{tag} {{ {kind} p; {inline} void rel() {{ {dtor} }} {inline} ~cub_{tag}() {{ rel(); }} }};'
    # k, defined elsewhere, keeps GCC from writing the vtable here
    full = f'struct cu_{tag} {{ virtual void k(); {pad}cub_{tag} m; {inline} virtual ~cu_{tag}() {{ {text} }} }};'
    call = f'    {name}->cu_{tag}::~cu_{tag}();'
    head = head.replace(params[0], f'cu_{tag}* {name}', 1)       # a cast would add a copy of the pointer
    return list(decls) + [base, full], '\n'.join([head, call] + ['    ' + x for x in after] + lines[end:])


def render_members(address, decls, lines, at):
    """render_base for `    //basem VIRTUAL|OFFSET: CODE|...` (forms.member_dtors):
    the function is a destructor; the members at the offsets (a base at 0)
    have destructors that run CODE, in which `this` is the member."""
    flag, *parts = lines[at].split(' ', 5)[5].split('|')
    # `N+: CODE`: inside one more class with an empty base (fn_000e3644: its
    # empty cleanup leaves a branch to _Unwind_Resume at the end)
    wrapped = {int(x.split('+: ', 1)[0]) for x in parts if re.match(r'\d+\+: ', x)}
    members = sorted((int(re.match(r'\d+', x).group(0)), x.split(': ', 1)[1]) for x in parts)
    head = lines[0]
    params = [x.strip() for x in head[head.index('(') + 1:head.rindex(')')].split(',')]
    name = re.search(r'(\w+)$', params[0]).group(1)
    a0 = params[0][:-len(name)].strip()
    end = max(n for n, x in enumerate(lines) if x == '}')
    after = [x.split('//after ')[1] for x in lines if x.startswith('    //after ')]
    body = [x for x in lines[1:at] + lines[at + 1:end] if x.strip() != 'return;' and '//' not in x]
    text = re.sub(rf'\b{name}\b', f'(({a0})this)', ' '.join(x.strip() for x in body))
    tag, inline = f'{address:08x}', '__attribute__((always_inline))'
    virtual = 'virtual ' if 'v' in flag else ''
    out, fields, base = [], [], ''
    now = 4 if virtual else 0
    for n, (offset, code) in enumerate(members):
        if offset == 0 and virtual:
            out.append(f'struct cub{n}_{tag} {{ virtual void k(); {inline} virtual ~cub{n}_{tag}() {{ {code} }} }};')
        else:
            out.append(f'struct cub{n}_{tag} {{ {"void*" if "this->p = (void*)" in code else "int"} p; {inline} ~cub{n}_{tag}() {{ {code} }} }};')
        if offset in wrapped:
            out[-1] = out[-1].replace(f'cub{n}_{tag}', f'cui{n}_{tag}')
            out.append(f'struct cub{n}_{tag} : cue_{tag} {{ cui{n}_{tag} a; {inline} ~cub{n}_{tag}() {{}} }};')
        if offset == 0:
            base = f' : cub{n}_{tag}'
            now = 4
            continue
        if offset > now:
            fields.append(f'char q{n}[{offset - now}];')
        fields.append(f'cub{n}_{tag} m{n};')
        now = offset + 4
    if wrapped or 'e' in flag:
        out.insert(0, f'struct cue_{tag} {{ {inline} ~cue_{tag}() {{}} }};')
    if 'e' in flag and not base:
        base = f' : cue_{tag}'
    key = 'virtual void k(); ' if virtual else ''
    out.append(f'struct cu_{tag}{base} {{ {key}{" ".join(fields)} {inline} {virtual}~cu_{tag}() {{ {text} }} }};')
    head = head.replace(params[0], f'cu_{tag}* {name}', 1)
    return list(decls) + out, '\n'.join([head, f'    {name}->cu_{tag}::~cu_{tag}();'] + ['    ' + x for x in after] + lines[end:])


def render_ctors(address, decls, lines, at):
    """render_base for `    //basec FLAG|OFFSET: CTOR ~ DTOR|...`
    (forms.member_ctors): the function is a constructor; the members at the
    offsets (a base at 0) are built by CTOR and destroyed by DTOR, both on
    `this`. FLAG v: the class is polymorphic, its vtable store the compiler's;
    e: with an empty base. `N+` as in render_members."""
    flag, *parts = lines[at].split(' ', 5)[5].split('|')
    head = lines[0]
    params = [x.strip() for x in head[head.index('(') + 1:head.rindex(')')].split(',')]
    names = [re.search(r'(\w+)$', x).group(1) for x in params]
    ps, use = ', '.join(params), ', '.join(names)
    end = max(n for n, x in enumerate(lines) if x == '}')
    rest = lines[1:at] + lines[at + 1:end]
    local = [x for x in rest if _DECL_LINE.match(x) and not x.startswith('    return ')]
    body = [x for x in rest if x not in local]
    ret = [body.pop()] if body and body[-1].startswith('    return') else []

    def code(text):
        own = [x.strip() for x in local if re.search(rf'\b{_DECL_LINE.match(x).group(1)}\b', text)]
        return ' '.join(own + [text])

    tag, inline = f'{address:08x}', '__attribute__((always_inline))'
    out, fields, inits, now = [], [], [], 4 if 'v' in flag else 0
    base = f' : cue_{tag}' if 'e' in flag else ''
    if 'e' in flag or any(re.match(r'\d+\+: ', x) for x in parts):
        out.append(f'struct cue_{tag} {{ {inline} cue_{tag}() {{}} {inline} ~cue_{tag}() {{}} }};')
    for n, part in enumerate(parts):                       # in construction order
        m = re.match(r'(\d+)(\+?): (.*) ~ (.*)$', part)
        offset, name = int(m.group(1)), f'cub{n}_{tag}'
        virtual = offset == 0 and 'v' in flag
        inner = name.replace('cub', 'cui') if m.group(2) else name
        out.append(f'struct {inner} {{ {"virtual void k();" if virtual else "int p;"} {inline} {inner}({ps}) {{ {code(m.group(3))} }} '
                   f'{inline} {"virtual " if virtual else ""}~{inner}() {{ {m.group(4)} }} }};')
        if inner != name:
            out.append(f'struct {name} : cue_{tag} {{ {inner} a; {inline} {name}({ps}) : a({use}) {{}} {inline} ~{name}() {{}} }};')
        if offset == 0:
            base = f' : {name}'
            inits.append(f'{name}({use})')
            now = 4
            continue
        if offset > now:
            fields.append(f'char q{n}[{offset - now}];')
        fields.append(f'{name} m{n};')
        inits.append(f'm{n}({use})')
        now = offset + 4
    key = f'virtual void k(); {inline} virtual ~cu_{tag}() {{}} ' if 'v' in flag else ''
    out.append(f'struct cu_{tag}{base} {{ {key}{" ".join(fields)} static void* operator new(__SIZE_TYPE__, void* p) {{ return p; }} '
               f'{inline} cu_{tag}({ps}){" : " + ", ".join(inits) if inits else ""} {{ {code(" ".join(x.strip() for x in body))} }} }};')
    make = f'new ((void*)({names[0]})) cu_{tag}({use})'
    if ret and re.search(rf'[(]{names[0]}[)]+;$', ret[0]):
        last = [ret[0].replace(f'({names[0]})', f'({make})')]
    else:
        last = [f'    {make};'] + ret
    return list(decls) + out, '\n'.join([head] + last + lines[end:])


def render_base(address, decls, code):
    """(decls, code) with a function whose body has a `    //base DTOR` line
    (forms.base_objects) written as a constructor: the statements before the
    line are the base class's constructor, DTOR its destructor (run by the
    landing pad), those after it the derived class's, and the function builds
    one in place at its first parameter. `//baset` uses `this` for it."""
    lines = code.split('\n')
    at = next((n for n, x in enumerate(lines) if x.startswith('    //base')), None)
    if at is None:
        return decls, code
    this = lines[at].startswith('    //baset')
    if lines[at].startswith('    //based'):
        return render_dtor(address, decls, lines, at)
    if lines[at].startswith('    //basec'):
        return render_ctors(address, decls, lines, at)
    if lines[at].startswith('    //basem'):
        return render_members(address, decls, lines, at)
    dtor = lines[at].split(' ', 5)[5] if lines[at].count(' ') > 4 else ''
    offset = None                                          # `//baseo N DTOR`: a member at N instead of a base
    if lines[at].startswith('    //baseo'):
        offset, dtor = dtor.split(' ', 1)
    head = lines[0]
    params = [x.strip() for x in head[head.index('(') + 1:head.rindex(')')].split(',')]
    names = [re.search(r'(\w+)$', x).group(1) for x in params]
    a0 = params[0][:-len(names[0])].strip()
    first = 1
    while _DECL_LINE.match(lines[first]) and not lines[first].startswith('    return '):
        first += 1
    end = max(n for n, x in enumerate(lines) if x == '}')
    local = lines[1:first]
    one, two, ret = lines[first:at], lines[at + 1:end], []
    if two and two[-1].startswith('    return'):
        ret = [two.pop()]

    def body(part):
        text = '\n'.join(part)
        own = [x.strip() for x in local if re.search(rf'\b{_DECL_LINE.match(x).group(1)}\b', text)]
        if this:
            text = re.sub(rf'\b{names[0]}\b', f'(({a0})this)', text)
        return ' '.join(own + [x.strip() for x in text.split('\n') if '//' not in x])

    ps, use, inline = ', '.join(params), ', '.join(names), '__attribute__((always_inline))'
    tag = f'{address:08x}'
    base = (f'struct cub_{tag} {{ {inline} cub_{tag}({ps}) {{ {body(one)} }} {inline} ~cub_{tag}() {{ {dtor} }} }};')
    full = (f'struct cu_{tag} : cub_{tag} {{ static void* operator new(__SIZE_TYPE__, void* p) {{ return p; }} '
            f'{inline} cu_{tag}({ps}) : cub_{tag}({use}) {{ {body(two)} }} }};')
    if offset is not None:
        base = (f'struct cub_{tag} {{ {inline} cub_{tag}({ps}) {{ {body(one).replace("cu_m", "this")} }} {inline} ~cub_{tag}() {{ {dtor} }} char q[4]; }};')
        full = (f'struct cu_{tag} {{ char q[{offset}]; cub_{tag} m; static void* operator new(__SIZE_TYPE__, void* p) {{ return p; }} '
                f'{inline} cu_{tag}({ps}) : m({use}) {{ {body(two)} }} }};')
    make = f'new ((void*)({names[0]})) cu_{tag}({use})'
    if ret and re.search(rf'[(]{names[0]}[)]+;$', ret[0]):
        last = [ret[0].replace(f'({names[0]})', f'({make})')]
    else:
        last = [f'    {make};'] + ret
    return list(decls) + [base, full], '\n'.join([head] + last + lines[end:])


def may_throw(decls, code):
    """Whether a function's same-file callees must be able to throw: it has an
    object with a cleanup (a guard, forms.cleanup_objects, `new`), whose
    landing pad GCC drops when nothing in its range throws."""
    return ('\n    //base' in code or ') throw() {' in code.split('\n', 1)[0]
            or re.search(r'^    guard_[0-9a-f]{8} _g;$', code, re.M) is not None
            or any(re.match(r'struct (?:cub?|cui|nw)\d*_[0-9a-f]{8}', d) for d in decls))


def file_text(header, callees, keep):
    """A source file: header comment lines, callee declarations (static
    placeholder stubs for callees in the same file) and the functions."""
    keep = [(a, *render_base(a, decls, code)) if '\n    //base' in code else (a, decls, code) for a, decls, code in keep]
    text = header + ['#include "wkc2.h"']
    if any('BF64<' in code for _, _, code in keep):
        text.append('#include "wkc2_bf64.h"')     # only where used: see the header
    if any('HK_TIMER' in code for _, _, code in keep):
        text.append('#include "wkc2_hktimer.h"')  # only where used: see the header
    text += ['', 'extern "C" {', '']
    bv = []                                       # structs passed by value: before the callees that take them
    for _, decls, _ in keep:
        bv += [d for d in decls if d.startswith('struct bv_') and d not in bv]
    if bv:
        keep = [(a, [d for d in decls if not d.startswith('struct bv_')], c) for a, decls, c in keep]
        text += bv
    guarded = any(may_throw(decls, code) for _, decls, code in keep)
    if guarded:
        text.append('void wkc2_may_throw(void);')
    for target, (rtype, types, local) in sorted(callees.items(), key=lambda kv: (callee_address(kv[0]), str(kv[0]))):
        if not local:
            # an extern declared pure (permute.pure_stubs, fn_005c6e08: the
            # argument setup is then scheduled before the prologue's stdu)
            pure = ' __attribute__((pure))' if local == EXTERN_PURE else ' throw()' if local == EXTERN_NOTHROW else ''
            text.append(f'{rtype} {callee_name(target, False)}({", ".join(types) if types else "void"}){pure};')
            continue
        # A callee in the same source file: GCC calls static functions
        # without a TOC slot. Placeholder until it is decompiled;
        # check.py ignores stub_* functions.
        params = ', '.join(f'{t} p{n}' for n, t in enumerate(types)) or 'void'
        uses = ', '.join(f'"{"m" if t.startswith("bv_") else "r"}"(p{n})' for n, t in enumerate(types))
        if rtype == 'void':
            body = f'__asm__ volatile ("" : : {uses});' if types else '__asm__ volatile ("");'
        else:
            out = 'm' if rtype.startswith('bv_') else 'r'
            body = (f'{rtype} r; __asm__ volatile ("" : "={out}"(r){" : " + uses if types else ""}); return r;')
        if guarded:                       # may throw: the guard's cleanup stays (see Lifter.render)
            body = 'wkc2_may_throw(); ' + body
        # local 'pure' (permute.pure_stubs): GCC then schedules the caller's
        # prologue as the original's (fn_0047092c).
        attr = f'noinline,{local}' if local in ('pure', 'const') else 'noinline'
        text.append(f'static {rtype} __attribute__(({attr})) {callee_name(target, True)}({params}) {{ {body} }}')
    text.append('')
    for address, decls, code in keep:
        text += decls + [code, '']
    text.append('}')
    return '\n'.join(text) + '\n'


def short_name(unit):
    """A file name for a unit: long mangled names are cut and given a hash."""
    if len(unit) <= 80:
        return unit
    import hashlib
    return unit[:64] + '_' + hashlib.sha1(unit.encode()).hexdigest()[:8]


_W = {}


def _worker_init():
    """A pool worker's own copy of the executable and the arity table."""
    _W['orig'] = Original()
    _W['functions'] = load_functions()
    _W['arity'] = arity_finder(_W['orig'], _W['functions'])


def _lift_one(address):
    size = _W['functions'][address]
    return address, lift(address, struct.unpack(f'>{size // 4}I', _W['orig'].read(address, size)), _W['arity'])


def blamed(source, errors):
    """The functions an error list with line numbers points at (a compiler
    crash, an error in a stub): the one around the line, or for a stub those
    calling it. Without this every function of the file was dropped."""
    lines = source.split('\n')
    out = set()
    for m in re.finditer(r':(\d+): (?:error|internal compiler error)', errors):
        i = min(int(m.group(1)), len(lines)) - 1
        while i >= 0 and not re.match(r'\S.*\b(?:fn|stub)_[0-9a-f]{8}\w*\(.*\{', lines[i]):
            i -= 1
        if i < 0:
            continue
        name = re.search(r'\b((fn|stub)_([0-9a-f]{8})\w*)\(', lines[i])
        if name.group(2) == 'fn':
            out.add(int(name.group(3), 16))
            continue
        at = None
        for line in lines:
            d = re.match(r'\S.*\bfn_([0-9a-f]{8})\(.*\{$', line)
            at = int(d.group(1), 16) if d else at
            if at is not None and not d and re.search(rf'\b{name.group(1)}\b', line):
                out.add(at)
    return out


def prototype(line, at):
    """Whether the parameter list that starts at `at` ends in `;`: a prototype with more code after it."""
    depth = 1
    while depth and at < len(line):
        depth += {'(': 1, ')': -1}.get(line[at], 0)
        at += 1
    return depth == 0 and line[at:].lstrip().startswith((';', ','))


def main():
    global WHY
    if '--why' in sys.argv:
        # Only report why functions with loops fail to lift; write nothing.
        from collections import Counter
        WHY = Counter()
        why_bytes = Counter()
        orig, functions = Original(), load_functions()
        arity = arity_finder(orig, functions)
        for address, size in sorted(functions.items()):
            if size // 4 > MAX_WORDS:
                continue
            words = struct.unpack(f'>{size // 4}I', orig.read(address, size))
            if any(w >> 26 == 16 and s16(w & 0xFFFC) <= 0 for w in words):
                before = Counter(WHY)
                lift(address, words, arity)
                for reason in WHY - before:
                    why_bytes[reason] += size
        print(' count    bytes  reason')
        for reason, n in WHY.most_common(25):
            print(f'{n:6d} {why_bytes[reason]:8d}  {reason}')
        return
    if '--one' in sys.argv:
        # Print one function's lifted source (for experiments); write nothing.
        address = int(sys.argv[sys.argv.index('--one') + 1], 16)
        orig, functions = Original(), load_functions()
        arity = arity_finder(orig, functions)
        size = functions[address]
        from collections import Counter
        WHY = Counter()
        result = lift(address, struct.unpack(f'>{size // 4}I', orig.read(address, size)), arity)
        if result is None:
            print('not lifted:', ', '.join(WHY) or 'nothing to lift')
            return
        decls, code, calls = result
        if '--file' in sys.argv:          # a whole compilable file (for tools/try.py)
            print(file_text([], calls, [(address, decls, code)]), end='')
        else:
            print('\n'.join(decls) + '\n' + code)
        return
    prune = set()
    pruned_path = BUILD / 'lift_pruned.txt'
    if '--prune' in sys.argv or '--prune-errors' in sys.argv:
        # --prune drops what does not match; --prune-errors only what does not
        # compile (so every near-miss stays visible to tools/permute.py).
        flag = '--prune' if '--prune' in sys.argv else '--prune-errors'
        log = Path(sys.argv[sys.argv.index(flag) + 1]).read_text(encoding='utf-8', errors='replace')
        prune = set()
        if flag == '--prune':
            prune = {int(m.group(1), 16) for m in re.finditer(r'^([0-9a-f]{8}) +[\d.]+% (?!MATCH)', log, re.M)}
        for block in re.split(r'^warning: ', log, flags=re.M):
            if 'compile failed' not in block.split('\n', 1)[0]:
                continue
            named = {int(m, 16) for m in re.findall(r"In function '[^']*\bfn_([0-9a-f]{8})\(", block)}
            if not named:
                path = ROOT / block.split(':', 1)[0].replace('\\', '/')
                if path.exists():
                    named = blamed(path.read_text(encoding='utf-8'), block)
                if path.exists() and not named:
                    named = {int(m, 16) for m in re.findall(r'^\S.* fn_([0-9a-f]{8})\(', path.read_text(encoding='utf-8'), re.M)}
            prune |= named
        if pruned_path.exists():
            prune |= {int(x, 16) for x in pruned_path.read_text().split()}
        pruned_path.write_text('\n'.join(f'{a:08x}' for a in sorted(prune)) + '\n')
    elif pruned_path.exists():
        pruned_path.unlink()
    orig, functions = Original(), load_functions()
    units = load_units()
    starts = [u[1] for u in units]
    elsewhere = set()
    for src in (ROOT / 'src').rglob('*.c*'):
        if 'lift' not in src.parts:
            # Definitions only: fn_<address>( on a line in column 0 that is not
            # a prototype (those end in ");").
            for line in src.read_text(encoding='utf-8').splitlines():
                m = re.match(r'[^\s{};=#][^{};=]*?\bfn_([0-9a-f]{8})\(', line)    # not a call in a one-line struct or macro
                if m and not line.rstrip().endswith(');') and not prototype(line, m.end()):
                    elsewhere.add(int(m.group(1), 16))
    for extra in ('symbols_cls.txt', 'symbols_hk.txt'):                           # functions matched as C++ classes
        path = ROOT / 'config' / extra
        if path.exists():
            elsewhere |= {int(l.split()[0], 16) for l in path.read_text().splitlines() if l and not l.startswith('#')}
    elsewhere |= {int(l.split()[0], 16) for l in (ROOT / 'config' / 'symbols_gen.txt').read_text().splitlines()
                  if l and not l.startswith('#')}
    elsewhere |= {int(l.split()[0], 16) for l in (ROOT / 'config' / 'symbols.txt').read_text().splitlines()
                  if l.split('#', 1)[0].strip()}
    arity = arity_finder(orig, functions)
    by_unit = defaultdict(list)
    todo = [a for a, size in sorted(functions.items())
            if a not in elsewhere and a not in prune and size // 4 <= MAX_WORDS]
    # One worker per CPU: lifting is plain Python and independent per function.
    import multiprocessing, os
    with multiprocessing.Pool(JOBS, initializer=_worker_init) as pool:
        results = list(pool.imap(_lift_one, todo, chunksize=32))
    for address, result in results:
        if result is None:
            continue
        i = bisect.bisect_right(starts, address) - 1
        if 0 <= i and address < units[i][2]:
            by_unit[units[i][0]].append((address,) + result)
    for old in OUT.glob('*.cpp'):
        old.unlink()
    OUT.mkdir(parents=True, exist_ok=True)
    total = 0
    for unit, items in by_unit.items():
        # A function and one it calls cannot both be kept: the call would need
        # the callee's real signature, not a placeholder's. Callees win (they
        # are leaves more often); a caller whose callee was dropped is fine.
        # Every function is kept: one that calls another function of the file
        # calls a placeholder stub_ (a different name), and call targets are
        # masked relocations anyway.
        callees, keep, kept = {}, [], set()
        defined = {a for a, *_ in items}
        for address, decls, code, calls in items:
            # A callee another function of the file declares differently gets
            # an alias declaration (its name is a masked relocation); so does
            # an external call to a function this file defines.
            for t, c in list(calls.items()):
                if (t in callees and callees[t] != c) or (not c[2] and isinstance(t, int) and t in defined):
                    base, k = callee_address(t), 2
                    while callees.get((base, k), c) != c or (base, k) in calls:
                        k += 1
                    code = re.sub(rf'\b{callee_name(t, c[2])}\(', f'{callee_name((base, k), c[2])}(', code)
                    del calls[t]
                    calls[(base, k)] = c
            callees.update(calls)
            keep.append((address, decls, code))
            kept.add(address)
        keep.sort(key=lambda k: k[0])                    # address order in the file
        if not keep:
            continue
        header = ['// Generated by tools/lift.py from the original machine code: straight-line',
                  f'// functions of unit {unit}. Each one compiles to the original bytes.']
        (OUT / f'{short_name(unit)}.cpp').write_text(file_text(header, callees, keep), encoding='utf-8', newline='\n')
        total += len(keep)
    print(f'{total} functions lifted' + (f' ({len(prune)} pruned so far)' if prune else ''))


if __name__ == '__main__':
    main()
