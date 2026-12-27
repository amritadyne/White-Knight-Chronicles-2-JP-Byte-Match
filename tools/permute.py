"""Find statement orders that match: for lifted functions that compile but
do not match, try other orders of each run of consecutive assignments,
compile every variant and keep the first one that matches. GCC schedules
stores by its own rules, so the source order that reproduces the original
is often not the order the instructions appear in.

    python tools/permute.py build/check_unpruned.log   # writes src/perm/

The log must come from a check of unpruned lifter output (every lifted
function compiled), e.g. "rm build/lift_pruned.txt; lift.py; check.py -v".
Matched functions go to src/perm/<unit>.cpp; tools/lift.py then leaves them
alone. Existing src/perm files are kept and extended.
"""
import bisect
import fnmatch
import hashlib
import itertools
import multiprocessing
import os
import re
import shutil
import struct
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import _compiler_digest, _headers_digest, compare, compile_texts, reloc_masks
from common import JOBS
from common import BUILD, CFLAGS, ROOT, Object, Original, load_flags, load_functions, load_units
from lift import _call_spans, callee_name, EXTERN_PURE, EXTERN_NOTHROW, SIZES, arity_finder, fewer_args, file_text, int_args, wide_params, pointer_params, typed_results, u32_objects, u32_voids, wide_returns, wide_tests, builtin_calls, wide_passes, short_args, lift, may_throw, passed_results, short_name, unread_results

PERM = ROOT / 'src' / 'perm'
WORK = BUILD / 'perm'
MAX_WORDS = 200         # functions up to this many instructions
BIG_FUZZY = 5.0         # larger functions: only the few cheap forms, and only if this close (a layout difference keeps the score low)
MAX_VARIANTS = 720      # orders tried per function (every order of a run of 6)
MAX_EXTRAS = 150        # other forms (and a few orders of each) per function
CHUNK = 400             # functions whose variants are compiled together
MAX_COMPOSITES = 40     # pairs of whole-function transforms per function
ONLY_ORDERS = int(os.environ.get('WKC2_PERM_ONLY_ORDERS', '24'))   # reorders of each form with WKC2_PERM_ONLY
DECL_FORMS = {'float_zeros'}                     # forms taking (decls, code), returning [(decls, code)]
ONLY = [n for n in os.environ.get('WKC2_PERM_ONLY', '').split(',') if n]   # restrict to these forms
ASSIGN = re.compile(r'^(\s+)(?!return\b)[^\s].* = .*;$')


def runs(lines):
    """[(start, end)] of runs of two or more consecutive assignments with the
    same indentation. Calls stay where they are."""
    out, i = [], 0
    while i < len(lines):
        m = ASSIGN.match(lines[i])
        if not m or re.search(r'\b(fn|stub)_[0-9a-f]{8}\(|->vf\d', lines[i]):
            i += 1
            continue
        j = i + 1
        while j < len(lines) and ASSIGN.match(lines[j]) and ASSIGN.match(lines[j]).group(1) == m.group(1) \
                and not re.search(r'\b(fn|stub)_[0-9a-f]{8}\(|->vf\d', lines[j]):
            j += 1
        if j - i >= 2:
            out.append((i, j))
        i = j
    return out


def orders(n):
    """Orders of a run of n statements to try: all of them for short runs,
    else reversal, adjacent swaps and rotations."""
    if n <= 6:
        return list(itertools.permutations(range(n)))
    base = list(range(n))
    out = [tuple(base), tuple(reversed(base))]
    for k in range(n - 1):
        o = base[:]
        o[k], o[k + 1] = o[k + 1], o[k]
        out.append(tuple(o))
    for k in range(1, n):
        out.append(tuple(base[k:] + base[:k]))
    return list(dict.fromkeys(out))


def reorders(code):
    """Other statement orders of a lifted function's code."""
    lines = code.split('\n')
    spans = runs(lines)
    if not spans:
        return []
    choices = [orders(e - s) for s, e in spans]
    out = []
    for combo in itertools.product(*choices):
        if all(o == tuple(range(len(o))) for o in combo):
            continue                                     # the order already tried
        new = lines[:]
        for (s, e), o in zip(spans, combo):
            new[s:e] = [lines[s + k] for k in o]
        out.append('\n'.join(new))
        if len(out) >= MAX_VARIANTS:
            break
    return out


def if_blocks(lines):
    """[(if line, else line or None, closing line)] for every if statement."""
    out = []
    for i, line in enumerate(lines):
        m = re.match(r'^(\s*)if \((.*)\) \{$', line)
        if not m:
            continue
        pad, other = m.group(1), None
        for j in range(i + 1, len(lines)):
            if lines[j] == pad + '} else {':
                other = j
            elif lines[j] == pad + '}':
                out.append((i, other, j))
                break
            elif lines[j].startswith(pad + '}'):
                break                                    # else if: left alone
    return out


def invert(lines, block):
    """if (c) { A } else { B }  ->  if (!(c)) { B } else { A }."""
    i, other, end = block
    m = re.match(r'^(\s*)if \((.*)\) \{$', lines[i])
    pad, cond = m.group(1), m.group(2)
    then = lines[i + 1:other if other is not None else end]
    els = lines[other + 1:end] if other is not None else []
    new = [f'{pad}if (!({cond})) {{'] + els
    if then:
        new += [f'{pad}}} else {{'] + then
    return lines[:i] + new + [f'{pad}}}'] + lines[end + 1:]


def flips(code):
    """The code with each if/else inverted, one at a time and all together.
    Which branch GCC lays out first follows the source."""
    lines = code.split('\n')
    blocks = if_blocks(lines)
    out = []
    for block in blocks:
        out.append('\n'.join(invert(lines, block)))
    if len(blocks) > 1:
        new = lines
        for k in range(len(blocks)):                     # inverting can add a line: find the k-th if again
            new = invert(new, if_blocks(new)[k])
        out.append('\n'.join(new))
    return out


def early_returns(lines):
    """[(if line, closing line, end of rest)] for every 'if (c) { ...; return; }'
    with no else, followed by the rest of its enclosing block."""
    out = []
    for i, line in enumerate(lines):
        m = re.match(r'^(\s*)if \((.*)\) \{$', line)
        if not m or len(m.group(1)) < 4:
            continue
        pad = m.group(1)
        end = next((j for j in range(i + 1, len(lines)) if lines[j].startswith(pad + '}')), None)
        if end is None or lines[end] != pad + '}' or not re.match(r'^\s*return\b.*;$', lines[end - 1]) \
                or len(lines[end - 1]) - len(lines[end - 1].lstrip()) != len(pad) + 4:
            continue
        outer = pad[:-4] + '}'
        stop = next((j for j in range(end + 1, len(lines)) if lines[j].startswith(outer)), None)
        if stop is None or lines[stop] != outer or stop == end + 1:
            continue
        if any(len(l) - len(l.lstrip()) < len(pad) for l in lines[end + 1:stop] if l.strip()):
            continue
        out.append((i, end, stop))
    return out


def unreturn(lines, block):
    """if (c) { A; return; } B  ->  if (!(c)) { B } else { A; return; }:
    GCC lays out the then-branch of the source first, so an early return
    and an if/else give different code."""
    i, end, stop = block
    m = re.match(r'^(\s*)if \((.*)\) \{$', lines[i])
    pad, cond = m.group(1), m.group(2)
    rest = ['    ' + l if l.strip() else l for l in lines[end + 1:stop]]
    return lines[:i] + [f'{pad}if (!({cond})) {{'] + rest + [f'{pad}}} else {{'] + lines[i + 1:end] \
        + [f'{pad}}}'] + lines[stop:]


def tail_flips(code):
    """The code with each early-return if turned into an if/else, one at a
    time (outermost first) and all together."""
    lines = code.split('\n')
    blocks = early_returns(lines)
    out = ['\n'.join(unreturn(lines, b)) for b in blocks]
    new = lines
    for _ in range(8):
        found = early_returns(new)
        if not found:
            break
        new = unreturn(new, found[0])
    if len(blocks) > 1:
        out.append('\n'.join(new))
    return out

def shared_returns(code):
    """The code with a top-level 'if (c) { return R; }' whose R is also the
    function's last return turned into 'if (!(c)) { rest } return R;', each
    such if alone. The original then reaches its one 'return R' from both
    places (fn_00064c10: bne past the early li r3,-1, and the loop's exit
    branches back to it)."""
    lines = code.split('\n')
    if len(lines) < 4 or lines[-1] != '}' or not re.fullmatch(r'    return [^;]+;', lines[-2]):
        return []
    final = lines[-2].strip()
    out = []
    for i in range(1, len(lines) - 4):
        m = re.fullmatch(r'    if \((.*)\) \{', lines[i])
        if not m or lines[i + 1].strip() != final or lines[i + 2] != '    }':
            continue
        rest = lines[i + 3:-2]
        if not any(l.strip() for l in rest):
            continue
        nested = ['    ' + l if l.strip() else l for l in rest]
        out.append('\n'.join(lines[:i] + [f'    if (!({m.group(1)})) {{'] + nested + ['    }'] + lines[-2:]))
    return out[:4]


CONST_RETURN = re.compile(r'( +)return (\((?:int|u32|u8|s8|u16|s16|bool|void\*|float)\)\((?:-?(?:0x)?[0-9a-f]+|-?[0-9.]+f)\)|-?\d+|true|false);')


def goto_returns(code):
    """The code with a constant returned from two or more places reached
    by one `return` at the end (`goto rN;`, `rN: return K;`): the
    original's early returns of one value share a block that loads it
    (li r0,-1 in the return block, the other tests branching back to it;
    fn_0059fdf4), where separate returns get the load in each path. Each
    such constant alone, also with xor_compares."""
    lines = code.split('\n')
    if len(lines) < 4 or lines[-1] != '}':
        return []
    found = defaultdict(list)
    for i, l in enumerate(lines):
        m = CONST_RETURN.fullmatch(l)
        if m:
            found[m.group(2)].append(i)
    out = []
    for n, (value, idx) in enumerate(found.items()):
        # Early returns only: at least two inside blocks (deeper than the
        # function's own level); the last line's return is left alone.
        early = [i for i in idx if CONST_RETURN.fullmatch(lines[i]).group(1) != '    ' and i != len(lines) - 2]
        if len(early) < 2:
            continue
        new = list(lines)
        for i in early:
            ind = CONST_RETURN.fullmatch(lines[i]).group(1)
            new[i] = f'{ind}goto r{n};'
        new = new[:-1] + [f'r{n}:', f'    return {value};', '}']
        v = '\n'.join(new)
        out.append(v)
        out += xor_compares(v)
    return out


def float_returns(code, callees):
    """[(code, callees)]: a void function whose last statement is a call to
    a void callee made to return that call's result, as float, double and
    long long, the callee declared the same. The lifter sees no result
    when f1 or r3 passes through untouched, but the original then restores
    the link register before popping the frame (mtlr; addi r1 where ours
    has addi r1; mtlr: fn_00b56a18 returns a float getter's result)."""
    lines = code.split('\n')
    m = re.match(r'^void (fn_[0-9a-f]{8}\(.*)$', lines[0])
    if not m or len(lines) < 3 or lines[-1] != '}':
        return []
    n = re.fullmatch(r'    ((?:fn|stub)_[0-9a-f]{8}(?:_\d+)?)\((.*)\);', lines[-2])
    if not n:
        return []
    keys = [key for key, (_, _, local) in callees.items() if callee_name(key, local) == n.group(1)]
    if len(keys) != 1 or callees[keys[0]][0] != 'void':
        return []
    out = []
    for rtype in ('float', 'long long', 'double'):
        new = dict(callees)
        _, types, local = new[keys[0]]
        new[keys[0]] = (rtype, types, local)
        out.append(('\n'.join([f'{rtype} {m.group(1)}'] + lines[1:-2] + [f'    return {lines[-2].strip()}', '}']), new))
    return out


FMA = re.compile(r'(?:(?<=\()|(?<== ))([\w.>-]+ \* [\w.>-]+) \+ ([\w.>-]+)(?=[);]| [<>=!]=? )')


def fma_swaps(code):
    """The code with float multiply-adds written addend first, Z + X * Y
    for the lifter's X * Y + Z, all at once: GCC loads the operands in
    source order (fn_0049d298: lfs of f_c before f_1c)."""
    new = FMA.sub(r'\2 + \1', code)
    return [new] if new != code else []


ABS_HEAD = '((u32)((int)(-__builtin_abs((int)('


def abs_selects(code):
    """The code with GCC's branch-free select, ((u32)((int)(-abs(E)) >> 31)
    & M) + C, written as the conditional it came from, E == 0 ? C : C + M,
    all at once (fn_006ab668: a1 == 12 ? 72 : 120)."""
    out, i = code, 0
    while True:
        k = out.find(ABS_HEAD, i)
        if k < 0:
            break
        i = k + 1
        es = k + len(ABS_HEAD) - 1
        ee = _balanced(out, es)
        if ee is None:
            continue
        m = re.match(r'\)\) >> 31\) & (0x[0-9a-f]+|\d+)\) \+ (-?\d+)', out[ee:])
        if not m:
            continue
        mask = int(m.group(1), 0)
        mask = mask - (1 << 32) if mask >= 1 << 31 else mask
        c = int(m.group(2))
        new = f'(({out[es:ee]}) == 0 ? {c} : {c + mask})'
        out = out[:k] + new + out[ee + m.end():]
    return [out] if out != code else []


DIV_HEAD = '((unsigned long long)(u32)('
_DIV_TESTS = [0, 1, 2, 3, 7, 8, 55, 56, 57, 99, 100, 101, 65535, 65536, 0x7fffffff, 0x80000000,
              0xfffffffe, 0xffffffff] + [(k * 2654435761) & 0xffffffff for k in range(1, 400)]


def _divisor(magic, shift):
    """d with ((x >> shift) * magic) >> 32 == x // d for every test value, or None."""
    d = round((1 << (32 + shift)) / magic)
    if d < 2:
        return None
    if all((((x >> shift) * magic) >> 32) == x // d for x in _DIV_TESTS):
        return d
    return None


def magic_divides(code):
    """The code with GCC's division by a constant, the high word of a
    multiply by its reciprocal ((unsigned long long)(u32)((u32)(X) >> s)
    * M) >> 32, written as the division (u32)(X) / d, all at once: lifted
    as a 64-bit multiply GCC emits mulld and rldicl where the original has
    mulhwu and rlwinm (fn_001bc3a8: an index, a pointer difference / 56)."""
    out, i = code, 0
    while True:
        k = out.find(DIV_HEAD, i)
        if k < 0:
            break
        i = k + 1
        es = k + len(DIV_HEAD) - 1
        ee = _balanced(out, es)
        if ee is None:
            continue
        m = re.match(r' \* (\d+)u\) >> 32', out[ee:])
        if not m:
            continue
        expr, shift = out[es:ee], 0
        n = re.fullmatch(r'\(\(u32\)(\(.*\)) >> (\d+)\)', expr)
        if n and _balanced(n.group(1), 0) == len(n.group(1)):
            expr, shift = f'((u32){n.group(1)})', int(n.group(2))
        else:
            expr = f'((u32){expr})'
        d = _divisor(int(m.group(1)), shift)
        if d is None:
            continue
        out = out[:k] + f'({expr} / {d}u)' + out[ee + m.end():]
    return [out] if out != code else []


SIZEOF = {'u8': 1, 's8': 1, 'char': 1, 'bool': 1, 'u16': 2, 's16': 2, 'short': 2, 'u32': 4, 's32': 4,
          'int': 4, 'float': 4, 'void*': 4, 'u64': 8, 's64': 8, 'double': 8}


def _scaled_index(text):
    """(index, element size) of a lifted scaled index, or None:
    (u32)(I) << s, ((u32)(I) << s) & M, (int)((u32)(I) << a) +/- (int)((u32)(I) << b),
    (int)(I) * K, or a plain variable or member (size 1)."""
    t = text
    while t.startswith('(') and _balanced(t, 0) == len(t):
        t = t[1:-1]
    m = re.fullmatch(r'\(u32\)(\(.*\)) << (\d+)(?:\) & (?:0x[0-9a-f]+|\d+))?', t)
    if m and t.startswith('(u32)') and _balanced(m.group(1), 0) == len(m.group(1)):
        return m.group(1), 1 << int(m.group(2))
    m = re.fullmatch(r'\(\(u32\)(\(.*\)) << (\d+)\) & (?:0x[0-9a-f]+|\d+)', t)
    if m and _balanced(m.group(1), 0) == len(m.group(1)):
        return m.group(1), 1 << int(m.group(2))
    m = re.fullmatch(r'\(int\)\(\(u32\)(\(.*\)) << (\d+)\) ([-+]) \(int\)\(\(u32\)(\(.*\)) << (\d+)\)', t)
    if m and m.group(1) == m.group(4) and _balanced(m.group(1), 0) == len(m.group(1)):
        a, b = 1 << int(m.group(2)), 1 << int(m.group(5))
        return m.group(1), a + b if m.group(3) == '+' else a - b
    m = re.fullmatch(r'\(int\)(\(.*\)) \* (\d+)', t)
    if m and _balanced(m.group(1), 0) == len(m.group(1)):
        return m.group(1), int(m.group(2))
    if re.fullmatch(r'[\w.>-]+', t):
        return t, 1
    return None


EA_HEAD = re.compile(r'\(int\)\((a\d+)\) \+ \(int\)\(')


def _strip(t):
    while t.startswith('(') and _balanced(t, 0) == len(t):
        t = t[1:-1]
    return t


def _split_const(t):
    """(rest, constant) of 'rest + C', C a top-level integer, else (t, 0)."""
    t = _strip(t)
    m = re.search(r' \+ (-?\d+)$', t)
    if m:
        rest = t[:m.start()]
        depth = 0
        for ch in rest:
            depth += ch == '('
            depth -= ch == ')'
            if depth < 0:
                break
        if depth == 0:
            return rest, int(m.group(1))
    return t, 0


def element_addresses(code):
    """[(extra decls, code)] with element addresses of a member array,
    base + scaled index + constant, written as &((arr*)base)->e[i]: GCC
    then adds the base last (add r3,r8,r9 where ours folds it in first,
    fn_00212c78, a bounds-checked element of 48 bytes). With the index
    parameter declared u32 and without."""
    m0 = re.match(r'^(.*?\w+\()(.*?)(\)(?: throw\(\))? \{)$', code.split('\n', 1)[0])
    addr = re.search(r'fn_([0-9a-f]{8})', code).group(1)
    spans = []
    for m in EA_HEAD.finditer(code):
        start = m.end() - 1
        end = _balanced(code, start)
        if end is None:
            continue
        inner = code[start + 1:end - 1]
        total, rest = 0, inner
        for _ in range(3):
            rest, c = _split_const(rest)
            total += c
            if not c:
                break
        r = rest
        if r.startswith('(int)(') and _balanced(r, 5) == len(r):
            r = r[5:]
        si = _scaled_index(r)
        if si is None or si[1] < 2 or total < 0:
            continue
        idx, size = si
        spans.append((m.start(), end, m.group(1), idx, size, total))
    if not spans:
        return []
    extra, text, retype = [], code, set()
    for n, (s, e, base, idx, size, off) in enumerate(reversed(spans)):
        tag = f'earr_{addr}_{n}'
        extra.append(f'struct {tag} {{ char pad[{off}]; struct {{ char d[{size}]; }} e[1]; }};' if off else
                     f'struct {tag} {{ struct {{ char d[{size}]; }} e[1]; }};')
        text = text[:s] + f'(int)(&(({tag}*)({base}))->e[{idx}])' + text[e:]
        im = re.fullmatch(r'\(?(a\d+)\)?', idx)
        if im:
            retype.add(im.group(1))
    bases = {b for _, _, b, _, _, _ in spans}
    out = [(extra, text)]
    if not m0:
        return out
    first, body = text.split('\n', 1)
    ps = [p.strip() for p in m0.group(2).split(',')]

    def retyped(idx_u32, base_ptr):
        qs, b = [], body
        for p in ps:
            pm = re.fullmatch(r'int (a\d+)', p)
            if pm and idx_u32 and pm.group(1) in retype:
                p = f'u32 {pm.group(1)}'
            elif pm and base_ptr and pm.group(1) in bases:
                p = f'void* {pm.group(1)}'
                b = re.sub(rf'FIELD\((\w+(?: \w+)?\*?), \(int\)\({pm.group(1)}\) \+ ', rf'FIELD(\1, (char*)({pm.group(1)}) + ', b)
            qs.append(p)
        return '\n'.join([m0.group(1) + ', '.join(qs) + m0.group(3), b])
    for v in (retyped(True, False), retyped(True, True), retyped(False, True)):
        if v != text and all(v != x for _, x in out):
            out.append((extra, v))
    return out


def member_arrays(code):
    """[(new declarations, code)] for each split of the constant offset (see
    _member_arrays): the member at 0 in its record, and at every multiple
    of its size up to 32 bytes in, with the pad that much shorter. GCC
    splits a pad P and a member offset s as addi (P & ~15) + (s & ~15) and
    displacement (P & 15) + (s & 15), so the original's split fixes P and
    s (fn_005713d4: addi 29920 + 20 is P 29932, s 8; fn_00572220: addi
    28896 + 28 needs s < 16, P 28911, s 13)."""
    out, seen = [], set()
    codes = [code]
    inl = _inline_ptr_temps(code)
    if inl != code:
        codes.append(inl)
    for split, c in [(sp, c) for c in codes for sp in range(33)]:
        for extra, v in _member_arrays(c, split):
            key = '\n'.join(extra) + v
            if key not in seen:
                seen.add(key)
                out.append((extra, v))
    return out


def _inline_ptr_temps(code):
    """code with each void* temporary assigned once, vN = (void*)(E);, and
    read only as FIELD(T, vN, D), replaced by E at its reads (the address
    of a record member kept in a temporary: fn_005713f4)."""
    lines = code.split('\n')
    for i, line in enumerate(lines):
        m = re.fullmatch(r'(\s*)(v\d+) = \(void\*\)\((.*)\);', line)
        if not m:
            continue
        v, e = m.group(2), m.group(3)
        if _balanced('(' + e + ')', 0) != len(e) + 2:
            continue
        uses = [j for j, l in enumerate(lines) if j != i and re.search(rf'\b{v}\b', l)]
        decl = [j for j in uses if re.fullmatch(rf'\s*void\* {v};', lines[j])]
        reads = [j for j in uses if j not in decl]
        if len(decl) != 1 or not reads or any(j < i for j in reads):
            continue
        if any(re.search(rf'\b{v}\b(?!, -?\d+\))', re.sub(rf'FIELD\([\w*]+, {v}, -?\d+\)', '', lines[j])) for j in reads):
            continue
        for j in reads:
            lines[j] = re.sub(rf'(FIELD\([\w*]+, ){v}(, -?\d+\))', lambda mm: mm.group(1) + e + mm.group(2), lines[j])
        return _inline_ptr_temps('\n'.join(l for j, l in enumerate(lines) if j not in (i, decl[0])))
    return code


def _member_arrays(code, split=0):
    """[(new declarations, code)]: a member of a record in an array inside an
    object, FIELD(T, (int)(B) + (int)(S + C), D) with S an index scaled by
    the record size k, written as a subscript of a member array at C + D,
    ((marr*)(B))->arr[i].v: GCC then computes the int index with the high
    part of the offset, sign-extends it and adds the base as a 64-bit
    address (addi; extsw; add; and the low four bits of the offset left as
    the displacement), where integer arithmetic gives add; clrldi
    (fn_000737dc, fn_0056febc, fn_0057064c, fn_004c6ec0). All at once."""
    header = code.split('\n', 1)[0]
    address = re.search(r'\bfn_([0-9a-f]{8})\(', header).group(1)
    out, i, decls, params = code, 0, [], set()
    while True:
        k = out.find('FIELD(', i)
        if k < 0:
            break
        i = k + 1
        end = _balanced(out, k + 5)
        if end is None:
            continue
        m = re.match(r'FIELD\(([\w*]+), \((?:int|char\*)\)', out[k:end])
        if not m or m.group(1) not in SIZEOF:
            continue
        bs = k + m.end()                                  # the '(' of (B), or a bare name
        if out[bs] == '(':
            be = _balanced(out, bs)
            base = out[bs + 1:be - 1] if be else None
        else:
            n = re.match(r'\w+(?:->\w+|\.\w+)*', out[bs:])
            be = bs + n.end() if n else None
            base = n.group(0) if n else None
        if be is None or not out.startswith(' + (int)(', be):
            continue
        xs = be + len(' + (int)')
        xe = _balanced(out, xs)
        if xe is None:
            continue
        tail = re.fullmatch(r', (-?\d+)\)', out[xe:end])
        inner = re.fullmatch(r'\((.*) \+ (-?\d+)\)', out[xs:xe])
        if not tail or not inner:
            continue
        scaled = _scaled_index(inner.group(1))
        size = SIZEOF[m.group(1)]
        off = int(inner.group(2)) + int(tail.group(1))
        if scaled is None or scaled[1] < size or off < 0:
            continue
        index, stride = scaled
        name = f'marr_{address}_{len(decls)}'
        sp = split if split and split <= off and split + size <= stride and split % size == 0 else 0
        if split and not sp:
            return []
        rest = f' char rest[{stride - size - sp}];' if stride > size + sp else ''
        lead = f' char x_[{sp}];' if sp else ''
        decls.append(f'struct {name} {{ char pad[{off - sp}]; struct {{{lead} {m.group(1)} v;{rest} }} arr[1]; }};'
                     if off - sp else f'struct {name} {{ struct {{{lead} {m.group(1)} v;{rest} }} arr[1]; }};')
        if re.fullmatch(r'a\d+', base):
            params.add(base)
        new = f'((({name}*)({base}))->arr[{index}].v)'
        out = out[:k] + new + out[end:]
        i = k + len(new)
    if not decls:
        return []
    # An int parameter used as the base taken as a pointer: an int converted
    # to one is zero-extended first (fn_000c4b8c).
    first, body = out.split('\n', 1)
    for a in params:
        first = re.sub(rf'\bint {a}\b', f'void* {a}', first)
    return [(decls, f'{first}\n{body}')]



MB_SKIP = re.compile(r'^\s*(?:\}|while\b|for\b|do\b|else\b|case\b|default\b|\w+:)')
MB_ASSIGN = re.compile(r'^\s*([avt]\d+)\s*(?:=[^=]|\+\+|--|[-+*/|&^]=|<<=|>>=)')


def member_bases(code):
    """[(new declarations, code)]: accesses FIELD(T, B + K, D) at a constant
    K past a computed base B, read through a pointer taken first as the
    address of a member at K, char* pN = ((mb*)(B))->m; FIELD(T, pN, D).
    GCC then adds K to the 32-bit base before zero-extending it (add; addi;
    clrldi; stfs 0/4/8), where the lifted form folds K into each
    displacement after the clrldi (fn_00570f1c: a float triple at 1424 in
    44-byte records, fn_00aff868). As lifted, and with each run of
    accesses through one pointer in offset order."""
    lines = code.split('\n')
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', lines[0])
    if not m0:
        return []
    address = m0.group(1)
    decls, out, active, keys = [], [lines[0]], {}, {}
    for line in lines[1:]:
        ind = len(line) - len(line.lstrip())
        for key in [k for k, (_, kind) in active.items() if ind < kind]:
            del active[key]
        new, i, pre = line, 0, []
        if 'FIELD(' in line and not MB_SKIP.match(line):
            while True:
                k = new.find('FIELD(', i)
                if k < 0:
                    break
                i = k + 1
                args = _args_at(new, k + 5)
                if args is None or len(args) != 3:
                    continue
                base = new[args[1][0]:args[1][1]].strip()
                if 'FIELD(' in base or 'fn_' in base or '?' in base:
                    continue
                rest, off = _split_const(base)
                if off <= 0 or off > 0x7fff or re.fullmatch(r'\(?\w+\)?', rest) \
                        or re.fullmatch(r'\(char\*\)\(?\w+\)?', rest):
                    continue
                key = (rest, off)
                if key not in active:
                    name = f'pb{len(decls)}'
                    tag = f'mb_{address}_{len(decls)}'
                    decls.append(f'struct {tag} {{ char pad[{off}]; char m[1]; }};')
                    pre.append(' ' * ind + f'char* {name} = (({tag}*)({rest}))->m;')
                    active[key] = (name, ind)
                    keys[name] = key
                name = active[key][0]
                new = new[:args[1][0]] + ' ' + name + new[args[1][1]:]
                i = args[1][0] + len(name) + 1
        out += pre + [new]
        a = MB_ASSIGN.match(line)
        if a:
            for key in [k for k in active if re.search(rf'\b{a.group(1)}\b', k[0])]:
                del active[key]
    if not decls:
        return []
    text = '\n'.join(out)
    result = [(decls, text)]
    # Runs of statements reaching one pointer, put in offset order.
    use = re.compile(r'FIELD\([^,]+, (pb\d+), (-?\d+)\)')
    ls, srt, j = text.split('\n'), [], 0
    while j < len(ls):
        m = use.search(ls[j])
        k = j
        while m and k < len(ls):
            n = use.search(ls[k])
            if not n or n.group(1) != m.group(1) or ls[k].lstrip().startswith(('if', 'return')) \
                    or len(use.findall(ls[k])) != 1:
                break
            k += 1
        if k - j >= 2:
            srt += sorted(ls[j:k], key=lambda l: int(use.search(l).group(2)))
            j = k
        else:
            srt.append(ls[j])
            j += 1
    s = '\n'.join(srt)
    if s != text:
        result.append((decls, s))
    return result


def member_addrs(code, cast='void*'):
    """[(new declarations, code)]: pointer arguments and values
    (void*)(B + K), K a constant past a computed base B, written as the
    address of a member at K, (void*)((mb*)(B))->m: the addi then stays
    after the add of the base inside a loop (fn_00148078:
    f(&a0->arr[i]) with 16-byte elements at 20, where the lifted form
    hoists a0 + 20 out of the loop). All at once."""
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    if not m0:
        return []
    address = m0.group(1)
    out, i, decls = code, code.find('\n'), []
    while True:
        k = out.find(f'({cast})((', i)
        if k < 0:
            break
        i = k + 1
        n = len(cast) + 2
        end = _balanced(out, k + n)
        if end is None:
            continue
        rest, off = _split_const(out[k + n + 1:end - 1])
        if off <= 0 or off > 0x7fff or 'fn_' in rest or re.fullmatch(r'\(?\w+\)?', rest) \
                or re.fullmatch(r'\(char\*\)\(?\w+\)?', rest) or rest.startswith('&'):
            continue
        tag = f'ma_{address}_{len(decls)}'
        decls.append(f'struct {tag} {{ char pad[{off}]; char m[1]; }};')
        new = f'({cast})((({tag}*)({rest}))->m)'
        out = out[:k] + new + out[end:]
        i = k + len(new)
    return [(decls, out)] if decls else []


IL_INIT = re.compile(r'^ +(v\d+) = \(int\)\((?:\(char\*\))?(a\d+)(?: \+ (\d+))?\);$')
IL_INIT_F = re.compile(r'^ +(v\d+) = \(int\)\(\(&(a\d+)->f_([0-9a-f]+)\)\);$')


IL_FAILS = []


def _il_fail(why):
    IL_FAILS.append(why)
    return []


def int_index_loops(code):
    """[(new declarations, code)]: int pointers stepped through a counted
    loop from a parameter (v = (int)(a0 + 48); for (i = 0; i < N; i++)
    { f((void*)(v)); FIELD(u8, w, 0) = 1; v = (int)((char*)v + 76); ... })
    written as an array of records indexed by the counter, &a0->e[i] and
    a0->e[i].f_48: GCC then keeps a 64-bit pointer per member and stores
    through it without a clrldi (fn_008898d8 and a family of 112-byte
    copies). indexed_loops does this for void* pointers into a typed
    struct; here the base is an int or any parameter. With the parameter
    declared a pointer to the new struct (when nothing else reads it), and
    cast at each use."""
    lines = code.split('\n')
    m0 = re.match(r'^(.*?\bfn_([0-9a-f]{8})\()(.*?)(\)(?: throw\(\))? \{)$', lines[0])
    if not m0:
        return _il_fail(1)
    address = m0.group(2)
    params = {p.split()[-1].lstrip('*'): p for p in (q.strip() for q in m0.group(3).split(',')) if p}
    h, structs, plan = 0, [], []
    while h < len(lines):
        m = LOOP_HEAD.match(lines[h])
        if not m:
            h += 1
            continue
        ind, iv, count = m.group(1), m.group(2), int(m.group(3))
        e = next((k for k in range(h + 1, len(lines)) if lines[k] == ind + '}'), None)
        if e is None:
            return _il_fail(2)
        steps, k = {}, e - 1
        while k > h:
            sm = re.fullmatch(rf'{ind}    (v\d+) = \(int\)\(\(char\*\)\1 \+ (\d+)\);', lines[k])
            if not sm:
                break
            steps[sm.group(1)] = (int(sm.group(2)), k)
            k -= 1
        if not steps or any(re.match(rf'^ +{iv} = ', l) for l in lines[h + 1:]):
            h = e + 1
            continue
        groups, drop = {}, set()
        for var, (stride, si_) in steps.items():
            sets = [i for i, l in enumerate(lines) if re.match(rf'^ +{var} = ', l)]
            inits = [i for i in sets if i < h]
            if len(inits) != 1 or len(sets) != 2:
                return _il_fail(3)
            im = IL_INIT.match(lines[inits[0]])
            if im:
                base, off = im.group(2), int(im.group(3) or 0)
            else:
                im = IL_INIT_F.match(lines[inits[0]])
                if not im:
                    return _il_fail(4)
                base, off = im.group(2), int(im.group(3), 16)
            if base not in params:
                return _il_fail(5)
            groups.setdefault((base, stride), []).append((var, off))
            drop |= {inits[0], si_}
        plan.append((h, e, iv, count, groups, drop))
        h = e + 1
    if not plan:
        return _il_fail(6)
    text_lines = list(lines)
    decls, bases = [], {}
    drop_all = set()
    for h, e, iv, count, groups, drop in plan:
        drop_all |= drop
        for (base, stride), members in groups.items():
            low = min(off for _, off in members)
            n = len(decls) // 2
            etag, otag = f'ile_{address}_{n}', f'ilo_{address}_{n}'
            fields = {}
            ref = f'@{base}@'                           # the base, filled in per variant
            for var, off in members:
                rel = off - low

                def access(fm, rel=rel):
                    r = rel + int(fm.group(2) or 0) + int(fm.group(3))
                    if fields.setdefault(r, fm.group(1)) != fm.group(1):
                        raise ValueError
                    return f'{ref}->e[{iv}].f_{r:x}'

                def plain(pm, rel=rel):
                    if rel == 0:
                        return f'(&{ref}->e[{iv}])'
                    if fields.setdefault(rel, 'char m') != 'char m':
                        raise ValueError
                    return f'({ref}->e[{iv}].f_{rel:x})'
                for i in range(h + 1, e):
                    if i in drop:
                        continue
                    l = text_lines[i]
                    try:
                        l = re.sub(rf'FIELD\(([\w ]+\*?), (?:\(char\*\){var} \+ (-?\d+)|{var}), (-?\d+)\)', access, l)
                        l = re.sub(rf'\(void\*\)\({var}\)', lambda pm: '(void*)' + plain(pm), l)
                        l = re.sub(rf'\b{var}\b', lambda pm: f'((int){plain(pm)})', l)
                    except ValueError:
                        return _il_fail(7)
                    text_lines[i] = l
                if any(re.search(rf'\b{var}\b', text_lines[i]) for i in range(len(text_lines))
                       if i not in drop_all and not (h < i < e) and i != 0
                       and not re.fullmatch(rf'    int {var};', text_lines[i])):
                    return _il_fail(8)                            # read after the loop
            pos, rec = 0, []
            for r in sorted(fields):
                if r < pos:
                    return _il_fail(9)
                if r > pos:
                    rec.append(f'char pad_{pos:x}[{r - pos}];')
                ty = fields[r]
                rec.append(f'char f_{r:x}[1];' if ty == 'char m' else f'{ty} f_{r:x};')
                pos = r + (1 if ty == 'char m' else _field_size(ty))
            if pos > stride:
                return _il_fail(10)
            if pos < stride:
                rec.append(f'char pad_{pos:x}[{stride - pos}];')
            decls.append(f'struct {etag} {{ {" ".join(rec)} }};')
            decls.append(f'struct {otag} {{ {f"char pad[{low}]; " if low else ""}{etag} e[{count}]; }};')
            if base in bases and bases[base] != otag:
                return _il_fail(11)
            bases[base] = otag
    body = [l for i, l in enumerate(text_lines) if i not in drop_all
            and not any(re.fullmatch(rf'    int {v};', l) for p in plan for g in p[4].values() for v, _ in g)]
    text = '\n'.join(body[1:])
    out = []
    cast = text
    for b, t in bases.items():
        cast = cast.replace(f'@{b}@', f'(({t}*)({b}))')
    out.append((decls, body[0] + '\n' + cast))
    # The parameter declared a pointer to the record struct, if nothing
    # else reads it.
    rest = text
    for b in bases:
        rest = rest.replace(f'@{b}@', '')
    if not any(re.search(rf'\b{b}\b', rest) for b in bases):
        first = body[0]
        for b, t in bases.items():
            first = first.replace(params[b], f'{t}* {b}')
        typed = text
        for b in bases:
            typed = typed.replace(f'@{b}@', b)
        out.append((decls, first + '\n' + typed))
    return out


IL2_FOR = re.compile(r'^( +)for \((v\d+) = 0; .*; \2\+\+\) \{$')
IL2_STEP = re.compile(r'^ +(v\d+) = \((int|u32|void\*)\)\(\(char\*\)\1 \+ (\d+)\);$')
IL2_BASE = r'(a\d+|t\d+|v\d+|a\d+->f_[0-9a-f]+|\(&g_[0-9a-f]{8}_\d+\)->f_[0-9a-f]+)'
IL2_INITS = [
    (re.compile(rf'^ +(v\d+) = \((?:int|u32|void\*)\)\({IL2_BASE}\);$'), lambda m: 0),
    (re.compile(rf'^ +(v\d+) = \((?:int|u32|void\*)\)\((?:\(char\*\))?{IL2_BASE} \+ (\d+)\);$'), lambda m: int(m.group(3))),
    (re.compile(rf'^ +(v\d+) = \((?:int|u32|void\*)\)\(\(&{IL2_BASE}->f_([0-9a-f]+)\)\);$'), lambda m: int(m.group(3), 16)),
]


def _il2_init(line):
    for pat, off in IL2_INITS:
        m = pat.match(line)
        if m:
            return m.group(1), m.group(2), off(m)
    return None


def index_loops(code):
    """[(new declarations, code)]: int_index_loops widened. Pointers (int,
    u32 or void*) stepped once per iteration of a counted loop, a
    for (i = 0; ...; i++) with any bound or a do { } while with a counter
    from 0 stepped by 1, starting from a parameter, a temporary or a member
    (plus a constant), written as subscripts of a record array:
    ((O*)(B))->e[i].f_R, through a local O* taken before the loop, and
    with the parameter declared O* when nothing else reads it. A pointer
    still read after the loop keeps its own steps. Uses must come before
    the step (and, in a do loop, before the counter's)."""
    lines = code.split('\n')
    m0 = re.match(r'^(.*?\bfn_([0-9a-f]{8})\()(.*?)(\)(?: throw\(\))? \{)$', lines[0])
    if not m0:
        return []
    address = m0.group(2)
    params = {p.split()[-1].lstrip('*'): p for p in (q.strip() for q in m0.group(3).split(',')) if p}
    assigns = lambda v: [i for i, l in enumerate(lines) if re.match(rf'^ +{v} = ', l)]
    loops = []
    for h, l in enumerate(lines):
        m = IL2_FOR.match(l)
        if m:
            ind = m.group(1)
            e = next((k for k in range(h + 1, len(lines)) if lines[k] == ind + '}'), None)
            if e is None or any(re.match(rf'^ +{m.group(2)} = ', x) for x in lines[h + 1:e]):
                continue
            loops.append((h, e, ind, m.group(2), e))
            continue
        m = re.match(r'^( +)do \{$', l)
        if m:
            ind = m.group(1)
            e = next((k for k in range(h + 1, len(lines)) if lines[k].startswith(ind + '} while (')), None)
            if e is None:
                continue
            cnt = None
            for k in range(h + 1, e):
                cm = re.fullmatch(rf'{ind}    (v\d+) = \(\w+\)\((?:\(char\*\))?\1 \+ 1\);', lines[k])
                if cm:
                    c = cm.group(1)
                    sets = [i for i in assigns(c) if not h < i < e or i == k]
                    pre = [i for i in assigns(c) if i < h]
                    if [i for i in assigns(c) if h < i < e] == [k] and pre \
                            and re.fullmatch(rf' +{c} = \(\w+\)\(0\);', lines[pre[-1]]):
                        cnt = (c, k)
                        break
            if cnt:
                loops.append((h, e, ind, cnt[0], cnt[1]))
    if not loops:
        return []
    decls, groups_all, edits, keep = [], [], {}, set()
    for h, e, ind, iv, iv_line in loops:
        groups = {}
        for k in range(h + 1, e):
            sm = IL2_STEP.match(lines[k])
            if not sm or not lines[k].startswith(ind + '    v') or lines[k][len(ind) + 4] == ' ':
                continue
            var, stride = sm.group(1), int(sm.group(3))
            if var == iv or k > iv_line and iv_line != e:
                continue
            inside = [i for i in assigns(var) if h < i < e]
            before = [i for i in assigns(var) if i < h]
            if inside != [k] or not before:
                continue
            init = _il2_init(lines[before[-1]])
            if init is None:
                continue
            _, base, off = init
            bvar = re.match(r'\(?&?(\w+)', base).group(1)
            if any(re.match(rf'^ +{bvar} = ', x) for x in lines[before[-1] + 1:e]):
                continue
            uses = [i for i in range(h + 1, e) if i != k and re.search(rf'\b{var}\b', lines[i])]
            if not uses or max(uses) > k:
                continue
            after = any(re.search(rf'\b{var}\b', x) for x in lines[e + 1:])
            later_sets = [i for i in assigns(var) if i > e]
            groups.setdefault((base, stride), []).append((var, off, k, before[-1], after or bool(later_sets)))
        for (base, stride), members in groups.items():
            n = len(decls) // 2
            etag, otag = f'ixe_{address}_{n}', f'ixo_{address}_{n}'
            low = min(off for _, off, _, _, _ in members)
            fields = {}
            ref = f'@{n}@'
            local_edits = {}
            try:
                for var, off, k, ini, after in members:
                    rel = off - low

                    def access(fm, rel=rel):
                        r = rel + int(fm.group(2) or 0) + int(fm.group(3))
                        if fields.setdefault(r, fm.group(1)) != fm.group(1):
                            raise ValueError
                        return f'{ref}->e[{iv}].f_{r:x}'

                    def plain(rel=rel):
                        if rel == 0:
                            return f'(&{ref}->e[{iv}])'
                        if fields.setdefault(rel, 'char m') != 'char m':
                            raise ValueError
                        return f'({ref}->e[{iv}].f_{rel:x})'
                    for i in range(h + 1, k):
                        x = local_edits.get(i, edits.get(i, lines[i]))
                        if not re.search(rf'\b{var}\b', x):
                            continue
                        x = re.sub(rf'FIELD\(([\w ]+\*?), (?:\(char\*\){var} \+ (-?\d+)|{var}), (-?\d+)\)', access, x)
                        x = re.sub(rf'\(void\*\)\({var}\)', lambda pm: '(void*)' + plain(), x)
                        x = re.sub(rf'\b{var}\b', lambda pm: f'((int){plain()})', x)
                        local_edits[i] = x
                    if after:
                        keep.add(var)
            except ValueError:
                continue
            pos, rec = 0, []
            ok = True
            for r in sorted(fields):
                if r < pos:
                    ok = False
                    break
                if r > pos:
                    rec.append(f'char pad_{pos:x}[{r - pos}];')
                ty = fields[r]
                rec.append(f'char f_{r:x}[1];' if ty == 'char m' else f'{ty} f_{r:x};')
                pos = r + (1 if ty == 'char m' else _field_size(ty))
            if not ok or pos > stride or not fields and stride < 1:
                continue
            if pos < stride:
                rec.append(f'char pad_{pos:x}[{stride - pos}];')
            decls.append(f'struct {etag} {{ {" ".join(rec)} }};')
            decls.append(f'struct {otag} {{ {f"char pad[{low}]; " if low else ""}{etag} e[1]; }};')
            edits.update(local_edits)
            first_init = min(ini for _, _, _, ini, _ in members)
            groups_all.append((n, base, otag, members, first_init, iv, etag))
    if not groups_all:
        return []
    drop = set()
    for n, base, otag, members, *_ in groups_all:
        for var, off, k, ini, after in members:
            if var not in keep:
                drop |= {k, ini}
    dropped_vars = {var for _, _, _, ms, *_ in groups_all for var, *_ in ms if var not in keep}
    steps_at = {min(k for _, _, k, _, _ in ms): n for n, _, _, ms, *_ in groups_all}

    def build(mode):
        walk = mode.startswith('walk')
        out = []
        for i, l in enumerate(lines):
            pad = re.match(r'^ *', l).group(0)
            if walk and i in steps_at:
                out.append(pad + f'ixw{steps_at[i]}++;')
            elif i in drop:
                pass
            elif re.fullmatch(r'    (?:int|u32|void\*) (v\d+);', l) and l.split()[-1][:-1] in dropped_vars:
                pass
            else:
                out.append(edits.get(i, l))
            if mode == 'local' or walk:
                for n, base, otag, _, fi, iv, etag in groups_all:
                    if i == fi:
                        b = base if mode == 'walkparam' else f'(({otag}*)({base}))'
                        new = pad + (f'ixw{n} = {b}->e;' if walk else f'ixp{n} = ({otag}*)({base});')
                        out.insert(len(out) - (0 if i in drop else 1), new)
        text = '\n'.join(out)
        for n, base, otag, _, _, iv, etag in groups_all:
            if walk:
                text = text.replace(f'@{n}@->e[{iv}]', f'(*ixw{n})')
            text = text.replace(f'@{n}@', {'cast': f'(({otag}*)({base}))', 'local': f'ixp{n}', 'param': base,
                                           'walk': f'(({otag}*)({base}))', 'walkparam': base}[mode])
        if mode == 'local' or walk:
            first, rest = text.split('\n', 1)
            text = first + '\n' + ''.join(f'    {etag}* ixw{n};\n' if walk else f'    {otag}* ixp{n};\n'
                                           for n, _, otag, _, _, _, etag in groups_all) + rest
        return text
    result = [(decls, build('cast')), (decls, build('local')), (decls, build('walk'))]
    bases = {}
    for n, base, otag, *_ in groups_all:
        bases.setdefault(base, set()).add(otag)
    if all(b in params and len(t) == 1 for b, t in bases.items()):
        probe = build('cast').split('\n', 1)[1]
        for n, base, otag, *_ in groups_all:
            probe = probe.replace(f'(({otag}*)({base}))', '')
        if not any(re.search(rf'\b{b}\b', probe) for b in bases):
            for mode in ('param', 'walkparam'):
                first, rest = build(mode).split('\n', 1)
                for b, t in bases.items():
                    first = first.replace(params[b], f'{next(iter(t))}* {b}')
                result.append((decls, first + '\n' + rest))
    return result


PW_STEP = re.compile(r'^( +)(v\d+) = \((int|u32|void\*)\)\(\(char\*\)\2 \+ (\d+)\);$')


END_LOOP = re.compile(
    r'(?P<ind> +)if \(\(u32\)\((?P<B>[^\n]+?)\) >= \(u32\)\((?P<E>[^\n]+?)\)\) \{\n(?P=ind)\} else \{\n'
    r'(?P=ind)    (?P<v>v\d+) = \((?:int|u32|void\*)\)\((?P=B)\);\n'
    r'(?P=ind)    for \(;;\) \{\n'
    r'(?P<body>(?:(?P=ind)        [^\n]*\n)*?)'
    r'(?P=ind)        (?P=v) = \((?:int|u32|void\*)\)\(\(char\*\)(?P=v) \+ (?P<K>\d+)\);\n'
    r'(?P=ind)        if \(\(u32\)\((?P=E)\) <= \(u32\)\((?P=v)\)\) \{\n'
    r'(?P=ind)            break;\n(?P=ind)        \}\n(?P=ind)    \}\n(?P=ind)\}\n')


END_LOOP2 = re.compile(                         # the guard returns the start; after the loop, the walker
    r'(?P<ind> +)if \(\(u32\)\((?P<B>[^\n]+?)\) >= \(u32\)\((?P<E>[^\n]+?)\)\) \{\n'
    r'(?P=ind)    return \([\w*]+\)\((?P=B)\);\n(?P=ind)\}\n'
    r'(?P=ind)(?P<v>v\d+) = \((?:int|u32|void\*)\)\((?P=B)\);\n'
    r'(?P=ind)for \(;;\) \{\n'
    r'(?P<body>(?:(?P=ind)    [^\n]*\n)*?)'
    r'(?P=ind)    (?P=v) = \((?:int|u32|void\*)\)\(\(char\*\)(?P=v) \+ (?P<K>\d+)\);\n'
    r'(?P=ind)    if \(\(u32\)\((?P=E)\) <= \(u32\)\((?P=v)\)\) \{\n'
    r'(?P=ind)        break;\n(?P=ind)    \}\n(?P=ind)\}\n')


def end_loops(code):
    """[(new declarations, code)]: a search loop the lifter writes as
    if (B >= E) {} else { v = B; for (;;) { ...; v += K; if (E <= v)
    break; } } with B and E constants past one base, as a record pointer
    walked to an end pointer: rec* e = ((epo*)(base))->e + N; for (v =
    ((epo*)(base))->e; v < e; v++) { ... } (records of K bytes in a member
    array). The end in a variable and the pointers' own comparison keep the
    original's operand order (cmplw end,p); with the base a parameter
    declared epo* (when nothing else reads it) the clrldi on each access
    goes too (fn_00956528). Comparisons v < e, e > v, v != e."""
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', code)
    if not m0:
        return []
    address = m0.group(1)
    lines0 = code.split('\n')
    pm = re.match(r'^.*?\bfn_[0-9a-f]{8}\((.*?)\)(?: throw\(\))? \{$', lines0[0])
    params = {}
    if pm:
        params = {q.split()[-1].lstrip('*'): q for q in (x.strip() for x in pm.group(1).split(',')) if q}
    def base_off(x):
        x = _strip(x)
        mm = re.fullmatch(r'&(\w+)->f_([0-9a-f]+)', x)
        if mm:
            return mm.group(1), int(mm.group(2), 16)
        r, c = _split_const(x)
        return _strip(re.sub(r'^\(char\*\)', '', r)), c
    out = []
    for m in list(END_LOOP.finditer(code)) + list(END_LOOP2.finditer(code)):
        rb, xb = base_off(m.group('B'))
        re_, xe = base_off(m.group('E'))
        k = int(m.group('K'))
        v, ind = m.group('v'), m.group('ind')
        if re.search(rf'^ +{v} = ', m.group('body'), re.M) or re.search(rf'\b(?:continue)\b', m.group('body')):
            continue
        body = ''.join((l[4:] if m.re is END_LOOP else l) + '\n' for l in m.group('body').splitlines())
        tag, otag = f'ep_{address}_{v}', f'epo_{address}_{v}'
        if rb != re_ or xe <= xb or (xe - xb) % k:             # any end: plain record pointers
            decls = [f'struct {tag} {{ char b[{k}]; }};']
            for cmp in (f'{v} < e_{v}', f'e_{v} > {v}', f'{v} != e_{v}'):
                new = (f'{ind}{{\n{ind}    {tag}* e_{v} = ({tag}*)({m.group("E")});\n'
                       f'{ind}    for ({v} = ({tag}*)({m.group("B")}); {cmp}; {v}++) {{\n{body}{ind}    }}\n{ind}}}\n')
                t2 = code[:m.start()] + new + code[m.end():]
                t2 = re.sub(rf'^    (?:int|u32|void\*) {v};$', f'    {tag}* {v};', t2, count=1, flags=re.M)
                out.append((decls, t2))
            continue
        n = (xe - xb) // k
        base = rb
        decls = [f'struct {tag} {{ char b[{k}]; }};',
                 f'struct {otag} {{ {f"char pad[{xb}]; " if xb else ""}{tag} e[{n}]; }};']
        for how in ('cast', 'param'):
            start = f'(({otag}*)({base}))->e'
            text = code
            if how == 'param':
                b = _strip(base)
                rest = code[:m.start()] + code[m.end():]
                if b not in params or re.search(rf'\b{b}\b', rest.split('\n', 1)[1]):
                    continue
                start = f'{b}->e'
            for cmp in (f'{v} < e_{v}', f'e_{v} > {v}', f'{v} != e_{v}'):
                new = (f'{ind}{{\n{ind}    {tag}* e_{v} = {start} + {n};\n'
                       f'{ind}    for ({v} = {start}; {cmp}; {v}++) {{\n{body}{ind}    }}\n{ind}}}\n')
                t2 = code[:m.start()] + new + code[m.end():]
                t2 = re.sub(rf'^    (?:int|u32|void\*) {v};$', f'    {tag}* {v};', t2, count=1, flags=re.M)
                if how == 'param':
                    t2 = t2.replace(params[b], f'{otag}* {b}', 1)
                out.append((decls, t2))
    return out


def pointer_walks(code):
    """[(new declarations, code)]: each int, u32 or void* variable set once
    before a loop and stepped once in it by a constant (v = (int)(X); ...
    v = (int)((char*)v + 8);), read through FIELD at offsets inside one
    step, as a pointer to a record of that size walked with p++:
    FIELD(T, v, D) -> p->f_D. GCC then starts the induction variable at
    the record, not at the member (fn_0093c1ec: addi r3,r3,22416; lfs
    f0,4(r3) where the lifted form starts at 22420). Any start; each
    variable alone, and all at once."""
    lines = code.split('\n')
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', lines[0])
    if not m0:
        return []
    address = m0.group(1)
    cands = []
    for k, l in enumerate(lines):
        sm = PW_STEP.match(l)
        if not sm:
            continue
        var, stride = sm.group(2), int(sm.group(4))
        sets = [i for i, x in enumerate(lines) if re.match(rf'^ +{var} = ', x)]
        if len(sets) != 2 or sets[1] != k:
            continue
        ini = sets[0]
        im = re.fullmatch(rf'( +){var} = \((?:int|u32|void\*)\)\((.*)\);', lines[ini])
        if not im or re.search(rf'\b{var}\b', im.group(2)):
            continue
        # The step inside a loop that the start is outside of.
        if len(sm.group(1)) <= len(im.group(1)):
            continue
        fields, ok = {}, True
        for i, x in enumerate(lines):
            if i in (ini, k) or not re.search(rf'\b{var}\b', x):
                continue
            for fm in re.finditer(rf'FIELD\(([\w ]+\*?), (?:\(char\*\){var} \+ (-?\d+)|{var}), (-?\d+)\)', x):
                r = int(fm.group(2) or 0) + int(fm.group(3))
                if r < 0 or fields.setdefault(r, fm.group(1)) != fm.group(1):
                    ok = False
        if not ok or not fields:
            continue
        cands.append((var, stride, ini, k, fields, im.group(2)))
    if not cands:
        return []

    params = {}
    pm = re.match(r'^.*?\bfn_[0-9a-f]{8}\((.*?)\)(?: throw\(\))? \{$', lines[0])
    if pm:
        params = {q.split()[-1].lstrip('*'): q for q in (x.strip() for x in pm.group(1).split(',')) if q}

    def apply(chosen, how='plain'):
        decls, text = [], list(lines)
        for n, (var, stride, ini, k, fields, start) in enumerate(chosen):
            tag = f'pw_{address}_{var}'
            pos, rec = 0, []
            for r in sorted(fields):
                if r < pos:
                    return None
                if r > pos:
                    rec.append(f'char pad_{pos:x}[{r - pos}];')
                rec.append(f'{fields[r]} f_{r:x};')
                pos = r + _field_size(fields[r])
            if pos > stride:
                return None
            if pos < stride:
                rec.append(f'char pad_{pos:x}[{stride - pos}];')
            decls.append(f'struct {tag} {{ {" ".join(rec)} }};')
            w = f'pw{var[1:]}'
            init = f'({tag}*)({start})'
            if how != 'plain':
                rest, off = _split_const(start)
                rest = re.sub(r'^\(char\*\)', '', rest)
                otag = f'pwo_{address}_{var}'
                decls.append(f'struct {otag} {{ {f"char pad[{off}]; " if off else ""}{tag} e[1]; }};')
                init = f'(({otag}*)({rest}))->e'
                if how == 'param':
                    rest = _strip(rest)
                    others = [x for i, x in enumerate(lines) if i not in (0, ini) and re.search(rf'\b{rest}\b', x)]
                    if rest not in params or others:
                        return None
                    text[0] = text[0].replace(params[rest], f'{otag}* {rest}')
                    init = f'{rest}->e'
            for i, x in enumerate(text):
                if i == ini:
                    text[i] = re.sub(rf'{var} = .*', f'{w} = {init};', x)
                elif i == k:
                    text[i] = re.sub(rf'{var} = .*', f'{w}++;', x)
                elif re.fullmatch(rf'    (?:int|u32|void\*) {var};', x):
                    text[i] = f'    {tag}* {w};'
                elif re.search(rf'\b{var}\b', x):
                    x = re.sub(rf'FIELD\(([\w ]+\*?), (?:\(char\*\){var} \+ (-?\d+)|{var}), (-?\d+)\)',
                               lambda fm: f'{w}->f_{int(fm.group(2) or 0) + int(fm.group(3)):x}', x)
                    x = re.sub(rf'\(void\*\)\({var}\)', f'(void*)({w})', x)
                    x = re.sub(rf'\b{var}\b', f'((int)({w}))', x)
                    text[i] = x
        return decls, '\n'.join(text)
    out = []
    for how in ('plain', 'member', 'param'):
        for c in cands:
            r = apply([c], how)
            if r:
                out.append(r)
        if len(cands) > 1:
            r = apply(cands, how)
            if r:
                out.append(r)
    return out


def uint_params(code):
    """int_params with the parameters taken as unsigned: GCC then
    zero-extends `this` once for a virtual call through it, where an int
    gives other code (fn_00f45ad8, 88% as int)."""
    return int_params(code, 'unsigned')


def uint_composites(code, limit=16):
    """uint_params followed by one other whole-function form (void,
    struct return, merged ifs, flipped tail, pointer tests, flips, swaps,
    hoisted loads and arguments, store flags, return types): uint_params
    alone matched 173, and a function may need a second change too."""
    others = [lambda c: [voided(c)], lambda c: [struct_return(c)], merge_ors, lambda c: tail_flips(c)[-1:],
              lambda c: pointer_tests(c)[-1:], lambda c: flips(c)[:2], lambda c: swaps(c)[:2], hoist_loads,
              lambda c: hoist_args_b(c, 2), store_flags, return_types, memsets, lambda c: inline_helpers(c)[-1:]]
    out = []
    for first in uint_params(code):
        for g in others:
            try:
                out += [v for v in g(first) if v and v != first]
            except (IndexError, AttributeError, ValueError):
                continue
    return list(dict.fromkeys(out))[:limit]


def int_params(code, ty='int'):
    """The code with each pointer parameter taken as an int and cast on
    entry, one at a time and all together: the original then zero-extends
    it (clrldi rN,rN,32) before its first use as an address."""
    m = re.match(r'^(.*?\w+\()(.*?)(\)(?: throw\(\))? \{)$', code.split('\n', 1)[0])
    if not m or not m.group(2) or m.group(2) == 'void':
        return []
    params = [s.strip() for s in m.group(2).split(',')]
    pointers = [k for k, s in enumerate(params) if re.fullmatch(r'[\w ]+\*+ ?a\d+', s)]
    def rewrite(ks):
        ps, casts = list(params), []
        for k in ks:
            ptype, name = re.fullmatch(r'([\w ]+\*+) ?(a\d+)', params[k]).groups()
            ps[k] = f'{ty} {name}_'
            casts.append(f'    {ptype} {name} = ({ptype}){name}_;')
        first, rest = code.split('\n', 1)
        return '\n'.join([m.group(1) + ', '.join(ps) + m.group(3)] + casts + [rest])
    out = [rewrite([k]) for k in pointers]
    if len(pointers) > 1:
        out.append(rewrite(pointers))
    return out


def guarded(lines, i):
    """(pad, condition, body lines, index after the block) for the if at
    line i with no else, with the call assigned to its tested temporary just
    before folded into the condition when nothing else reads it; or None."""
    m = re.match(r'^(\s*)if \((.*)\) \{$', lines[i])
    if not m:
        return None
    pad, cond = m.groups()
    end = next((j for j in range(i + 1, len(lines)) if lines[j].startswith(pad + '}')), None)
    if end is None or lines[end] != pad + '}':
        return None
    return pad, cond, lines[i + 1:end], end + 1


def merge_ors(code):
    """if (a) { S } if (b) { S }  ->  if (a || b) { S }: GCC compiles a
    short-circuit || to the same two tests but one shared body."""
    lines = code.split('\n')
    text = code
    def folded(k):
        """(condition, first line) of the if at k, folding 'tN = call;' before it."""
        g = guarded(lines, k)
        if g is None:
            return None
        pad, cond, body, nxt = g
        start = k
        a = re.match(r'^\s*(t\d+) = (.*);$', lines[k - 1]) if k else None
        if a and len(re.findall(rf'\b{a.group(1)}\b', text)) == 2 + text.count(f' {a.group(1)};') \
                and re.search(rf'\b{a.group(1)}\b', cond):
            cond = re.sub(rf'\b{a.group(1)}\b', lambda _: f'({a.group(2)})', cond)
            start = k - 1
        return pad, cond, body, nxt, start
    out, i, changed = [], 0, False
    while i < len(lines):
        f = folded(i) if re.match(r'^\s*if \(', lines[i]) else None
        if f is None:
            out.append(lines[i]); i += 1
            continue
        pad, cond, body, nxt, start = f
        conds = [cond]
        while True:
            j = nxt
            if j < len(lines) and re.match(r'^\s*t\d+ = ', lines[j]) and j + 1 < len(lines):
                j += 1
            g = folded(j) if j < len(lines) and re.match(r'^\s*if \(', lines[j]) else None
            if g is None or g[0] != pad or g[2] != body or g[4] != nxt:
                break
            conds.append(g[1]); nxt = g[3]
        if start < i:
            out.pop()
        if len(conds) > 1:
            changed = True
        out += [f'{pad}if ({" || ".join(f"({c})" for c in conds)}) {{'] + body + [f'{pad}}}']
        i = nxt
    return ['\n'.join(out)] if changed else []


SWAP = {' == ': ' == ', ' != ': ' != ', ' < ': ' > ', ' > ': ' < ', ' <= ': ' >= ', ' >= ': ' <= '}


def split_comparison(cond):
    """(left, operator, right) of a comparison at parenthesis depth 0, or None."""
    depth = 0
    for i, ch in enumerate(cond):
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        elif depth == 0:
            for op in SWAP:
                if cond.startswith(op, i):
                    return cond[:i], op, cond[i + len(op):]
    return None


def swaps(code):
    """The code with each if's comparison written the other way round
    (a < b as b > a), one at a time and all together: GCC keeps the
    operand order in the compare instruction."""
    lines = code.split('\n')
    spots = []
    for i, line in enumerate(lines):
        m = re.match(r'^(\s*)if \((.*)\) \{$', line)
        if m and split_comparison(m.group(2)):
            spots.append(i)
    def swapped(ls, i):
        m = re.match(r'^(\s*)if \((.*)\) \{$', ls[i])
        left, op, right = split_comparison(m.group(2))
        return ls[:i] + [f'{m.group(1)}if ({right}{SWAP[op]}{left}) {{'] + ls[i + 1:]
    out = ['\n'.join(swapped(lines, i)) for i in spots]
    if len(spots) > 1:
        new = lines
        for i in spots:
            new = swapped(new, i)
        out.append('\n'.join(new))
    return out


ZERO_TEST = re.compile(r'^(\s*)if \(\(int\)\((.*)\) (==|!=) \(int\)\(0\)\) \{$')


def pointer_tests(code):
    """The code with each test of a memory word against 0 read as a pointer
    (*(void**)&x != 0), one at a time and all together: GCC predicts a
    pointer to be non-null, which decides the block order, and a cast does
    not count (it is folded away)."""
    lines = code.split('\n')
    def rewrite(line):
        m = ZERO_TEST.match(line)
        if not m:
            return None
        x = m.group(2)
        depth = 0
        for ch in x:                                     # one balanced expression
            depth += (ch == '(') - (ch == ')')
            if depth < 0:
                return None
        if depth or not re.search(r'(->f_[0-9a-f]+|\.f_[0-9a-f]+|^FIELD\(.*\))$', x):
            return None
        return f'{m.group(1)}if (*(void**)&({x}) {m.group(3)} 0) {{'
    spots = [(i, rewrite(l)) for i, l in enumerate(lines)]
    spots = [(i, r) for i, r in spots if r]
    out = []
    for i, r in spots:
        out.append('\n'.join(lines[:i] + [r] + lines[i + 1:]))
    if len(spots) > 1:
        new = lines[:]
        for i, r in spots:
            new[i] = r
        out.append('\n'.join(new))
    return out


def voided(code):
    """The function returning nothing: the lifter takes whatever r3 holds at
    a return for a result, but the source may have been void (r3 then held
    a leftover, such as the last call's argument)."""
    lines = code.split('\n')
    m = re.match(r'^(\S.*?) (fn_[0-9a-f]{8}\(.*)$', lines[0])
    if not m or m.group(1) == 'void':
        return None
    body = [re.sub(r'^(\s*)return .+;$', r'\1return;', l) for l in lines[1:]]
    return '\n'.join([f'void {m.group(2)}'] + body)


def struct_return(code):
    """A function that returns its first parameter, a struct pointer, may
    return a struct by value: the caller passes the result's address in r3
    and GCC returns it (fn_00417f58). The parameter becomes the address of
    the returned local, so the body stays as it is."""
    lines = code.split('\n')
    m = re.match(r'^\S.*? (fn_[0-9a-f]{8})\((unk_\w+_a0)\* a0(?:, (.*))?\)(?: throw\(\))? \{$', lines[0])
    if not m:
        return None
    body = lines[1:]
    rets = [l for l in body if re.match(r'^\s*return\b', l)]
    if not rets or any(not re.match(r'^\s*return (\([^()]*\)\(a0\)|a0);$', l) for l in rets):
        return None
    tag = m.group(2)
    body = [re.sub(r'^(\s*)return .*;$', r'\1return r_;', l) for l in body]
    return '\n'.join([f'{tag} {m.group(1)}({m.group(3) or "void"}) {{', f'    {tag} r_;',
                      f'    {tag}* a0 = &r_;'] + body)


CALL_ON = re.compile(r'    (?:t\d+ = )?(?:fn|stub)_[0-9a-f]{8}(?:_\d+)?\(\(void\*\)\((a0|\(&a0->f_[0-9a-f]+\))\)[,)]')


def inline_helpers(code):
    """Runs of statements on one object as inline helpers taking it through
    a pointer of another type: a call on the object or on one of its members
    (&a0->f_N), with the statements after it that use the same base, is a
    member function of a sub-object inlined (fn_005be580: memset(this, -1,
    sizeof *this); n = 0; of two members). The helper's parameter is a new
    pseudo register, which changes the allocation. One variant per run,
    and one with every run."""
    lines = code.split('\n')
    m = re.match(r'^\S.*? fn_[0-9a-f]{8}\((unk_\w+_a0)\* a0\b', lines[0])
    if not m:
        return []
    tag = m.group(1)
    runs = []
    i = 1
    while i < len(lines) - 1:
        c = CALL_ON.match(lines[i])
        if c:
            base = c.group(1)
            j = i + 1
            while j < len(lines) - 1 and lines[j].startswith('    ') and not lines[j].startswith('     ') \
                    and base in lines[j] and not re.search(r'\b(if|for|while|return)\b', lines[j]) \
                    and (base != 'a0' or not re.search(r'&a0->', lines[j])):
                j += 1
            if j - i >= 2 and not any(re.search(r'\bt\d+\b', l) for l in lines[i:j]):
                runs.append((i, j))
            i = j
        else:
            i += 1
    if not runs:
        return []
    def make(chosen):
        head, out = [], list(lines)
        for n, (i, j) in reversed(list(enumerate(runs))):
            if n not in chosen:
                continue
            name = f'{tag}_h{n}'
            head.append(f'struct {name};\nstatic inline void {name}_run({name}* p) {{\n    {tag}* a0 = ({tag}*)p;\n'
                        + '\n'.join(lines[i:j]) + '\n}')
            out[i:j] = [f'    {name}_run(({name}*)a0);']
        return '\n'.join(reversed(head)) + '\n' + '\n'.join(out)
    variants = [make({n}) for n in range(len(runs))]
    if len(runs) > 1:
        variants.append(make(set(range(len(runs)))))
    return variants[:6]


def inline_copies(decls, code):
    """[(decls, code)]: inline_helpers with the helper's parameter of a copy
    of the object's struct under another tag, used directly (not cast back):
    the converted pointer is a second pseudo of the same value live across
    the call, which gets a callee-saved register of its own; postreload then
    reads everything through the first and the second is left saved but
    unused (fn_008b6634: strncpy(&this->name, s, 32); name[31] = 0; then a
    store through this; r28 and r29 saved, only r28 used)."""
    lines = code.split('\n')
    m = re.match(r'^\S.*? fn_[0-9a-f]{8}\((unk_\w+_a0)\* a0\b', lines[0])
    if not m:
        return []
    tag = m.group(1)
    body = next((d for d in decls if d.startswith(f'struct {tag} {{')), None)
    if body is None:
        return []
    copy = f'{tag}_c'
    cdecl = body.replace(f'struct {tag} {{', f'struct {copy} {{', 1)
    runs = []
    i = 1
    while i < len(lines) - 1:
        c = CALL_ON.match(lines[i])
        if c:
            j = i + 1
            while j < len(lines) - 1 and lines[j].startswith('    ') and not lines[j].startswith('     ') \
                    and 'a0' in lines[j] and not re.search(r'\b(if|for|while|return)\b', lines[j]):
                j += 1
            if not any(re.search(r'\bt\d+\b', l) for l in lines[i:j]):
                runs += [(i, k) for k in range(i + 1, j + 1)][:4]
            i = j
        else:
            i += 1
    out = []
    for n, (i, j) in enumerate(runs[:6]):
        name = f'{tag}_i{n}'
        head = f'static inline void {name}({copy}* a0) {{\n' + '\n'.join(lines[i:j]) + '\n}'
        new = list(lines)
        new[i:j] = [f'    {name}(({copy}*)a0);']
        out.append((decls + [cdecl], head + '\n' + '\n'.join(new)))
    return out


VPTR_STORE = re.compile(r'^    a0->f_0 = \(void\*\)\((g_[0-9a-f]{8}_\d+)\);$')


def ctor_copies(decls, code):
    """[(decls, code)]: a constructor: its vtable pointer stores (a global's
    address to offset 0, two or more) through an alias-set-0 pointer, as
    C++ stores the vptr, and the code from a later vtable store on (the
    derived class's part) in an inline helper taking a copy of the
    object's struct (see inline_copies). The base part's store survives
    only so: through the same pointer the second store kills it
    (fn_007047b8: two vtable stores, a member's constructor call, byte
    stores; r29 saved but unused)."""
    lines = code.split('\n')
    m = re.match(r'^\S.*? fn_[0-9a-f]{8}\((unk_\w+_a0)\* a0\b', lines[0])
    if not m:
        return []
    tag = m.group(1)
    vl = [k for k, l in enumerate(lines) if VPTR_STORE.match(l)]
    if len(vl) < 2:
        return []
    body = next((d for d in decls if d.startswith(f'struct {tag} {{')), None)
    if body is None:
        return []
    copy = f'{tag}_c'
    extra = ['typedef void* __attribute__((may_alias)) vptr_t;',
             body.replace(f'struct {tag} {{', f'struct {copy} {{', 1)]
    lines = [VPTR_STORE.sub(r'    *(vptr_t*)a0 = (void*)(\1);', l) for l in lines]
    out = [(decls + extra[:1], '\n'.join(lines))]
    def plain(l):
        return l.startswith('    ') and not l.startswith('     ') and 'a0' in l \
            and not re.search(r'\b(if|for|while|return)\b|\bt\d+\b|[{}]', l)
    for i in vl[1:]:
        j = i
        while j < len(lines) - 1 and plain(lines[j]):
            j += 1
        for k in range(j, i, -1):
            head = f'static inline void {tag}_k({copy}* a0) {{\n' + '\n'.join(lines[i:k]) + '\n}'
            new = lines[:i] + [f'    {tag}_k(({copy}*)a0);'] + lines[k:]
            out.append((decls + extra, head + '\n' + '\n'.join(new)))
    return out[:8]


def ctor_bases(decls, code):
    """[(decls, code)]: a constructor with two or more vtable stores: the
    base class's part (the plain statements up to a later vtable store) in
    an inline helper taking a copy of the object's struct under another
    tag. GCC then cannot prove the later vtable store kills the base's
    (different types), so both survive, as in the original; with one
    struct the first is deleted as dead (fn_004ca9c0: 20% -> 33%, same
    instructions; the order is left to reorders)."""
    lines = code.split('\n')
    m = re.match(r'^\S.*? fn_[0-9a-f]{8}\((unk_\w+_a0)\* a0\b(.*)\) \{$', lines[0])
    if not m:
        return []
    tag = m.group(1)
    vl = [k for k, l in enumerate(lines) if VPTR_STORE.match(l)]
    if len(vl) < 2:
        return []
    body = next((d for d in decls if d.startswith(f'struct {tag} {{')), None)
    if body is None:
        return []
    params = [p.strip() for p in m.group(2).split(',') if p.strip()]
    names = [p.split()[-1].lstrip('*') for p in params]
    copy = f'{tag}_c'
    extra = [body.replace(f'struct {tag} {{', f'struct {copy} {{', 1)]
    def plain(l):
        return l.startswith('    ') and not l.startswith('     ') \
            and not re.search(r'\b(if|for|while|return)\b|\bt\d+\b|[{}]', l)
    out = []
    first = vl[0]
    start = first
    while start > 1 and plain(lines[start - 1]) and 'a0' in lines[start - 1]:
        start -= 1
    for i in vl[1:]:
        if not all(plain(l) for l in lines[start:i]):
            continue
        for s in dict.fromkeys([start, first]):
            sig = ', '.join([f'{copy}* a0'] + params)
            head = f'static inline void {tag}_b({sig}) {{\n' + '\n'.join(lines[s:i]) + '\n}'
            call = f'    {tag}_b(' + ', '.join([f'({copy}*)a0'] + names) + ');'
            new = lines[:s] + [call] + lines[i:]
            out.append((decls + extra, head + '\n' + '\n'.join(new)))
    return out[:4]


MEMBER = re.compile(r'^    (.+?) (f|pad)_([0-9a-f]+)(\[(\d+)\])?;$')
ALIGN = {'u8': 1, 's8': 1, 'char': 1, 'bool': 1, 'u16': 2, 's16': 2, 'short': 2,
         'u64': 8, 's64': 8, 'double': 8, 'long long': 8}


def ctor_nested(decls, code):
    """[(decls, code)]: ctor_bases with the base class's members as a struct
    embedded at offset 0 (`struct T_b { ... }; struct T { T_b b; ... };`),
    initialised by an inline helper through &a0->b, and the derived part
    reaching them as a0->b.f_N. Unlike the struct copy of ctor_bases this
    gives fn_004ca9c0 the original's registers and instructions (40%; only
    the store order differs)."""
    lines = code.split('\n')
    m = re.match(r'^\S.*? fn_[0-9a-f]{8}\((unk_\w+_a0)\* a0\b(.*)\) \{$', lines[0])
    if not m:
        return []
    tag = m.group(1)
    vl = [k for k, l in enumerate(lines) if VPTR_STORE.match(l)]
    if len(vl) < 2:
        return []
    body = next((d for d in decls if d.startswith(f'struct {tag} {{')), None)
    if body is None:
        return []
    blines = body.split('\n')
    if blines[-1] != '};':
        return []
    members = []        # (offset, name, line, alignment)
    for l in blines[1:-1]:
        mm = MEMBER.match(l)
        if not mm:
            return []
        members.append((int(mm.group(3), 16), f'{mm.group(2)}_{mm.group(3)}', l,
                        1 if mm.group(2) == 'pad' else ALIGN.get(mm.group(1), 4)))
    params = [p.strip() for p in m.group(2).split(',') if p.strip()]
    names = [p.split()[-1].lstrip('*') for p in params]
    def plain(l):
        return l.startswith('    ') and not l.startswith('     ') \
            and not re.search(r'\b(if|for|while|return)\b|\bt\d+\b|[{}]', l)
    out = []
    first = vl[0]
    start = first
    while start > 1 and plain(lines[start - 1]) and 'a0' in lines[start - 1]:
        start -= 1
    offsets = {o for o, n, _, _ in members if n.startswith('f_')}
    for i in vl[1:]:
        if not all(plain(l) for l in lines[start:i]):
            continue
        for s in dict.fromkeys([start, first]):
            part = lines[s:i]
            used = [int(x, 16) for x in re.findall(r'\ba0->f_([0-9a-f]+)\b', '\n'.join(part))]
            if any(u not in offsets for u in used):
                continue
            top = max(used)
            # The base struct: members up to the last one the base part
            # writes, and on until the next member starts at a multiple of
            # the struct's alignment (else its size would move the rest).
            k = next(j for j, mb in enumerate(members) if mb[0] == top) + 1
            while k < len(members) and members[k][0] % max(mb[3] for mb in members[:k]):
                k += 1
            inner = {mb[1] for mb in members[:k] if mb[1].startswith('f_')}
            btag = f'{tag}_b'
            d_b = f'struct {btag} {{\n' + '\n'.join(mb[2] for mb in members[:k]) + '\n};'
            d_o = f'struct {tag} {{\n    {btag} b;\n' + ''.join(mb[2] + '\n' for mb in members[k:]) + '};'
            new_decls = [d_b if d is body else d for d in decls]
            new_decls = [x for d in new_decls for x in ([d, d_o] if d is d_b else [d])]
            def inside(l):
                return re.sub(r'\ba0->(f_[0-9a-f]+)\b',
                              lambda x: f'a0->b.{x.group(1)}' if x.group(1) in inner else x.group(0), l)
            sig = ', '.join([f'{btag}* a0'] + params)
            head = f'static inline void {tag}_bi({sig}) {{\n' + '\n'.join(part) + '\n}'
            call = f'    {tag}_bi(' + ', '.join(['&a0->b'] + names) + ');'
            rest = [inside(l) for l in lines[i:]]
            new = [lines[0]] + [inside(l) for l in lines[1:s]] + [call] + rest
            out.append((new_decls, head + '\n' + '\n'.join(new)))
    return out[:4]


STORE_A0 = re.compile(r'^    a0->(f_[0-9a-f]+) = (.*);$')


def ctor_chain(decls, code, routes=None):
    """[(decls, code)]: a constructor's plain stores into a0 alternately
    through a0 and through an inline cast to a copy of its struct type,
    with the vtable members declared may_alias, one form for each parity.
    GCC 4.1's scheduler (sched1 and sched2) can only order two stores into
    one object when their addresses use the same register: through the
    inlined cast the address is an SImode pseudo (a subreg of this, of
    unknown base for alias.c), so every store depends on the one before it
    (the struct types share no record, so MEM_EXPRs cannot separate them,
    and the may_alias vtable conflicts with every member's alias set). The
    original's constructors schedule exactly so: loads hoisted to the top,
    stores in source order, no member store before a vtable store, and the
    inlined pseudo takes r11 before postreload folds it into r3, which is
    why their TOC loads skip r11 (fn_004ca9c0: 20% -> match)."""
    lines = code.split('\n')
    m = re.match(r'^\S.*? fn_[0-9a-f]{8}\((unk_\w+_a0)\* a0\b.*\) \{$', lines[0])
    if not m:
        return []
    tag = m.group(1)
    vt = {mm.group(1) for mm in (re.match(r'^    a0->(f_[0-9a-f]+) = \(void\*\)\(g_[0-9a-f]{8}_\d+\);$', l)
                                for l in lines) if mm}
    stores = [i for i, l in enumerate(lines) if STORE_A0.match(l)]
    if not vt or len(stores) < (1 if routes == [(0, 0)] else 2):   # [(0, 0)]: only the types
        return []
    body = next((d for d in decls if d.startswith(f'struct {tag} {{\n')), None)
    if body is None or not body.endswith('\n};'):
        return []
    inner = '\n'.join(re.sub(r'^    void\* (f_[0-9a-f]+);$',
                             lambda x: f'    wkc2_vp {x.group(1)};' if x.group(1) in vt else x.group(0), l)
                      for l in body.split('\n')[1:-1])
    new_decls = []
    for d in decls:
        if d is body:
            new_decls += ['typedef void* __attribute__((may_alias)) wkc2_vp;',
                          f'struct {tag} {{\n{inner}\n}};', f'struct {tag}_t {{\n{inner}\n}};',
                          f'static inline {tag}_t* {tag}_tp({tag}* p) {{ return ({tag}_t*)p; }}']
        else:
            new_decls.append(d)
    out = []
    for parity, k_end in routes or [(1, None), (0, None)]:
        new = list(lines)
        for k, i in enumerate(stores[:k_end]):
            if (k + parity) % 2:
                mm = STORE_A0.match(lines[i])
                new[i] = f'    {tag}_tp(a0)->{mm.group(1)} = {mm.group(2)};'
        out.append((new_decls, '\n'.join(new)))
    return out


def sorted_kinds(code):
    """[code]: each group of consecutive stores to one object's members of
    one type (the same cast on the right) put in offset order, the rest of
    the run kept as it is: flags set together (fn_006e436c)."""
    lines = code.split('\n')
    def key(l):
        m = STORE_TO.match(l)
        if not m or 'fn_' in m.group(4):
            return None
        k = re.match(r'\((\w+)\)', m.group(4))
        return (m.group(1), m.group(2), k.group(1) if k else None)
    out, i, changed = [], 0, False
    while i < len(lines):
        k = key(lines[i])
        j = i + 1
        while k and j < len(lines) and key(lines[j]) == k and k[1] not in STORE_TO.match(lines[j]).group(4):
            j += 1
        run = lines[i:j]
        if j - i >= 2:
            run = sorted(run, key=lambda l: int(STORE_TO.match(l).group(3), 16))
            changed |= run != lines[i:j]
        out += run
        i = j
    return ['\n'.join(out)] if changed else []


BYTE_AT = re.compile(r'^(\s+)\(\(u8\*\)(\w+)\)\[(\d+)\] = (.*);$')


def byte_orders(code):
    """[code]: each run of byte stores through one pointer, ((u8*)v)[k],
    put in index order (fn_0076b44c's 32 zero bytes, whose last three the
    lift gives in the original's scheduled order 31, 29, 30)."""
    lines = code.split('\n')
    out, i, changed = [], 0, False
    while i < len(lines):
        m = BYTE_AT.match(lines[i])
        j = i + 1
        while m and j < len(lines) and (n := BYTE_AT.match(lines[j])) and n.group(2) == m.group(2):
            j += 1
        run = lines[i:j]
        if m and j - i >= 2:
            run = sorted(run, key=lambda l: int(BYTE_AT.match(l).group(3)))
            changed |= run != lines[i:j]
        out += run
        i = j
    return ['\n'.join(out)] if changed else []


def adjacent_swaps(code):
    """The code with two neighbouring member stores (STORE_TO lines, no
    call) exchanged, each pair once."""
    lines = code.split('\n')
    out = []
    for i in range(len(lines) - 1):
        a, b = lines[i], lines[i + 1]
        if STORE_TO.match(a) and STORE_TO.match(b) and 'fn_' not in a + b:
            new = lines[:]
            new[i], new[i + 1] = b, a
            out.append('\n'.join(new))
    return out


FILL_CALL = re.compile(r'fn_[0-9a-f]{8}\(\(void\*\)\(\(&a0->f_([0-9a-f]+)\)\), .*\(int\)\((\d+)\)\);$', re.M)


def swap_bools(decls, code):
    """[decls]: for ctor_swaps, one bool set: the u8 members set only to
    0/1, but not those inside a range a call fills (fn(&a0->f_4, src, 32)
    copies f_4..f_23; f_23 is the last byte of that char array, which the
    constructor then clears: fn_0090c44c, fn_006e436c)."""
    filled = set()
    for m in FILL_CALL.finditer(code):
        start = int(m.group(1), 16)
        filled |= set(range(start, start + int(m.group(2))))
    fields = []
    for field in dict.fromkeys(f for f, _ in BOOL_STORE.findall(code)):
        stores = re.findall(r'(?:->|\bl\.)' + field + r' = ([^;]+);', code)
        if int(field[2:], 16) in filled or any(not re.fullmatch(r'\(u8\)\([01]\)', x) for x in stores):
            continue
        if any(f'\n    u8 {field};' in d for d in decls if d.startswith('struct ')):
            fields.append(field)
    if not fields:
        return []
    new = []
    for d in decls:
        if d.startswith('struct '):
            for f in fields:
                d = d.replace(f'\n    u8 {f};', f'\n    bool {f};')
        new.append(d)
    return [new]


def ctor_swaps(decls, code):
    """[(decls, code)]: ctor_tails on each of its store orders with two
    neighbouring stores exchanged. The lift copies the original's scheduled
    order, and member order (sorted_stores) is the source order only up to
    a swap of two stores of constants (fn_0090c44c: f_80 = -1 before
    f_7c = 220, sorted otherwise, its flags bool)."""
    return ctor_tails(decls, code, swaps=True)


def ctor_tails(decls, code, swaps=False):
    """[(decls, code)]: ctor_chain with u8 members set only to 0 or 1
    declared bool (bool_fields), the stores also in member order
    (sorted_stores), and the alternation also stopped after the first k
    stores (the rest through a0). A u8 store has alias set 0: through the
    tp pseudo (whose base alias.c cannot find) it conflicts with the
    epilogue's frame loads, so sched2 puts `ld r0` after it; a bool store
    does not, and the original's post-call stores interleave with the
    epilogue so (fn_006ab080: f_80 bool; fn_006e436c: its three flags bool,
    in member order, only the first four stores alternating)."""
    out = []
    n = len([l for l in code.split('\n') if STORE_A0.match(l)])
    if n < 2:
        return []
    byte_runs = memsets(code) + byte_orders(code)
    bases = list(dict.fromkeys([code] + sorted_stores(code) + sorted_kinds(code) + byte_runs))
    if swaps:                                            # member order first; capped (SWAP_LIMIT)
        bases = list(dict.fromkeys(x for b in bases[1:] + bases[:1] for x in adjacent_swaps(b) if x not in bases))
    for v in bases:
        bools = bool_sets(decls, v)
        if not bools and v is code:
            continue
        routes = [(1, None), (0, None)]
        if bools:
            routes += [(p, k) for k in range(n - 1, 1, -1) for p in (1, 0)]
        for d, c in ctor_chain(decls, v, routes):
            for bd in (swap_bools(d, c) if swaps else bool_sets(d, c)) or [d]:
                out.append((bd, c))
        if swaps and len(out) >= SWAP_LIMIT:
            return out[:SWAP_LIMIT]
    return out


SWAP_LIMIT = 160                                         # ctor_swaps forms per function


def bool_sets(decls, code, limit=4):
    """[decls]: as bool_fields, and also all but one of them bool (a byte
    of a char array a call fills stays u8: fn_006e436c's f_23)."""
    found = []
    for field in dict.fromkeys(f for f, _ in BOOL_STORE.findall(code)):
        stores = re.findall(r'(?:->|\bl\.)' + field + r' = ([^;]+);', code)
        if any(not re.fullmatch(r'\(u8\)\([01]\)', x) for x in stores):
            continue
        if any(f'\n    u8 {field};' in d for d in decls if d.startswith('struct ')):
            found.append(field)
    if not found:
        return []
    sets = [found]
    if len(found) > 1:
        sets += [[f] for f in found][:limit]
    if len(found) > 2:
        sets += [[g for g in found if g != f] for f in found][:limit]
    out = []
    for fs in sets:
        new = []
        for d in decls:
            if d.startswith('struct '):
                for f in fs:
                    d = d.replace(f'\n    u8 {f};', f'\n    bool {f};')
            new.append(d)
        out.append(new)
    return out


STORE_TO = re.compile(r'^(\s+)(\(&\w+\)|a\d+|\w+)->f_([0-9a-f]+) = (.*);$')


def store_swaps(code, limit=40):
    """The code with two member stores of one run (STORE_TO lines in a row)
    exchanged, each pair once: orders one step from the lifted one."""
    lines = code.split('\n')
    out, i = [], 0
    while i < len(lines):
        j = i
        while j < len(lines) and STORE_TO.match(lines[j]) and 'fn_' not in lines[j]:
            j += 1
        for a, b in itertools.combinations(range(i, j), 2):
            new = lines[:]
            new[a], new[b] = new[b], new[a]
            out.append('\n'.join(new))
        i = max(j, i + 1)
    return out[:limit]


def sorted_stores(code):
    """[code]: each run of stores to one object's members put in offset
    order, as an inlined constructor writes them (the Havok static
    initializers: hkTypeInfo's members, fn_00d1ecd0)."""
    lines = code.split('\n')
    out, i, changed = [], 0, False
    while i < len(lines):
        m = STORE_TO.match(lines[i])
        j = i
        while j < len(lines):
            n = STORE_TO.match(lines[j])
            if not (m and n and n.group(1) == m.group(1) and n.group(2) == m.group(2)
                    and 'fn_' not in n.group(4) and m.group(2) not in n.group(4)):
                break
            j += 1
        if j - i >= 2:
            run = sorted(lines[i:j], key=lambda l: int(STORE_TO.match(l).group(3), 16))
            changed |= run != lines[i:j]
            out += run
            i = j
        else:
            out.append(lines[i])
            i += 1
    return ['\n'.join(out)] if changed else []


def held_stores(code):
    """[code]: in a run of stores to one object's members (as lifted and in
    member order), a value read from memory held in a temporary before the
    run: the original reads it first and its store goes out first (the
    Havok static initializers: a hkTypeInfo built from getVtable()'s
    local, `vt = u.ptr`, fn_00dee8e8)."""
    out = []
    for v in dict.fromkeys([code] + sorted_stores(code)):
        lines = v.split('\n')
        i = 0
        while i < len(lines):
            m = STORE_TO.match(lines[i])
            j = i
            while j < len(lines):
                n = STORE_TO.match(lines[j])
                if not (m and n and n.group(1) == m.group(1) and n.group(2) == m.group(2)
                        and 'fn_' not in n.group(4) and m.group(2) not in n.group(4)):
                    break
                j += 1
            if j - i >= 2:
                for k in range(i, j):
                    n = STORE_TO.match(lines[k])
                    c = re.fullmatch(r'\((\w+\*?)\)\((.*)\)', n.group(4))
                    if c and re.search(r'(?:\.|->)f_[0-9a-f]+', c.group(2)) and 'wkc2_h' not in v:
                        new = list(lines)
                        new[k] = f'{n.group(1)}{n.group(2)}->f_{n.group(3)} = ({c.group(1)})(wkc2_h);'
                        new.insert(i, f'{n.group(1)}{c.group(1)} wkc2_h = {c.group(2)};')
                        out.append('\n'.join(new))
                i = j
            else:
                i += 1
    return out


def cheap_variants(code):
    """The few whole-function forms worth a compile for larger functions:
    a struct returned by value, the void version and pointer tests."""
    out = [struct_return(code), voided(code)] + pointer_tests(code)[-1:]
    # Whole-function source forms (cheap: one or two each): all pointer
    # parameters as int, ||-merged ifs, every early return as if/else.
    out += int_params(code)[-1:] + uint_params(code)[-1:] + merge_ors(code) + tail_flips(code)[-1:] + memsets(code) + inline_helpers(code)
    out += hoist_args_b(code, 2)
    return [v for v in dict.fromkeys(out) if v]


ZERO_BYTE = re.compile(r'^(\s*)(?:\(\(u8\*\)(?P<b1>.+)\)\[(?P<i1>\d+)\]|FIELD\(u8, (?P<b2>.+), (?P<i2>\d+)\)) = \(u8\)\(0\);$')


def memsets(code):
    """A run of byte stores of 0 to consecutive offsets of one base as an
    inlined memset: GCC expands __builtin_memset of a byte-aligned buffer
    into byte stores, the first one with update (stbu), as the game has."""
    lines = code.split('\n')
    out, i, changed = [], 0, False
    while i < len(lines):
        m = ZERO_BYTE.match(lines[i])
        if m:
            base = m.group('b1') or m.group('b2')
            offs, j = [], i
            while j < len(lines):
                n = ZERO_BYTE.match(lines[j])
                if not n or (n.group('b1') or n.group('b2')) != base:
                    break
                offs.append(int(n.group('i1') or n.group('i2')))
                j += 1
            lo, hi = min(offs), max(offs)
            if len(offs) >= 8 and len(set(offs)) == len(offs) == hi - lo + 1:
                out.append(f'{m.group(1)}__builtin_memset((u8*)({base}) + {lo}, 0, {len(offs)});')
                i, changed = j, True
                continue
        out.append(lines[i])
        i += 1
    return ['\n'.join(out)] + word_memsets(code) if changed else word_memsets(code)


ZERO_WORD = re.compile(r'^(\s*)\(\(u32\*\)(?P<b>.+)\)\[(?P<i>\d+)\] = \(u32\)\(0\);$')


ZERO_FIELD = re.compile(r'^(\s*)(?P<b>a\d+|\(&\w+\)|v\d+)->f_(?P<o>[0-9a-f]+) = \(u32\)\(0\);$')


ZERO_FIELD_MACRO = re.compile(r'^(\s*)FIELD\(u32, (?P<b>.+), (?P<o>\d+)\) = \(u32\)\(0\);$')


def _zero_word(line):
    """(indent, base text, word index, member form) of a word store of 0."""
    m = ZERO_WORD.match(line)
    if m:
        return m.group(1), m.group('b'), int(m.group('i')), False
    m = ZERO_FIELD.match(line)
    if m and int(m.group('o'), 16) % 4 == 0:
        return m.group(1), m.group('b'), int(m.group('o'), 16) // 4, True
    m = ZERO_FIELD_MACRO.match(line)
    if m and int(m.group('o')) % 4 == 0:
        return m.group(1), m.group('b'), int(m.group('o')) // 4, True
    return None


def word_memsets(code):
    """A run of word stores of 0 to the indexes lo..hi of one base (in any
    order) as one memset: GCC expands __builtin_memset of a word-aligned
    array into word stores, the last word first (fn_00ae4638: [8], then
    [0] to [7]). Member stores count too (`a0->f_c = 0` with f_0..f_8,
    fn_00142b0c)."""
    lines = code.split('\n')
    out, i, changed = [], 0, False
    while i < len(lines):
        m = _zero_word(lines[i])
        if m:
            idx, j = [], i
            while j < len(lines):
                n = _zero_word(lines[j])
                if not n or n[1] != m[1] or n[3] != m[3]:
                    break
                idx.append(n[2])
                j += 1
            lo, hi = min(idx), max(idx)
            if len(idx) >= 4 and len(set(idx)) == len(idx) == hi - lo + 1:
                # Through a char* sum: a member's own (byte) type would make
                # GCC call memset instead of storing words.
                mb = re.fullmatch(r'\(&(\w+)->f_([0-9a-f]+)\)', m[1])
                if m[3]:
                    base = f'(u32*)((char*)({m[1]}))'
                elif mb:
                    base = f'(u32*)((char*)({mb.group(1)}) + 0x{mb.group(2)})'
                else:
                    base = f'(u32*)({m[1]})'
                out.append(f'{m[0]}__builtin_memset({base} + {lo}, 0, {4 * len(idx)});')
                i, changed = j, True
                continue
        out.append(lines[i])
        i += 1
    return ['\n'.join(out)] if changed else []


def hoist_loads(code):
    """Top-level assignments of a value read from globals only (no
    parameters, calls or temporaries) moved to the start of the body,
    before any early return: the original reads a global before testing
    its arguments (fn_007e6290). [] if there is none."""
    lines = code.split('\n')
    body = lines[1:-1]
    k = 0
    while k < len(body) and re.fullmatch(r'    [\w ]+\*? [\w]+;', body[k]):
        k += 1                                           # declarations stay first
    moved = [l for l in body[k:] if re.fullmatch(r'    v\d+ = .*;', l) and 'g_' in l
             and not re.search(r'\b(a\d+|t\d+|v\d+ = .*\bv\d+|l)\b|(?:fn|stub)_[0-9a-f]{8}\(', l.split(' = ', 1)[1])]
    if not moved:
        return []
    first = next(i for i, l in enumerate(body) if l in moved)
    if first == k:
        return []                                        # already at the start
    rest = [l for l in body[k:] if l not in moved]
    return ['\n'.join([lines[0]] + body[:k] + moved + rest + [lines[-1]])]


CALL = re.compile(r'\b(?:fn|stub)_[0-9a-f]{8}\(')
DECL = re.compile(r'\s+[\w ]+\*? \w+;')


def default_params(code):
    """[code]: `if (aN != 0) { S(aN); return; } tK = F(...); S(tK);` as
    `if (aN == 0) aN = F(...); S(aN);`: a parameter given a default by a
    call, then one statement using it (fn_00cee780)."""
    lines = code.split('\n')
    head = re.match(r'^.*?\w+\((.*)\)(?: throw\(\))? \{$', lines[0])
    if not head:
        return []
    types = dict((p.rsplit(' ', 1)[1], p.rsplit(' ', 1)[0]) for p in head.group(1).split(', ') if ' ' in p)
    out = []
    for i, l in enumerate(lines):
        m = re.fullmatch(r'    if \(\(int\)\((a\d+)\) != \(int\)\(0\)\) \{', l)
        if not m or i + 5 > len(lines):
            continue
        prm = m.group(1)
        if prm not in types or re.search(rf'^\s+{prm} = ', code, re.M):
            continue
        k = i + 1
        while k < len(lines) and lines[k].startswith('        '):
            k += 1
        branch = [x[4:] for x in lines[i + 1:k]]
        if k >= len(lines) or lines[k] != '    }' or not branch or not branch[-1].startswith('    return'):
            continue
        tm = re.fullmatch(r'    (t\d+) = (.*);', lines[k + 1]) if k + 1 < len(lines) else None
        if not tm:
            continue
        tmp = tm.group(1)
        rest = lines[k + 2:-1]
        if branch[-1] == '    return;':
            branch = branch[:-1]
        if [re.sub(rf'\b{prm}\b', tmp, x) for x in branch] != rest or not rest or tmp in tm.group(2):
            continue
        if sum(len(re.findall(rf'\b{tmp}\b', x)) for x in lines) != 2 + sum(len(re.findall(rf'\b{tmp}\b', x)) for x in rest):
            continue                                       # tmp used elsewhere
        new = (lines[:i] + [f'    if ((int)({prm}) == (int)(0)) {{', f'        {prm} = ({types[prm]})({tm.group(2)});', '    }']
               + branch + [lines[-1]])
        new = [x for x in new if not re.fullmatch(rf'    [\w ]+\*? {tmp};', x)]
        out.append('\n'.join(new))
    return out[:2]


RECEIVER = re.compile(r'\(\((\w+)\*\)\((FIELD\(u32, (a\d+), \d+\)|(a\d+)->f_[0-9a-f]+)\)\)->(vf\d+)\(')


def hoist_receivers(code):
    """[code] with the objects of virtual calls read from parameters
    (`((T*)(FIELD(u32, aN, 0)))->vf5()`) loaded into locals at the start
    of the body: the original reads them all before the first call
    (fn_00e754bc: two shapes' vf5, the second's object loaded before the
    first call). [] when no such read follows a call."""
    lines = code.split('\n')
    body = lines[1:-1]
    k = 0
    while k < len(body) and DECL.fullmatch(body[k]):
        k += 1
    found, seen_call, late = {}, False, False
    for l in body[k:]:
        for m in RECEIVER.finditer(l):
            prm = m.group(3) or m.group(4)
            if re.search(rf'^\s+{prm} = ', code, re.M):
                return []
            key = (m.group(1), m.group(2))
            if key not in found:
                found[key] = f'o{len(found)}'
                late = late or seen_call
        seen_call = seen_call or bool(CALL.search(l) or '->vf' in l)
    if not late or len(found) > 6:
        return []
    names = {f'o{n}' for n in range(len(found))}
    if any(re.search(rf'\b{n}\b', code) for n in names):
        return []
    text = '\n'.join(body[k:])
    for (t, e), n in found.items():
        text = text.replace(f'(({t}*)({e}))->', f'{n}->')
    decls = [f'    {t}* {n};' for (t, _), n in found.items()]
    loads = [f'    {n} = ({t}*)({e});' for (t, e), n in found.items()]
    return ['\n'.join([lines[0]] + body[:k] + decls + loads + text.split('\n') + [lines[-1]])]


def stack_swaps(code):
    """[code] with two pointer arguments a call passes on the stack (the
    9th and later) swapped: the lift can mix up two constants stored to
    the parameter area (fn_00d81b68: hkClass constructor fn_00c92cd0,
    the 9th and 11th arguments). At most 6."""
    lines = code.split('\n')
    out = []
    for i, l in enumerate(lines):
        spans = _call_args(l)
        if len(spans) < 10:
            continue
        args = [l[a:b] for a, b in spans]
        ptrs = [k for k in range(8, len(args)) if args[k].strip().startswith('(void*)')]
        for x, y in itertools.combinations(ptrs, 2):
            new = list(args)
            new[x], new[y] = args[y], args[x]
            nl = l
            for k in range(len(spans) - 1, -1, -1):
                a, b = spans[k]
                nl = nl[:a] + new[k] + nl[b:]
            out.append('\n'.join(lines[:i] + [nl] + lines[i + 1:]))
    return out[:6]


PTR_TEST = re.compile(r'^(\s+)if \(\(int\)\((.+)\) (!=|==) \(int\)\(0\)\) \{$')


def _sum_terms(x):
    """(A, B, K) for x = `((int)(A) + (int)(B)) + K`, else None."""
    m = re.fullmatch(r'(\(.+\)) \+ (-?\d+)', x)
    if not m or _balanced(x, 0) != len(m.group(1)):
        return None
    inner = m.group(1)[1:-1]
    if not inner.startswith('(int)('):
        return None
    end = _balanced(inner, 5)
    if end is None or not inner[end:].startswith(' + (int)('):
        return None
    rest = inner[end + 3:]
    if _balanced(rest, 5) != len(rest):
        return None
    return inner[6:end - 1], rest[6:-1], m.group(2)


def ptr_hoists(code):
    """[code] with a null test of an element address held in a char*
    local: `if ((int)(((int)(A) + (int)(B)) + K) != (int)(0))`, the
    address then passed on, is `char* pN = (char*)(B) + (int)(A) + K;
    if (pN != 0)` with the uses of the address written pN (and with A
    and B the other way round). As int arithmetic GCC folds the K into
    the compare (`cmpwi rX,12`); the original tests the pointer itself
    (fn_00bf4d04: the last of an array of 12-byte records)."""
    lines = code.split('\n')
    out = []
    for i, l in enumerate(lines):
        m = PTR_TEST.match(l)
        if not m:
            continue
        x = m.group(2)
        t = _sum_terms(x)
        if not t:
            continue
        a, b, k = t
        n = f'pp{i}'
        if re.search(rf'\b{n}\b', code):
            continue
        tail = '\n'.join(lines[i + 1:])
        if x not in tail:
            continue
        tail = tail.replace(f'(void*)({x})', f'(void*)({n})').replace(x, f'(int)({n})')
        for base, idx in ((b, a), (a, b)):
            head = lines[:i] + [f'{m.group(1)}char* {n} = (char*)({base}) + (int)({idx}) + {k};',
                                f'{m.group(1)}if ({n} {m.group(3)} 0) {{']
            out.append('\n'.join(head) + '\n' + tail)
    return out[:4]


def _call_args(line):
    """[(start, end)] of the top-level arguments of the first call in line."""
    m = CALL.search(line)
    if not m:
        return []
    close = _balanced(line, m.end() - 1)
    if close is None:
        return []
    out, depth, start = [], 0, m.end()
    for k in range(m.end(), close - 1):
        depth += (line[k] == '(') - (line[k] == ')')
        if line[k] == ',' and depth == 0:
            out.append((start, k))
            start = k + 1
    out.append((start, close - 1))
    return [(a + (line[a] == ' '), b) for a, b in out if b > a]


def hoist_args(code):
    """Call arguments that only read memory (a field or a global, no calls
    and no locals) read into a variable before the call: one statement
    earlier, and at the start of the body. GCC then schedules the load
    before a preceding store to a local, as the original does
    (fn_00143890: lwz r3 before stw r0 to the local, then clrldi)."""
    lines = code.split('\n')
    k = 1
    while k < len(lines) - 1 and DECL.fullmatch(lines[k]):
        k += 1                                           # declarations stay first
    out, n = [], 0
    for i in range(k, len(lines) - 1):
        line = lines[i]
        args = []
        for a, b in _call_args(line):
            arg = line[a:b]
            m = re.fullmatch(r'\(([\w ]+\*?)\)\((.*)\)', arg)
            inner = m.group(2) if m and _balanced(arg, len(m.group(1)) + 2) == len(arg) else arg
            if ('->' in inner or 'g_' in inner or 'FIELD(' in inner) and not CALL.search(inner) \
                    and not re.search(r'\b(?:l|v\d+|t\d+)\b', inner) and not re.fullmatch(r'\(?&[^()]*\)?', inner):
                args.append((a, b, m.group(1) if m and inner is not arg else None, inner))
        if not args:
            continue
        ind = re.match(r'\s*', line).group(0)
        new, decls = line, []
        for a, b, cast, inner in reversed(args):
            name = f'h{n}'
            n += 1
            decls.insert(0, f'{ind}__typeof__({inner}) {name} = {inner};')
            new = new[:a] + (f'({cast})({name})' if cast else name) + new[b:]
        prev = i - 1
        if prev >= k and re.match(r'\s*', lines[prev]).group(0) == ind and lines[prev].endswith(';'):
            out.append('\n'.join(lines[:prev] + decls + [lines[prev], new] + lines[i + 1:]))
        if ind == '    ' and i > k:
            out.append('\n'.join(lines[:k] + decls + lines[k:i] + [new] + lines[i + 1:]))
        out.append('\n'.join(lines[:i] + decls + [new] + lines[i + 1:]))
        if len(out) >= 12:
            break
    return [v for v in dict.fromkeys(out) if v != code]


ZERO_STORE = re.compile(r'(\ba\d+|\(&g_[0-9a-f]{8}_\d+\))->(f_[0-9a-f]+) = \(u32\)\(0\);')


def zero_store_groups(address):
    """[{offset}]: the word stores of the original at `address` grouped by
    the `li rX,0` that set the stored register, when there are two or more
    such zeros: GCC loads a zero of its own for float members set to 0.0f
    (stored through an integer register), so one group is the floats."""
    if 'orig' not in _W or 'functions' not in _W:
        return []
    a = int(address, 16)
    size = _W['functions'].get(a)
    if not size:
        return []
    words = struct.unpack(f'>{size // 4}I', _W['orig'].read(a, size))
    zero, groups, n, bytewise = {}, defaultdict(set), 0, set()
    for w in words:
        op, rs, ra = w >> 26, (w >> 21) & 31, (w >> 16) & 31
        if op == 14 and ra == 0 and w & 0xFFFF == 0:          # li rD,0
            n += 1
            zero[rs] = n
        elif op in (36, 38, 44, 54, 37):                     # stores read rS
            if op in (36, 38, 44) and rs in zero:
                d = w & 0xFFFF
                groups[zero[rs]].add(d - ((d & 0x8000) << 1))
                if op != 36:
                    bytewise.add(zero[rs])
        elif op == 31 and (w >> 1) & 1023 == 444 and rs == (w >> 11) & 31:   # mr rA,rS
            if rs in zero:
                zero[ra] = zero[rs]
            else:
                zero.pop(ra, None)
        elif op == 18 and w & 1:                             # a call clobbers r0, r3-r12
            for r in [0] + list(range(3, 13)):
                zero.pop(r, None)
        elif op == 31 or op in (21, 24, 25, 26, 27, 28, 29, 30):   # rA results
            zero.pop(ra if op != 31 or (w >> 1) & 1023 in (444, 28, 60, 124, 476, 284, 316, 412, 24, 536, 792, 824, 26, 922, 954, 986) else rs, None)
        else:
            zero.pop(rs, None)
    # A zero also stored by stb/sth is an integer's: the floats are the
    # members of the other groups (fn_0049b1b8's byte has its own zero).
    if len(groups) < 2:
        return []
    out = [g for k, g in groups.items() if k not in bytewise]
    ints = set().union(*(g for k, g in groups.items() if k in bytewise)) if bytewise else set()
    if bytewise and out:
        out.append(set().union(*out) - ints)
    return [g for g in out if g]


def float_zeros(decls, code):
    """[(decls, code)]: u32 members the code only ever sets to 0 declared
    float, all of them and each alone. GCC then loads a fresh 0 for their
    stores (li r0,0) instead of reusing a register it knows holds 0, as the
    original does for floats set to 0.0f (fn_008f08d0, fn_00280624)."""
    header = code.split('\n', 1)[0]
    address = re.search(r'\bfn_([0-9a-f]{8})\(', header).group(1)
    found = []
    for base, field in dict.fromkeys(ZERO_STORE.findall(code)):
        use = re.escape(base) + r'->' + field + r'\b'
        if len(re.findall(use, code)) != len(re.findall(use + r' = \(u32\)\(0\);', code)):
            continue                                     # read too, or stored another value
        if base.startswith('a'):
            tag = f'unk_{address}_{base}'
        else:
            g = re.search(r'g_[0-9a-f]{8}_\d+', base).group(0)
            m = next((re.match(rf'extern (\w+) {g};', d) for d in decls if re.match(rf'extern \w+ {g};', d)), None)
            if not m:
                continue
            tag = m.group(1)
        if any(d.startswith(f'struct {tag} {{') and f'\n    u32 {field};' in d for d in decls):
            found.append((tag, field))
    if not found:
        return []
    sets = [found] + ([[f] for f in found][:4] if len(found) > 1 else [])
    # The fields each zero register of the original stores (the floats are
    # one of these groups): fn_0049b1b8.
    for g in zero_store_groups(address):
        s = [(tag, f) for tag, f in found if int(f[2:], 16) in g]
        if s and s not in sets:
            sets.insert(1, s)
    out = []
    for s in sets:
        new = []
        for d in decls:
            for tag, field in s:
                if d.startswith(f'struct {tag} {{'):
                    d = d.replace(f'\n    u32 {field};', f'\n    float {field};')
            new.append(d)
        out.append(new)
    return out


BOOL_STORE = re.compile(r'(?:->|\bl\.)(f_[0-9a-f]+) = \(u8\)\(([01])\);')


BYTE_STORE = re.compile(r'\(\(u8\*\)(\([^;]*?\))\)\[(\d+)\] = \(u8\)\(([01])\);')


def bool_bytes(code):
    """The code with byte stores of 0 or 1 through a cast, ((u8*)(X))[N],
    made bool stores, all at once (fn_0090da0c), as bool_fields does for
    members."""
    new = BYTE_STORE.sub(r'((bool*)\1)[\2] = \3;', code)
    return [new] if new != code else []


def bool_fields(decls, code):
    """[decls]: u8 members the code only ever sets to 0 or 1 declared bool,
    all of them and each alone. A store to a bool member is scheduled
    differently: the original restores saved registers before it, where a
    u8 store keeps them for the epilogue (fn_009259e0 and nine like it).
    Members of the local struct `l` too: a flag passed by address and
    tested after the call (fn_003678a4, 26 copies)."""
    found = []
    for field in dict.fromkeys(f for f, _ in BOOL_STORE.findall(code)):
        stores = re.findall(r'(?:->|\bl\.)' + field + r' = ([^;]+);', code)
        if any(not re.fullmatch(r'\(u8\)\([01]\)', x) for x in stores):
            continue
        if any(f'\n    u8 {field};' in d for d in decls if d.startswith('struct ')):
            found.append(field)
    if not found:
        return []
    sets = [found] + ([[f] for f in found][:4] if len(found) > 1 else [])
    out = []
    for fs in sets:
        new = []
        for d in decls:
            if d.startswith('struct '):
                for f in fs:
                    d = d.replace(f'\n    u8 {f};', f'\n    bool {f};')
            new.append(d)
        out.append(new)
    return out



CONST_STORE = re.compile(r'(\s+)(.+?) = \((u8|s8|u16|s16|u32|s32|int|bool)\)\((-?(?:0x)?[0-9a-f]+)\);')
NARROW = {'u8', 's8', 'u16', 's16', 'bool'}


def _wide_orders(lines, which):
    """lines with, in each run of constant stores, the narrow stores of a
    constant that come before its first wide store moved: which = 'end'
    (to the end of the run), 'after' (just after that wide store) or
    'front' (that wide store moved before them)."""
    out, i, changed = [], 0, False
    while i < len(lines):
        m = CONST_STORE.fullmatch(lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        j = i
        while j < len(lines) and (mm := CONST_STORE.fullmatch(lines[j])) and mm.group(1) == m.group(1):
            j += 1
        run = lines[i:j]
        info = [CONST_STORE.fullmatch(l) for l in run]
        for c in dict.fromkeys(x.group(4) for x in info):
            idx = [k for k, x in enumerate(info) if x.group(4) == c]
            wide = [k for k in idx if info[k].group(3) not in NARROW]
            if not wide:
                continue
            first = wide[0]
            narrow = [k for k in idx if k < first]
            if not narrow:
                continue
            moved = [run[k] for k in narrow]
            if which == 'front':
                rest = [l for k, l in enumerate(run) if k != first]
                pos = narrow[0]
                run = rest[:pos] + [run[first]] + rest[pos:]
            else:
                rest = [l for k, l in enumerate(run) if k not in narrow]
                pos = len(rest) if which == 'end' else rest.index(run[first]) + 1
                run = rest[:pos] + moved + rest[pos:]
            info = [CONST_STORE.fullmatch(l) for l in run]
            changed = True
        out += run
        i = j
    return out if changed else None


def wide_consts(decls, code):
    """[(decls, code)]: a constant stored to a narrow member (u8/u16) before
    a word member gets a register of its own in our build (CSE reuses a
    wider register for a narrower store, not the other way round), where
    the original loads it once: the source stored the word first
    (fn_0042351c). The narrow stores moved after the first word store of
    the same constant (to the run's end, or just after it, or that word
    store moved before them), each with u32 members only ever set to 0
    declared void* (globals', parameters', both) so the stores do not
    depend on each other and the scheduler keeps their order."""
    lines = code.split('\n')
    header = lines[0]
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', header)
    if not m0:
        return []
    address = m0.group(1)
    orders = []
    for which in ('end', 'after', 'front'):
        v = _wide_orders(lines, which)
        if v is not None:
            orders.append('\n'.join(v))
    orders = list(dict.fromkeys(orders))
    if not orders:
        return []
    # u32 members stored only as 0 and never read: candidates for void*.
    found = []
    for base, field in dict.fromkeys(ZERO_STORE.findall(code)):
        use = re.escape(base) + r'->' + field + r'\b'
        if len(re.findall(use, code)) != len(re.findall(use + r' = \(u32\)\(0\);', code)):
            continue
        if base.startswith('a'):
            tag = f'unk_{address}_{base}'
        else:
            g = re.search(r'g_[0-9a-f]{8}_\d+', base).group(0)
            mm = next((re.match(rf'extern (\w+) {g};', d) for d in decls if re.match(rf'extern \w+ {g};', d)), None)
            if not mm:
                continue
            tag = mm.group(1)
        if any(d.startswith(f'struct {tag} {{') and f'\n    u32 {field};' in d for d in decls):
            found.append((base, tag, field))
    sets = [[]]
    if found:
        glob = [f for f in found if not f[0].startswith('a')]
        par = [f for f in found if f[0].startswith('a')]
        for s in (glob, par, found):
            if s and s not in sets:
                sets.append(s)
    out = []
    for s in sets:
        nd = []
        for d in decls:
            for base, tag, field in s:
                if d.startswith(f'struct {tag} {{'):
                    d = d.replace(f'\n    u32 {field};', f'\n    void* {field};')
            nd.append(d)
        for v in orders:
            for base, tag, field in s:
                v = v.replace(f'{base}->{field} = (u32)(0);', f'{base}->{field} = (void*)(0);')
            out.append((nd, v))
            # ... and u8 members set only to 0/1 as bool (bool_fields:
            # their stores schedule after the restores, fn_00069a7c).
            for bd in bool_fields(nd, v)[:2]:
                out.append((bd, v))
    return out



LOAD_ARG = re.compile(r'\((\w[\w ]*\**)\)\((.*)\)')


def _call_args_b(line):
    """(start, end, [(start, end)]) of the first call's argument list in
    line and of each top-level argument, or None."""
    m = CALL.search(line)
    if not m:
        return None
    depth, args, start = 0, [], m.end()
    for i in range(m.end(), len(line)):
        c = line[i]
        if c == '(':
            depth += 1
        elif c == ')':
            if depth == 0:
                args.append((start, i))
                return m.end(), i, args
            depth -= 1
        elif c == ',' and depth == 0:
            args.append((start, i))
            start = i + 1
    return None


def hoist_args_b(code, limit=6):
    """A call argument read from memory (`(T)(a1->f_194)`) held in a
    variable set before the assignments just before the call: GCC's
    combine pass will not merge the zero extension of a pointer argument
    into its load across a store, so the original's `lwz; ...; stw;
    clrldi; bl` comes from `p = g->f; l.f_0 = 0; f(p, &l)`
    (fn_00143890). [] if no call has such an argument after assignments."""
    lines = code.split('\n')
    out = []
    for i, line in enumerate(lines):
        parsed = _call_args_b(line)
        if not parsed or i == 0:
            continue
        ind = re.match(r'\s*', line).group(0)
        j = i
        while j > 1 and lines[j - 1].startswith(ind) and not lines[j - 1].startswith(ind + ' ') \
                and ASSIGN.match(lines[j - 1]) and not CALL.search(lines[j - 1]):
            j -= 1
        if j == i:
            continue
        loads = []
        for s, e in parsed[2]:
            text = line[s:e].strip()
            m = LOAD_ARG.fullmatch(text)
            if m and '->' in m.group(2) and not CALL.search(m.group(2)) and not re.search(r'&(?!g_)', m.group(2)) \
                    and _close(text, m.start(2) - 1) == len(text):
                loads.append((s, e, m.group(1), line[s:e].strip()))
        if not loads:
            continue
        def hoisted(chosen, at):
            new_line, decls = line, []
            for k, (s, e, ty, text) in sorted(enumerate(chosen), key=lambda x: -x[1][0]):
                name = f'h{i}_{k}'
                new_line = new_line[:s] + (' ' if line[s] == ' ' else '') + name + new_line[e:]
                decls.insert(0, f'{ind}{ty} {name} = {text};')
            return '\n'.join(lines[:at] + decls + lines[at:i] + [new_line] + lines[i + 1:])
        for at in dict.fromkeys([j, i - 1]):
            for ld in loads:
                out.append(hoisted([ld], at))
            if len(loads) > 1:
                out.append(hoisted(loads, at))
    return list(dict.fromkeys(out))[:limit]


ZERO_STORE_B = re.compile(r'^(\s*)(\w+|\(&g_[0-9a-f]{8}_\d+\))->f_([0-9a-f]+) = \(u32\)\(0\);$', re.M)


def float_zeros_b(decls, code, limit=4):
    """[(decls, code)]: u32 fields written only as zero (`p->f_f4 =
    (u32)(0)`) declared float and written `0.0f`. GCC reuses a register it
    knows holds zero for an integer store, but loads a fresh 0 (li r0,0)
    for a float one: the original's `li r0,0; stw r0` where ours stores a
    register just compared with zero (fn_008f08d0). [] if there is none."""
    first = code.split('\n', 1)[0]
    types = dict((v, t) for t, v in re.findall(r'(\w+)\* (a\d+)\b', first))
    text = '\n'.join(decls)
    for t, g in re.findall(r'^extern (\w+) (g_[0-9a-f]{8}_\d+);$', text, re.M):
        types[f'(&{g})'] = t
    fields = []                                          # [(struct type, base, field)]
    for m in ZERO_STORE_B.finditer(code):
        base, field = m.group(2), m.group(3)
        ty = types.get(base)
        if not ty or (ty, base, field) in fields:
            continue
        uses = len(re.findall(re.escape(f'{base}->f_{field}') + r'\b', code))
        stores = len(re.findall(r'^\s*' + re.escape(f'{base}->f_{field} = (u32)(0);') + '$', code, re.M))
        if uses != stores or re.search(rf'\bf_{field}\b', code.replace(f'{base}->f_{field}', '')):
            continue
        if not re.search(rf'^struct {ty} \{{[^}}]*^    u32 f_{field};$', text, re.M):
            continue
        fields.append((ty, base, field))
    if not fields:
        return []

    def apply(chosen):
        new_text, new_code = text, code
        for ty, base, field in chosen:
            m = re.search(rf'^struct {ty} \{{[^}}]*?^    u32 f_{field};$', new_text, re.M)
            if not m:
                return None
            new_text = new_text[:m.end() - len(f'u32 f_{field};')] + f'float f_{field};' + new_text[m.end():]
            new_code = new_code.replace(f'{base}->f_{field} = (u32)(0);', f'{base}->f_{field} = 0.0f;')
        return new_text.split('\n'), new_code
    choices = [fields] + ([[f] for f in fields] if len(fields) > 1 else [])
    return [r for r in (apply(c) for c in choices[:limit]) if r]


VEC_CALL = re.compile(r'\bvec_(\w+)\(')


def _args_at(text, open_paren):
    """[(start, end)] of the top-level arguments of the call whose '(' is
    at text[open_paren], or None if unbalanced."""
    depth, args, start = 0, [], open_paren + 1
    for i in range(open_paren + 1, len(text)):
        c = text[i]
        if c in '({':
            depth += 1
        elif c in ')}':
            if depth == 0:
                args.append((start, i))
                return args
            depth -= 1
        elif c == ',' and depth == 0:
            args.append((start, i))
            start = i + 1
    return None


SHIFT_MUL = re.compile(r'\((?P<t>int|u32)\)\(\(int\)\(\(u32\)\((?P<e>.+?)\) << (?P<a>\d+)\) (?P<op>[-+]) '
                       r'\(int\)\(\(u32\)\((?P=e)\) << (?P<b>\d+)\)\)')


def shift_mults(code):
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
        return f'({m.group("t")})((u32)({e}) * {a - b if m.group("op") == "-" else a + b})'
    new = SHIFT_MUL.sub(rep, code)
    return [new] if new != code else []


def bool_params(code):
    """[code] with a parameter the function stores as a byte, `(u8)(aN)` or
    `(u8)(int)(aN)`, declared bool (each such parameter alone, then all):
    GCC then tests it as the original does (fn_000da904: cmpdi where an
    int or pointer parameter gives cmpwi). [] if there is none."""
    head, _, body = code.partition('\n')
    m = re.match(r'^(.*?\bfn_[0-9a-f]{8}\()(.*)(\)(?: throw\(\))? \{)$', head)
    if not m or not m.group(2).strip() or m.group(2) == 'void':
        return []
    params = [p.strip() for p in m.group(2).split(',')]
    names = []
    for i, p in enumerate(params):
        n = re.search(r'\b(a\d+)$', p)
        if n and re.search(rf'\(u8\)(?:\(int\))?\({n.group(1)}\)', body) and not p.startswith('bool '):
            names.append(i)
    out = []
    for sub in [[i] for i in names] + ([names] if len(names) > 1 else []):
        ps = list(params)
        for i in sub:
            ps[i] = 'bool ' + re.search(r'\b(a\d+)$', ps[i]).group(1)
        out.append(m.group(1) + ', '.join(ps) + m.group(3) + '\n' + body)
    return out


def _orig_frame(address):
    """The original's frame size (its stdu r1,-F(r1)), or None."""
    size = _W.get('functions', {}).get(address) if _W else None
    if not size:
        return None
    for w in struct.unpack(f'>{size // 4}I', _W['orig'].read(address, size))[:12]:
        if w >> 16 == 0xf821 and w & 3 == 1:
            return -((w & 0xfffc) - 0x10000 if w & 0x8000 else w & 0xfffc)
    return None


def param_homes(decls, code, address, frame=None):
    """[(decls, code)] with members of the local l that lie past the
    original's frame, in the caller's parameter save area (48 + 8k bytes
    past it), written as the address of parameter k: the original takes a
    parameter's address (`f(&a1, 1)`), GCC stores the parameter to its home
    slot, and the frame keeps its minimum size (fn_00c9f120: `u8 a1`,
    stb r4,168(r1) in a 112-byte frame; fn_0001f324: a1 and a2). The
    lifter's l starts at 112(r1). The parameter takes the member's type."""
    frame = frame or _orig_frame(address)
    name = f'struct unk_{address:08x}_l {{'
    di = next((i for i, d in enumerate(decls) if d.startswith(name)), None)
    if not frame or di is None:
        return []
    head, _, body = code.partition('\n')
    m = re.match(r'^(.*?\bfn_[0-9a-f]{8}\()(.*)(\)(?: throw\(\))? \{)$', head)
    if not m:
        return []
    params = [p.strip() for p in m.group(2).split(',')] if m.group(2) not in ('', 'void') else []
    members = re.findall(r'^    (\w[\w ]*?) (f_([0-9a-f]+));$', decls[di], re.M)
    homes = {}
    for t, f, off in members:
        s = 112 + int(off, 16) - frame - 48
        if s < 0 or s % 8 or s // 8 >= len(params):
            continue
        k = s // 8
        n = re.search(r'\b([af]\d+)$', params[k])            # a float too: its own name (fn_00a77ccc)
        if not n or n.group(1)[0] == 'a' and n.group(1) != f'a{k}':
            continue
        homes[f] = (t, k, n.group(1))
    if not homes:
        return []
    new_body = body
    for f, (t, k, n) in homes.items():
        # drop the store of the parameter into the member, keep the rest
        new_body = re.sub(rf'^    l\.{f} = (?:\({re.escape(t)}\)\({n}\)|{n});\n', '', new_body, flags=re.M)
        new_body = re.sub(rf'\bl\.{f}\b', n, new_body)
        params[k] = f'{t} {n}'
    left = [f for _, f, _ in members if f not in homes]
    d2 = list(decls)
    if not any(re.search(rf'\bl\.{f}\b', new_body) for f in left) and not re.search(r'\(&l\)|\bl\b(?!\.)', new_body.replace('    unk_', '')):
        new_body = re.sub(rf'^    unk_{address:08x}_l l;\n', '', new_body, flags=re.M)
    new = m.group(1) + ', '.join(params) + m.group(3) + '\n' + new_body
    return [(d2, new)] if new != code else []


def _top_split(s):
    """s split at its top-level commas."""
    parts, depth, start = [], 0, 0
    for i, c in enumerate(s):
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
        elif c == ',' and depth == 0:
            parts.append(s[start:i].strip())
            start = i + 1
    return parts + [s[start:].strip()]


def offset_fields(code):
    """[(new declarations, code)]: FIELD(T, B + K, D), a field at D in a
    record at a constant K from a base B (a variable or any expression),
    read as a member of that record, ((ofs*)((char*)(B) + K))->v. GCC folds
    K + D into one displacement for the FIELD form; through the record it
    adds K first (fn_0002d404: addi -16, then lwz 8, a header before a
    block; fn_009a010c: a member's pointer + 36, then lhz 6). [] if there
    is none."""
    decls, seen, out, i = [], set(), [], 0
    fa = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    tag = fa.group(1) if fa else 'x'                     # names unique in a src/perm file
    while True:
        j = code.find('FIELD(', i)
        if j < 0:
            out.append(code[i:])
            break
        k = j + 5
        depth, e = 0, None
        for n in range(k, len(code)):
            if code[n] == '(':
                depth += 1
            elif code[n] == ')':
                depth -= 1
                if depth == 0:
                    e = n
                    break
        args = _top_split(code[k + 1:e]) if e else []
        m = re.fullmatch(r'(.+) \+ (-?\d+)', args[1]) if len(args) == 3 else None
        if not m or not re.fullmatch(r'[1-9]\d*', args[2]) or m.group(1).count('(') != m.group(1).count(')') \
                or not re.fullmatch(r'\w+\*?', args[0]):
            out.append(code[i:j + 6])
            i = j + 6
            continue
        t, d = args[0], args[2]
        base = m.group(1)
        base = base[7:] if base.startswith('(char*)') and re.fullmatch(r'\w+', base[7:]) else base
        name = f'ofs_{tag}_{d}_{re.sub(r"\W", "p", t)}'
        if name not in seen:
            seen.add(name)
            decls.append(f'struct {name} {{\n    char pad_0[{d}];\n    {t} v;\n}};')
        out.append(code[i:j] + f'(({name}*)((char*)({base}) + {m.group(2)}))->v')
        i = e + 1
    new = ''.join(out)
    return [(decls, new)] if new != code else []


MODULO = re.compile(r'\((?P<t>int|u32)\)\((?P<x>.+?) - \((?P=t)\)\(\((?P=t)\)\((?P=x) / (?P<y>.+?)\) \* (?P=y)\)\)')


def modulos(code):
    """[code] with a remainder the lifter wrote from GCC's divide, multiply
    and subtract, `(int)(X - (int)((int)(X / Y) * Y))`, written as X % Y:
    the same instructions, with the multiply's operands in the original's
    order (fn_00a79b54: mullw r0,r0,r11). [] if there is none."""
    def rep(m):
        x, y = m.group('x'), m.group('y')
        if x.count('(') != x.count(')') or y.count('(') != y.count(')'):
            return m.group(0)
        return f'({m.group("t")})({x} % {y})'
    new = MODULO.sub(rep, code)
    return [new] if new != code else []


def _vcall_args(body, at):
    """The argument strings of the call whose '(' is at body[at], or None."""
    depth, start, args = 0, at + 1, []
    for j in range(at, len(body)):
        c = body[j]
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
            if depth == 0:
                tail = body[start:j].strip()
                return args + [tail] if tail or args else args
        elif c == ',' and depth == 1:
            args.append(body[start:j].strip())
            start = j + 1
    return None


def wide_virtual_params(decls, code, limit=4):
    """[(decls, code)] with an int parameter that the function only passes
    on to virtual calls declared long long, in the function and in every
    declaration of that virtual taking an int there: the original passes
    the register on as it came (mr where ours has extsw, fn_00dcc4fc).
    lift.wide_params does this for direct calls. Each parameter alone,
    then all."""
    m = re.match(r'^(.*?\w+\()(.*?)(\)(?: throw\(\))? \{)$', code.split('\n', 1)[0])
    if not m or not m.group(2) or m.group(2) == 'void' or '->vf' not in code:
        return []
    params = [x.strip() for x in m.group(2).split(',')]
    body = code.split('\n', 1)[1]
    found = {}
    for k, prm in enumerate(params):
        pm = re.fullmatch(r'(int|u32) (a\d+)', prm)
        if not pm:
            continue
        ty, name = pm.groups()
        uses = []
        for cm in re.finditer(r'->(vf\d+)\(', body):
            args = _vcall_args(body, cm.end() - 1) or []
            uses += [(cm.group(1), i) for i, a in enumerate(args) if a == f'({ty})({name})']
        if uses and len(uses) == len(re.findall(rf'\b{name}\b', body)):
            found[k] = uses
    sets = [[k] for k in found] + ([list(found)] if len(found) > 1 else [])
    out = []
    for sel in sets:
        ps, text, ds = list(params), body, list(decls)
        for k in sel:
            ty, name = params[k].split()
            ps[k] = f'long long {name}'
            text = text.replace(f'({ty})({name})', name)
            for vf, i in set(found[k]):
                def widen(dm, i=i):
                    types = [t.strip() for t in dm.group(3).split(',')]
                    if i >= len(types) or types[i] not in ('int', 'u32'):
                        return dm.group(0)
                    types[i] = 'long long'
                    return f'{dm.group(1)}{dm.group(2)}({", ".join(types)});'
                ds = [re.sub(rf'(virtual [\w*]+ )({vf})\(([^)]*)\);', widen, d) for d in ds]
        if ds != list(decls):
            out.append((ds, '\n'.join([m.group(1) + ', '.join(ps) + m.group(3), text])))
    return out[:limit]


_MEMBER_STORE = re.compile(r'^( +)(\w+|\(&g_\w+\))->f_([0-9a-f]+) = \((u32|int|u16|u8|void\*)\)\((-?\d+|0x[0-9a-f]+)\);$')
_MI_SIZE = {'u32': 4, 'int': 4, 'void*': 4, 'u16': 2, 'u8': 1}


def member_inits(decls, code, limit=4):
    """[(decls, code)] with a run of three or more constant stores to
    members of one object written as an inline member function of a
    struct laid out at those offsets, which sets them in offset order:
    GCC then sets the constants up as the original's inlined constructor
    did (fn_00e643c8: the zero in r11, hoisted to the entry). Each run
    alone, then all."""
    lines = code.split('\n')
    runs, i = [], 0
    while i < len(lines):
        m = _MEMBER_STORE.match(lines[i])
        j = i
        while m and j + 1 < len(lines):
            n = _MEMBER_STORE.match(lines[j + 1])
            if not n or n.group(1) != m.group(1) or n.group(2) != m.group(2):
                break
            j += 1
        if m and j - i >= 2:
            stores = [_MEMBER_STORE.match(l) for l in lines[i:j + 1]]
            offs = [int(x.group(3), 16) for x in stores]
            if len(set(offs)) == len(offs):
                runs.append((i, j, stores))
        i = j + 1
    out = []
    sel = [[r] for r in runs] + ([runs] if len(runs) > 1 else [])
    for chosen in sel:
        new, ds = list(lines), list(decls)
        for i, j, stores in sorted(chosen, key=lambda r: -r[0]):
            fields = sorted((int(x.group(3), 16), x.group(4), x.group(5)) for x in stores)
            if any(o + _MI_SIZE[t] > o2 for (o, t, _), (o2, _, _) in zip(fields, fields[1:])):
                break
            tag = f'mi_{abs(hash((code.split(chr(10), 1)[0], i))) % 10**8:08d}'
            body, pos = [], 0
            for o, t, _ in fields:
                if o > pos:
                    body.append(f'char pad_{pos:x}[{o - pos}];')
                body.append(f'{t} f_{o:x};')
                pos = o + _MI_SIZE[t]
            sets = ' '.join(f'f_{o:x} = ({t})({v});' for o, t, v in fields)
            ds.append(f'struct {tag} {{ {" ".join(body)} void init() {{ {sets} }} }};')
            new[i:j + 1] = [f'{stores[0].group(1)}(({tag}*)({stores[0].group(2)}))->init();']
        else:
            out.append((ds, '\n'.join(new)))
    return out[:limit]


def wide_mixed_params(code, calls, limit=4):
    """[(code, calls)] with an int parameter passed on to calls and also
    used elsewhere declared long long, as the callees' parameters there;
    its other uses keep the int cast (fn_00525adc: `if (a1 != -1)
    stub(a1)`, mr where ours has extsw). lift.wide_params takes only
    parameters used in calls alone. Each parameter alone, then all."""
    m = re.match(r'^(.*?\w+\()(.*?)(\)(?: throw\(\))? \{)$', code.split('\n', 1)[0])
    if not m or not m.group(2) or m.group(2) == 'void':
        return []
    params = [x.strip() for x in m.group(2).split(',')]
    body = code.split('\n', 1)[1]
    names = {key: callee_name(key, local) for key, (_, _, local) in calls.items()}
    found = {}
    for k, prm in enumerate(params):
        pm = re.fullmatch(r'(int|u32) (a\d+)', prm)
        if not pm:
            continue
        ty, name = pm.groups()
        if re.search(rf'&{name}\b|\b{name}\s*(?:[-+*/|&^]?=(?!=)|\+\+|--)', body):
            continue
        uses = []
        for key, fname in names.items():
            for _, _, args in _call_spans(body, fname):
                uses += [(key, i) for i, arg in enumerate(args) if arg == f'({ty})({name})']
        total = len(re.findall(rf'\b{name}\b', body))
        if uses and len(uses) < total:
            found[k] = uses
    sets = [[k] for k in found] + ([list(found)] if len(found) > 1 else [])
    out = []
    for sel in sets:
        ps, new, text = list(params), dict(calls), body
        for k in sel:
            ty, name = params[k].split()
            ps[k] = f'long long {name}'
            for key, fname in names.items():
                for st, en, args in reversed(_call_spans(text, fname)):
                    if f'({ty})({name})' in args:
                        a2 = ['@@W@@' if a == f'({ty})({name})' else a for a in args]
                        text = text[:st] + f'{fname}({", ".join(a2)})' + text[en:]
            text = text.replace(f'({ty})({name})', '@@C@@')
            text = re.sub(rf'\b{name}\b', f'({ty})({name})', text)
            text = text.replace('@@C@@', f'({ty})({name})').replace('@@W@@', name)
            for key, i in found[k]:
                rtype, types, local = new[key]
                t2 = list(types)
                t2[i] = 'long long'
                new[key] = (rtype, tuple(t2) if isinstance(types, tuple) else t2, local)
        out.append(('\n'.join([m.group(1) + ', '.join(ps) + m.group(3), text]), new))
    return out[:limit]


def wide_ptr_args(code, calls, limit=4):
    """[(code, calls)] with an int callee parameter that some call passes a
    pointer (`(int)(t2)`, t2 a void*) declared long long and those pointers
    passed as u32: the original zero-extends the pointer (clrldi) and
    passes its int arguments as they are (fn_003fcb74: stub(a0, a1) and
    stub(a0, vf7()), `clrldi r4,r3,32` where ours has extsw). Each
    parameter alone, then all."""
    head, _, body = code.partition('\n')
    ptrs = set(re.findall(r'\b\w+ ?\*+ ?(\w+)(?=[,;)=])', head + '\n' + '\n'.join(
        l for l in body.split('\n') if re.match(r'^    [\w:]+ ?\*+ ?\w+;$', l))))
    if not ptrs:
        return []
    names = {key: callee_name(key, local) for key, (_, _, local) in calls.items()}
    found = []
    for key, fname in names.items():
        rtype, types, local = calls[key]
        spans = _call_spans(body, fname)
        for i, ty in enumerate(types):
            if ty != 'int':
                continue
            if any(len(args) > i and re.fullmatch(r'\(int\)\((\w+)\)', args[i])
                   and re.fullmatch(r'\(int\)\((\w+)\)', args[i]).group(1) in ptrs for _, _, args in spans):
                found.append((key, i))
    if not found:
        return []
    sets = [[x] for x in found] + ([found] if len(found) > 1 else [])
    out = []
    for sel in sets:
        new, text = dict(calls), body
        for key, i in sel:
            fname = names[key]
            for st, en, args in reversed(_call_spans(text, fname)):
                if len(args) <= i:
                    continue
                pm = re.fullmatch(r'\(int\)\((\w+)\)', args[i])
                if pm and pm.group(1) in ptrs:
                    a2 = list(args)
                    a2[i] = f'(u32)({pm.group(1)})'
                    text = text[:st] + f'{fname}({", ".join(a2)})' + text[en:]
            rtype, types, local = new[key]
            t2 = list(types)
            t2[i] = 'long long'
            new[key] = (rtype, tuple(t2) if isinstance(types, tuple) else t2, local)
        out.append((head + '\n' + text, new))
    return out[:limit]


_GUARD_INC = re.compile(r'^(    )\(&(g_[0-9a-f]{8}_\d+)\)->f_0 = \(u64\)\(\(&\2\)->f_0 \+ 1\);$')


def static_guards(code):
    """(code, guards) with the lift's chain of template static member
    guards in a static initializer (`G = G + 1; if (G != 1) { rest }
    init; rest` at the top level, the rest copied) written as the source's
    `if (++G == 1) { init }` blocks, or None (fn_00b84e20). guards: the
    guard globals and the globals their blocks set."""
    lines = code.split('\n')
    starts = [i for i, l in enumerate(lines) if _GUARD_INC.match(l)]
    if not starts:
        return None
    out, i, names = lines[:starts[0]], starts[0], set()
    while i < len(lines):
        m = _GUARD_INC.match(lines[i])
        if not m:
            if lines[i].strip() == 'return;' and i + 1 < len(lines) and lines[i + 1] == '}':
                i += 1
                continue
            out.append(lines[i])
            i += 1
            continue
        g = m.group(2)
        if i + 1 >= len(lines) or lines[i + 1] != f'    if ((&{g})->f_0 != 1) {{':
            return None
        j = i + 2
        depth = 1
        while j < len(lines) and depth:
            depth += lines[j].count('{') - lines[j].count('}')
            j += 1
        # lines[j-1] closes the if; the guarded statements follow, to the
        # next guard or the end of the function
        k = j
        while k < len(lines) and not _GUARD_INC.match(lines[k]) and lines[k] != '}':
            k += 1
        body = [l for l in lines[j:k] if l.strip() != 'return;']
        if not body or any(not l.startswith('    ') or l.startswith('     ') for l in body):
            return None
        names.add(g)
        names |= set(re.findall(r'\bg_[0-9a-f]{8}_\d+\b', ' '.join(body)))
        out += [f'    if (++(&{g})->f_0 == 1) {{'] + ['    ' + l for l in body] + ['    }']
        i = k
    return '\n'.join(out), names


def defined_except(decls, names):
    """defined_globals, but the globals in names stay extern."""
    return [d if any(re.search(rf'\b{n};$', d) for n in names) else
            re.sub(r'^extern (?!char )(\S.*\bg_[0-9a-f]{8}_\d+;)$', r'\1', d) for d in decls]


_CALL_STMT = re.compile(r'^(?:\w+ = )?(fn_[0-9a-f]{8}|stub_[0-9a-f]{8})(?:_\d+)?\((.*)\);$')


def join_tails(code):
    """[code] with an early-return if whose last statements are the same
    calls and return as the function's end written as an if (or if/else)
    before one copy of that tail: GCC copies a short tail into both
    branches, and the lift writes both copies, the second taking a stale
    argument register as an extra argument (fn_008c156c: `if (c != 2) {
    f(&x, -1); return 0; } g(&y, -1); f(&x); return 0;` is `if (c == 2)
    g(&y, -1); f(&x); return 0;`). The copy with fewer arguments is
    kept. [] if none."""
    lines = code.split('\n')
    if len(lines) < 6 or lines[-1] != '}':
        return []
    out = []
    end = len(lines) - 1          # index of the closing brace
    ret = lines[end - 1]
    if not re.fullmatch(r'    return(?: .+)?;', ret):
        return []
    for i, l in enumerate(lines[1:end], 1):
        if not re.fullmatch(r'    if \(.*\) \{', l):
            continue
        depth, j = 1, i + 1
        while j < end and depth:
            depth += lines[j].count('{') - lines[j].count('}')
            j += 1
        close = j - 1             # lines[close] == '    }'
        if lines[close] != '    }' or lines[close - 1] != '    ' + ret:
            continue
        for k in (1, 2, 3):
            a = [x[8:] for x in lines[close - 1 - k:close - 1]]
            b = [x[4:] for x in lines[end - 1 - k:end - 1]]
            if any(x.startswith(' ') for x in a + b) or close - 1 - k <= i or end - 1 - k <= close:
                break
            ma = [_CALL_STMT.match(x) for x in a]
            mb = [_CALL_STMT.match(x) for x in b]
            if not all(ma) or not all(mb) or any(x.group(1) != y.group(1) for x, y in zip(ma, mb)):
                break
            tail = [x if len(_stmt_args(x)) <= len(_stmt_args(y)) else y for x, y in zip(a, b)]
            then = lines[i + 1:close - 1 - k]
            rest = ['    ' + x if x else x for x in lines[close + 1:end - 1 - k]]
            cond = l[8:-3]
            if then and rest:
                body = [l] + then + ['    } else {'] + rest + ['    }']
            elif rest:
                body = [f'    if (!({cond})) {{'] + rest + ['    }']
            elif then:
                body = [l] + then + ['    }']
            else:
                body = []
            out.append('\n'.join(lines[:i] + body + ['    ' + x for x in tail] + [ret, '}']))
    return out[:4]


def _stmt_args(stmt):
    m = _CALL_STMT.match(stmt)
    if not m:
        return []
    depth, args, cur = 0, [], ''
    for ch in m.group(2):
        if ch == ',' and depth == 0:
            args.append(cur); cur = ''
            continue
        depth += (ch == '(') - (ch == ')')
        cur += ch
    return args + ([cur] if cur.strip() else [])


_ELEM_SIZE = {'u8': 1, 's8': 1, 'char': 1, 'bool': 1, 'u16': 2, 's16': 2, 'short': 2, 'u32': 4, 's32': 4,
              'int': 4, 'float': 4, 'void*': 4, 'u64': 8, 's64': 8, 'double': 8, 'long long': 8}


def _top_terms(text):
    """The terms of a top-level sum a + b (+ ...), or [text]."""
    out, depth, last = [], 0, 0
    k = 0
    while k < len(text):
        ch = text[k]
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        elif depth == 0 and text.startswith(' + ', k):
            out.append(text[last:k])
            last = k + 3
            k += 3
            continue
        k += 1
    return out + [text[last:]]


def field_indexes(code):
    """[code] with FIELD(T, scaled index + base, D) (D a multiple of T's
    size, the index scaled by it) written as an array element,
    ((T*)(base))[i + D / size]: GCC then adds the index to the base in
    that order (fn_002ccef4: `add r4,r4,r3` where the FIELD form gives
    `add r4,r3,r4`). Every such place, then each alone (up to 4)."""
    spots = []
    for m in re.finditer(r'FIELD\(((?:\w+ )?\w+\*?), ', code):
        start = m.start() + len('FIELD')
        end = _balanced(code, start)
        if end is None:
            continue
        ty = m.group(1)
        size = _ELEM_SIZE.get(ty)
        if not size:
            continue
        inner = code[m.end():end - 1]
        # inner is "<base expr>, D": the last top-level comma
        depth, comma = 0, None
        for k, ch in enumerate(inner):
            depth += (ch == '(') - (ch == ')')
            if ch == ',' and depth == 0:
                comma = k
        if comma is None:
            continue
        expr, d = inner[:comma], inner[comma + 1:].strip()
        if not re.fullmatch(r'\d+', d) or int(d) % size:
            continue
        terms = _top_terms(expr)
        if len(terms) != 2:
            continue
        for n in (0, 1):
            t = terms[n]
            if t.startswith('(int)(') and _balanced(t, 5) == len(t):
                t = t[5:]
            si = _scaled_index(t)
            if not si or si[1] != size or (size == 1 and not re.fullmatch(r'\(?a\d+\)?|\(?[tv]\d+\)?', si[0])):
                continue
            base = terms[1 - n]
            k = int(d) // size
            idx = si[0] if not k else f'{si[0]} + {k}'
            spots.append((m.start(), end, f'(({ty}*)({base}))[{idx}]'))
            break
    if not spots:
        return []
    def make(chosen):
        text = code
        for s, e, new in sorted(chosen, reverse=True):
            text = text[:s] + new + text[e:]
        return text
    out = [make(spots)]
    if len(spots) > 1:
        out += [make([x]) for x in spots[:4]]
    return out


_SS_STORE = re.compile(r'^(\s+)(\(&g_[0-9a-f]{8}_\d+\)->|a\d+->|t\d+->)(f_[0-9a-f]+) = (.+);$')
_SS_TEMP = re.compile(r'^(\s+)([vt]\d+) = (.+);$')


def member_stores(code, least=3):
    """[code] with each run of `least` or more stores to members of one base
    (and temporaries loaded for them just before) written in member order
    with the temporaries inlined: a constructor or an initializer sets the
    members in declaration order, the lift lists them as scheduled
    (fn_006ab0ec: a static object's nine members, floats read through
    temporaries). Every run, then each alone (up to 4). [] if none."""
    lines = code.split('\n')
    runs, i = [], 0
    while i < len(lines):
        j, temps, stores, base = i, {}, [], None
        while j < len(lines):
            m = _SS_STORE.match(lines[j])
            if m and (base is None or m.group(2) == base) and (not stores or m.group(1) == stores[0][0]):
                base = m.group(2)
                stores.append((m.group(1), m.group(3), m.group(4)))
                j += 1
                continue
            t = _SS_TEMP.match(lines[j])
            if t and not stores and '(' in t.group(3) and not re.search(r'\bfn_|\bstub_|->vf', t.group(3)):
                temps[t.group(2)] = (j, t.group(3))
                j += 1
                continue
            break
        if len(stores) >= least:
            offs = [int(s[1][2:], 16) for s in stores]
            if offs != sorted(offs) and len(set(offs)) == len(offs):
                runs.append((i, j, temps, stores, base))
        i = max(j, i + 1)
    if not runs:
        return []

    def make(chosen):
        new = list(lines)
        for i, j, temps, stores, base in sorted(chosen, key=lambda r: -r[0]):
            after = '\n'.join(lines[j:])
            inl = {v: load for v, (_, load) in temps.items() if not re.search(rf'\b{v}\b', after)
                   and sum(len(re.findall(rf'\b{v}\b', e)) for _, _, e in stores) == 1}
            body = []
            for ind, f, e in sorted(stores, key=lambda s: int(s[1][2:], 16)):
                for v, load in inl.items():
                    e = re.sub(rf'\b{v}\b', f'({load})', e)
                body.append(f'{ind}{base}{f} = {e};')
            keep = [lines[k] for v, (k, _) in sorted(temps.items(), key=lambda x: x[1][0]) if v not in inl]
            new[i:j] = keep + body
        return '\n'.join(new)
    out = [make(runs)] + ([make([r]) for r in runs[:4]] if len(runs) > 1 else [])
    return list(dict.fromkeys(x for x in out if x != code))


def defined_objects(decls, code):
    """defined_globals for the globals whose address the code passes to a
    call (a static initializer's objects), the others kept extern (its
    constant records: fn_006ab0ec)."""
    passed = set(re.findall(r'\(void\*\)\(\(&(?:\(&)?(g_[0-9a-f]{8}_\d+)', code))
    return defined_except(decls, {n for n in re.findall(r'\b(g_[0-9a-f]{8}_\d+);$', '\n'.join(decls), re.M)} - passed)


def min_arity(code, calls):
    """The code with every call of a callee the lift declares with several
    arities (fn_X and fn_X_2) given the fewest arguments, or None: the
    extra ones are registers left set by earlier code (fn_0092df78: the
    first of three calls takes the r9 of a copy before it as a seventh
    argument)."""
    groups = {}
    for key, (rtype, types, local) in calls.items():
        base = key[0] if isinstance(key, tuple) else key
        groups.setdefault(base, []).append((len(types), key, list(types), local))
    text = code
    for base, ks in groups.items():
        if len(ks) < 2:
            continue
        ks.sort(key=lambda x: x[0])
        n0, k0, t0, l0 = ks[0]
        small = callee_name(k0, l0)
        for n, key, types, local in ks[1:]:
            if types[:n0] != t0:
                continue
            name = callee_name(key, local)
            for st, en, args in reversed(_call_spans(text, name)):
                if len(args) != n:
                    continue
                text = text[:st] + f'{small}({", ".join(args[:n0])})' + text[en:]
    return text if text != code else None


def min_arity_forms(decls, code, calls):
    """[(decls, code)]: min_arity, alone and as a static initializer's
    void_flips / member_stores forms (fn_0092df78)."""
    ma = min_arity(code, calls)
    if not ma:
        return []
    out = [(decls, ma)]
    mv = voided(ma) or (ma if ma.startswith('void ') else None)
    if mv:
        ds = list(dict.fromkeys(tuple(d) for d in (defined_globals(decls), defined_objects(decls, mv))))
        for f in tail_flips(mv)[:1]:
            out += [(list(d), x) for x in [f] + member_stores(f, 2) for d in ds]
    return out


_CS_IF = re.compile(r'^(\s*)if \((.+) != \(int\)\((-?\d+)\)\) \{$')


def _cs_block_end(lines, i):
    """The index of the line closing the block opened at lines[i]."""
    depth = 0
    for k in range(i, len(lines)):
        depth += lines[k].count('{') - lines[k].count('}')
        if depth == 0:
            return k
    return None


def _cs_parse(lines, ind):
    """(X, [(C, body)], default) of a chain `if (X != C1) { <chain or
    default> } body1` at indentation ind, or None."""
    if not lines:
        return None
    m = _CS_IF.match(lines[0])
    if not m or m.group(1) != ind:
        return None
    close = _cs_block_end(lines, 0)
    if close is None or lines[close] != ind + '}':
        return None
    body = lines[close + 1:]
    if not body or not re.match(rf'^{ind}return\b', body[-1]):
        return None
    inner = lines[1:close]
    sub = _cs_parse(inner, ind + '    ')
    x, c = m.group(2), m.group(3)
    if sub and sub[0] == x:
        return x, [(c, body)] + sub[1], sub[2]
    if not inner or not re.match(rf'^{ind}    return\b', inner[-1]):
        return None
    return x, [(c, body)], inner


def chain_switches(code):
    """[code] with a chain of `if (X != C1) { if (X != C2) { default }
    body2 } body1` (GCC's compare tree for a small switch, as the lift
    writes it) written as a switch: GCC then keeps the cases' order
    (fn_002f3e54: switch on a message id, case 104 and case 2001). With
    the cases returning, and, when every body ends in the default's
    return, with breaks and one return after the switch. [] if none."""
    lines = code.split('\n')
    out = []
    for i, l in enumerate(lines):
        m = _CS_IF.match(l)
        if not m:
            continue
        ind = m.group(1)
        # the chain runs to the end of its enclosing block
        end = i
        while end + 1 < len(lines) and (lines[end + 1].startswith(ind) and lines[end + 1] != ind[:-4] + '}'):
            end += 1
        seg = lines[i:end + 1]
        r = _cs_parse(seg, ind)
        if not r or len(r[1]) < 2:
            continue
        x, cases, default = r
        if re.search(r'\b(?:fn|stub)_[0-9a-f]{8}\(|->vf\d', x):
            continue
        depth = len(cases)                      # the default's extra indentation
        dflt = [d[4 * depth:] for d in default]
        sw = [f'{ind}switch ({x}) {{']
        for k, (c, body) in enumerate(cases):
            sw.append(f'{ind}case {c}:')
            sw += ['    ' + b[4 * k:] for b in body]
        sw.append(f'{ind}}}')
        v1 = lines[:i] + sw + dflt + lines[end + 1:]
        out.append('\n'.join(v1))
        rets = {body[-1][len(ind) + 4 * k:].strip() for k, (c, body) in enumerate(cases)}
        if len(rets) == 1 and dflt and dflt[-1].strip() in rets:
            sw2 = [f'{ind}switch ({x}) {{']
            for k, (c, body) in enumerate(cases):
                sw2.append(f'{ind}case {c}:')
                sw2 += ['    ' + b[4 * k:] for b in body[:-1]] + [f'{ind}    break;']
            sw2.append(f'{ind}}}')
            out.append('\n'.join(lines[:i] + sw2 + dflt + lines[end + 1:]))
        # the default inside the switch, and the cases in reverse order
        sw3 = sw[:-1] + [f'{ind}default:'] + ['    ' + d for d in dflt] + [f'{ind}}}']
        out.append('\n'.join(lines[:i] + sw3 + lines[end + 1:]))
        sw4 = [sw[0]]
        for k in range(len(cases) - 1, -1, -1):
            c, body = cases[k]
            sw4 += [f'{ind}case {c}:'] + ['    ' + b[4 * k:] for b in body]
        sw4.append(f'{ind}}}')
        out.append('\n'.join(lines[:i] + sw4 + dflt + lines[end + 1:]))
        break
    return out


_TS_IF = re.compile(r'^(\s*)if \((.+) (==|!=|>|<|>=|<=) \(int\)\((-?\d+)\)\) \{$')


def _ts_tree(lines, ind, x):
    """The leaves [(value or None, body lines)] of a compare tree on x
    filling a block at indentation ind (None: the default), or None."""
    if not lines or not re.match(rf'^{ind}return\b', lines[-1]):
        return None
    m = _TS_IF.match(lines[0])
    if m and m.group(1) == ind and m.group(2) == x:
        close = _cs_block_end(lines, 0)
        if close is None or lines[close] != ind + '}' or close + 1 >= len(lines):
            return None
        then, rest = lines[1:close], lines[close + 1:]
        op, c = m.group(3), int(m.group(4))
        if op == '!=':
            a = _ts_tree(then, ind + '    ', x)
            return a + [(c, [r[len(ind):] for r in rest])] if a is not None else None
        if op == '==':
            b = _ts_tree(rest, ind, x)
            return [(c, [r[len(ind) + 4:] for r in then])] + b if b is not None else None
        a, b = _ts_tree(then, ind + '    ', x), _ts_tree(rest, ind, x)
        return a + b if a is not None and b is not None else None
    if any(re.search(rf'^\s*if \({re.escape(x)} ', l) for l in lines):
        return None
    return [(None, [l[len(ind):] for l in lines])]


def tree_switches(code):
    """[code] with a compare tree on one value (GCC's lowering of a
    switch of three or more cases: `!=` and `==` tests with `>`/`<`
    splits, as the lift writes it) written as a switch, every leaf
    returning (fn_003e3460: four cases calling four virtuals; 64% as
    the lift writes it). The default leaves must be one body. Cases in
    value order and in the tree's order; the default after the switch
    or inside it. [] if none."""
    lines = code.split('\n')
    for i, l in enumerate(lines):
        m = _TS_IF.match(l)
        if not m:
            continue
        ind, x = m.group(1), m.group(2)
        if re.search(r'\b(?:fn|stub)_[0-9a-f]{8}\(|->vf\d|\+\+|--', x):
            continue
        end = i
        while end + 1 < len(lines) and lines[end + 1].startswith(ind) and lines[end + 1] != ind[:-4] + '}':
            end += 1
        leaves = _ts_tree(lines[i:end + 1], ind, x)
        if not leaves:
            continue
        cases = [(c, b) for c, b in leaves if c is not None]
        dflts = {'\n'.join(b) for c, b in leaves if c is None}
        vals = [c for c, b in cases]
        if len(cases) < 2 or len(set(vals)) != len(vals) or len(dflts) > 1:
            continue
        dflt = dflts.pop().split('\n') if dflts else []
        out = []
        for order in (sorted(cases, key=lambda cb: cb[0]), cases):
            sw = [f'{ind}switch ({x}) {{']
            for c, b in order:
                sw += [f'{ind}case {c}:'] + [f'{ind}    {r}' for r in b]
            after = [f'{ind}{r}' for r in dflt]
            out.append('\n'.join(lines[:i] + sw + [f'{ind}}}'] + after + lines[end + 1:]))
            if dflt:
                inside = sw + [f'{ind}default:'] + [f'{ind}    {r}' for r in dflt] + [f'{ind}}}']
                out.append('\n'.join(lines[:i] + inside + lines[end + 1:]))
            if dflt and all(b[-1] == dflt[-1] for c, b in order):
                # every case ends in the default's return: breaks
                sw = [f'{ind}switch ({x}) {{']
                for c, b in order:
                    sw += [f'{ind}case {c}:'] + [f'{ind}    {r}' for r in b[:-1]] + [f'{ind}    break;']
                out.append('\n'.join(lines[:i] + sw + [f'{ind}}}'] + after + lines[end + 1:]))
        return list(dict.fromkeys(out))
    return []


_EP_ELEM = re.compile(r'\(\(([A-Za-z_][\w ]*)\*\)\(&(\w+(?:->f_[0-9a-f]+|\.f_[0-9a-f]+)+)\)\)\[(\d+)\]')


def elem_ptrs(code):
    """[code] with the elements of a member array read in one statement
    (`X->f_N`, `((T*)(&X->f_N))[1]`, ...; the lift's view of a vector)
    read through a pointer `T* p = &X->f_N;` set just before the
    statement: GCC then keeps the base in a register and loads the first
    element with an update form (fn_004c98d8: `lfsu`, a vector passed as
    three floats after a call). [] if none."""
    lines = code.split('\n')
    out = []
    seen = set()
    for i, l in enumerate(lines):
        for m in _EP_ELEM.finditer(l):
            t, base = m.group(1).strip(), m.group(2)
            if (i, base) in seen:
                continue
            seen.add((i, base))
            name = f'ep_{len(out)}'
            new = _EP_ELEM.sub(lambda x: f'{name}[{x.group(3)}]' if x.group(2) == base and x.group(1).strip() == t else x.group(0), l)
            new = new.replace(f'({t})({base})', f'({t})({name}[0])')
            ind = re.match(r'\s*', l).group(0)
            if new.count(f'{name}[') < 2:
                continue
            out.append('\n'.join(lines[:i] + [f'{ind}{t}* {name} = ({t}*)(&{base});', new] + lines[i + 1:]))
    return out


_FM_FIELD = re.compile(r'FIELD\(([\w ]+\*?), (a\d+), (\d+)\)')
_FM_SIZES = {'u8': 1, 's8': 1, 'char': 1, 'signed char': 1, 'u16': 2, 's16': 2, 'short': 2,
             'u32': 4, 's32': 4, 'int': 4, 'float': 4, 'void*': 4, 'u64': 8, 'double': 8,
             'long long': 8, 'unsigned long long': 8}


def field_members(decls, code):
    """[(decls, code)] with a `void*` parameter read and written through
    FIELD(T, aN, K) given a struct type with a member at each offset K:
    GCC's alias analysis then sees member accesses (fn_009abed4: a list
    push, `if (h->head) n->next = h->head; h->head = n;`, matches with a
    u32 member where FIELD gives 50%). Each member has the type of the
    offset's first access, or u32 for all its pointer and word
    accesses; a write of another type stores through a cast. [] if an
    offset is accessed with two sizes or members would overlap."""
    first, rest = code.split('\n', 1)
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', first)
    if not m0:
        return []
    out = []
    for pm in re.finditer(r'\bvoid\* (a\d+)\b', first):
        p = pm.group(1)
        acc = [(m.group(1).strip(), int(m.group(3))) for m in _FM_FIELD.finditer(rest) if m.group(2) == p]
        if not acc:
            continue
        offs = {}
        ok = True
        for t, k in acc:
            if t not in _FM_SIZES:
                ok = False
                break
            offs.setdefault(k, []).append(t)
        if not ok or any(len({_FM_SIZES[t] for t in ts}) > 1 for ts in offs.values()):
            continue
        for mode in ('first', 'word'):
            types = {}
            for k, ts in offs.items():
                t0 = ts[0]
                if mode == 'word' and _FM_SIZES[t0] == 4 and all(t in ('u32', 'int', 'void*') for t in ts):
                    t0 = 'u32'
                types[k] = t0
            ks = sorted(types)
            if any(a + _FM_SIZES[types[a]] > b for a, b in zip(ks, ks[1:])):
                break
            name = f'fm_{m0.group(1)}_{p}'
            fields, pos = [], 0
            for k in ks:
                if k > pos:
                    fields.append(f'    char pad_{pos:x}[{k - pos}];')
                fields.append(f'    {types[k]} f_{k:x};')
                pos = k + _FM_SIZES[types[k]]
            sdecl = f'struct {name} {{\n' + '\n'.join(fields) + '\n};'

            def wr(m):
                t, k = m.group(1).strip(), int(m.group(3))
                return f'{p}->f_{k:x} = ({types[k]})('
            body = re.sub(rf'FIELD\(([\w ]+\*?), ({p}), (\d+)\) = \([\w ]+\*?\)\(', wr, rest)

            def rd(m):
                t, k = m.group(1).strip(), int(m.group(3))
                if m.group(2) != p:
                    return m.group(0)
                return f'{p}->f_{k:x}' if t == types[k] else f'(*({t}*)&{p}->f_{k:x})'
            body = _FM_FIELD.sub(rd, body)
            head = first[:pm.start()] + f'{name}* {p}' + first[pm.end():]
            v = (decls + [sdecl], head + '\n' + body)
            if v not in out:
                out.append(v)
    return out


def _fm_locals_one(decls, code, kinds=('void*',)):
    """[(decls, code)]: field_members for `void*` locals (call results
    and loaded pointers, `t0 = fn(...)` then `FIELD(u32, t0, 12)`): the
    local declared as a pointer to the struct, every assignment to it
    cast."""
    first, rest = code.split('\n', 1)
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', first)
    if not m0:
        return []
    out = []
    kre = '|'.join(re.escape(k) for k in kinds)
    for dm in re.finditer(rf'^    ({kre}) ([tv]\d+);$', rest, re.M):
        p = dm.group(2)
        acc = [(m.group(1).strip(), int(m.group(3))) for m in re.finditer(rf'FIELD\(([\w ]+\*?), ({p}), (\d+)\)', rest)]
        if not acc or any(t not in _FM_SIZES for t, k in acc):
            continue
        offs = {}
        for t, k in acc:
            offs.setdefault(k, []).append(t)
        if any(len({_FM_SIZES[t] for t in ts}) > 1 for ts in offs.values()):
            continue
        types = {k: ('u32' if _FM_SIZES[ts[0]] == 4 and all(t in ('u32', 'int', 'void*') for t in ts) else ts[0])
                 for k, ts in offs.items()}
        ks = sorted(types)
        if any(a + _FM_SIZES[types[a]] > b for a, b in zip(ks, ks[1:])):
            continue
        name = f'fm_{m0.group(1)}_{p}'
        fields, pos = [], 0
        for k in ks:
            if k > pos:
                fields.append(f'    char pad_{pos:x}[{k - pos}];')
            fields.append(f'    {types[k]} f_{k:x};')
            pos = k + _FM_SIZES[types[k]]
        sdecl = f'struct {name} {{\n' + '\n'.join(fields) + '\n};'
        body = rest.replace(f'    {dm.group(1)} {p};\n', f'    {name}* {p};\n', 1)
        body = re.sub(rf'^(\s*){p} = (.*);$', lambda m: f'{m.group(1)}{p} = ({name}*)({m.group(2)});', body, flags=re.M)
        body = re.sub(rf'FIELD\(([\w ]+\*?), ({p}), (\d+)\) = \([\w ]+\*?\)\(',
                      lambda m: f'{p}->f_{int(m.group(3)):x} = ({types[int(m.group(3))]})(', body)
        body = re.sub(rf'FIELD\(([\w ]+\*?), ({p}), (\d+)\)',
                      lambda m: f'{p}->f_{int(m.group(3)):x}' if m.group(1).strip() == types[int(m.group(3))]
                      else f'(*({m.group(1).strip()}*)&{p}->f_{int(m.group(3)):x})', body)
        out.append((decls + [sdecl], first + '\n' + body))
    return out


def field_member_locals(decls, code, kinds=('void*',)):
    """[(decls, code)]: _fm_locals_one for each `void*` local accessed
    through FIELD, one at a time and all at once (field_members for
    locals: call results such as `t0 = fn(...)` read as `FIELD(u32, t0,
    12)`; the local declared a pointer to the struct, assignments cast)."""
    out = _fm_locals_one(decls, code, kinds)
    if len(out) > 1:
        d, c = decls, code
        while True:
            r = _fm_locals_one(d, c, kinds)
            if not r:
                break
            d, c = r[0]
        out.append((d, c))
    return out


def _cl_block_end(lines, i, ind):
    """Index of the line closing the block opened at lines[i] (the first
    later line at indentation `ind` that starts with '}')."""
    for j in range(i + 1, len(lines)):
        s = lines[j]
        if s.startswith(ind + '}') :
            return j
        if s.strip() and not s.startswith(ind + ' '):
            return None
    return None


def counted_loops(code):
    """[code] with a counted loop over records the lift writes as a
    guarded do/while (counter `vI = vI + 1`, pointer `vP = (u32)((char*)vP
    + S)`, the bound re-read at the end) written as `for (vI = 0; bound;
    vI = vI + 1) { ...; vP = vP + S; }`, guard kept or dropped
    (fn_00993dc8: `u32 p = a0->f_4; for (i = 0; i < (short)a0->f_8; i++)
    { f((void*)p); p += 32; }`)."""
    lines = code.split('\n')
    out = []
    for i, s in enumerate(lines):
        m = re.fullmatch(r'( +)do \{', s)
        if not m or i < 2:
            continue
        ind = m.group(1)
        mi = re.fullmatch(rf'{ind}(v\d+) = \(int\)\(0\);', lines[i - 2])
        mp = re.fullmatch(rf'{ind}(v\d+) = \(u32\)\((.+)\);', lines[i - 1])
        if not (mi and mp):
            continue
        vi, vp = mi.group(1), mp.group(1)
        j = _cl_block_end(lines, i, ind)
        if j is None:
            continue
        mw = re.fullmatch(rf'{ind}\}} while \((.+)\);', lines[j])
        if not mw:
            continue
        cond = mw.group(1)
        body = lines[i + 1:j]
        step = None
        short = False
        keep = []
        rereads = {}
        for b in body:
            bs = b.strip()
            if bs == f'{vi} = (int)({vi} + 1);':
                continue
            ms = re.fullmatch(rf'{vp} = \(u32\)\(\(char\*\){vp} \+ (\d+)\);', bs)
            if ms:
                step = int(ms.group(1))
                continue
            mk = re.fullmatch(rf'(v\d+) = \(int\)\(\(int\)\(short\)\({vi} \+ 1\)\);', bs)
            if mk:
                rereads[mk.group(1)] = f'(int)(short)({vi})'
                short = True
                continue
            mb = re.fullmatch(r'(v\d+) = (.+);', bs)
            if mb and re.search(rf'\b{mb.group(1)}\b', cond) and b.startswith(ind + '    ') and not b.startswith(ind + '     '):
                rereads[mb.group(1)] = mb.group(2)
                continue
            keep.append(b)
        c2 = cond
        for v, e in rereads.items():
            c2 = re.sub(rf'\b{v}\b', lambda _, e=e: e, c2)
        if step is None or not re.search(rf'\b{vi}\b', c2):
            continue
        rest = '\n'.join(keep)
        if any(re.search(rf'\b{v}\b', rest) for v in rereads) or re.search(rf'\b{vi}\b', rest):
            continue
        src = mp.group(2)
        mq = re.fullmatch(r'v\d+', src)
        loop = [lines[i - 1],
                f'{ind}for ({vi} = (int)(0); {c2}; {vi} = (int)({vi} + 1)) {{'] + keep + [
                f'{ind}    {vp} = (u32)({vp} + {step});', f'{ind}}}']
        # guard kept
        out.append('\n'.join(lines[:i - 2] + loop + lines[j + 1:]))
        # guard dropped: the loop is the tail of an `if` with no else
        gi = None
        for k in range(i - 3, -1, -1):
            if not lines[k].startswith(ind):
                gi = k
                break
        gind = ind[:-4]
        if gi is not None and re.fullmatch(rf'{gind}if \(.+\) \{{', lines[gi]) and j + 1 < len(lines) and lines[j + 1] == gind + '}':
            pre = [p[4:] for p in lines[gi + 1:i - 2]
                   if not (re.fullmatch(r' *(v\d+) = .+;', p) and re.fullmatch(r' *(v\d+) = .+;', p).group(1) in rereads)]
            if all(p.startswith(gind) for p in pre):
                loop2 = [p[4:] for p in loop]
                out.append('\n'.join(lines[:gi] + pre + loop2 + lines[j + 2:]))
                out.append('\n'.join(lines[:gi] + pre + [loop2[0]] + [p for p in loop2[1:]]
                                     + lines[j + 2:]).replace(f'{vi} = (int)({vi} + 1)) {{', f'{vi}++) {{', 1))
        if short:
            out = out + [o.replace(f'{vi} = (int)({vi} + 1)', f'{vi} = (short)({vi} + 1)') for o in out[-3:]]
            out = out + [o.replace(f'    int {vi};\n', f'    short {vi};\n', 1) for o in out[-3:]]
    res = []
    for o in out:
        res.append(o)
        # the pointer starts from a local set once and read only there:
        # the pointer takes its place (no copy)
        for mp in re.finditer(r'^ +(v\d+) = \(u32\)\((v\d+)\);$', o, re.M):
            vp, vq = mp.groups()
            if len(re.findall(rf'\b{vq}\b', o)) != 3:
                continue
            ma = re.search(rf'^( +){vq} = (?:\(u32\))?\((.+)\);$', o, re.M)
            if not ma or ma.start() > mp.start():
                continue
            o2 = o[:mp.start()] + o[mp.end() + 1:]
            o2 = o2.replace(ma.group(0), f'{ma.group(1)}{vp} = (u32)({ma.group(2)});', 1)
            res.append(o2)
    return res


def _fm_struct(name, accs):
    """(struct declaration, {offset: type}) for the accesses [(type,
    offset)] of one base, or None: one type per offset (u32 for word and
    pointer accesses), no overlaps."""
    offs = {}
    for t, k in accs:
        if t not in _FM_SIZES:
            return None
        offs.setdefault(k, []).append(t)
    if any(len({_FM_SIZES[t] for t in ts}) > 1 for ts in offs.values()):
        return None
    types = {k: ('u32' if _FM_SIZES[ts[0]] == 4 and all(t in ('u32', 'int', 'void*') for t in ts) else ts[0])
             for k, ts in offs.items()}
    ks = sorted(types)
    if any(a + _FM_SIZES[types[a]] > b for a, b in zip(ks, ks[1:])):
        return None
    fields, pos = [], 0
    for k in ks:
        if k > pos:
            fields.append(f'    char pad_{pos:x}[{k - pos}];')
        fields.append(f'    {types[k]} f_{k:x};')
        pos = k + _FM_SIZES[types[k]]
    return f'struct {name} {{\n' + '\n'.join(fields) + '\n};', types


def _fm_subst(text, base, ref, types):
    """text with FIELD(T, base, K) written as members `ref.f_K` (stores
    cast to the member's type, other types read through a cast)."""
    b = re.escape(base)
    text = re.sub(rf'FIELD\(([\w ]+\*?), {b}, (\d+)\) = \([\w ]+\*?\)\(',
                  lambda m: f'{ref}.f_{int(m.group(2)):x} = ({types[int(m.group(2))]})(', text)
    return re.sub(rf'FIELD\(([\w ]+\*?), {b}, (\d+)\)',
                  lambda m: f'{ref}.f_{int(m.group(2)):x}' if m.group(1).strip() == types[int(m.group(2))]
                  else f'(*({m.group(1).strip()}*)&{ref}.f_{int(m.group(2)):x})', text)


def field_globals(decls, code):
    """[(decls, code)] with a global the lift declares `extern char
    g[]` and reads through FIELD(T, g, K) given a struct type with a
    member at each K (fn_0099e0a8: `FIELD(u32, g, 0)`, a manager
    pointer), extern and defined in the file; each global alone and
    all at once."""
    out = []
    names = [m.group(1) for d in decls for m in [re.fullmatch(r'extern char (g_\w+)\[\];', d)] if m]
    done_d, done_c = decls, code
    for g in names:
        accs = [(m.group(1).strip(), int(m.group(2))) for m in re.finditer(rf'FIELD\(([\w ]+\*?), {g}, (\d+)\)', code)]
        if not accs or re.search(rf'\b{g}\b(?!, \d+\))', re.sub(rf'FIELD\([\w ]+\*?, {g}, \d+\)', '', code)):
            continue
        r = _fm_struct(f'fg_{g}', accs)
        if not r:
            continue
        sdecl, types = r
        new = _fm_subst(code, g, g, types)
        i = decls.index(f'extern char {g}[];')
        for kw in ('extern ', ''):
            d = decls[:i] + [sdecl, f'{kw}fg_{g} {g};'] + decls[i + 1:]
            out.append((d, new))
        j = done_d.index(f'extern char {g}[];')
        done_d = done_d[:j] + [sdecl, f'extern fg_{g} {g};'] + done_d[j + 1:]
        done_c = _fm_subst(done_c, g, g, types)
    if len(out) > 2:
        out.append((done_d, done_c))
    return out


_FN_OUTER = re.compile(r'FIELD\(([\w ]+\*?), FIELD\(u32, (a\d+|[tv]\d+|g_\w+), (\d+)\), (\d+)\)')


def field_nested(decls, code):
    """[(decls, code)] with a pointer loaded from a slot and read
    through FIELD (`FIELD(T, FIELD(u32, B, K1), K2)`, the lift's
    `B->p->x`) read as `FIELD(S*, B, K1)->f_K2`, S a struct with a
    member at each K2: the loaded pointer gets a pointer type, its
    accesses member types. Each slot alone and all at once."""
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    if not m0:
        return []
    slots = {}
    for m in _FN_OUTER.finditer(code):
        slots.setdefault((m.group(2), int(m.group(3))), []).append((m.group(1).strip(), int(m.group(4))))
    out = []
    all_d, all_c = decls, code
    for n, ((b, k1), accs) in enumerate(slots.items()):
        name = f'fn_{m0.group(1)}_s{n}'
        r = _fm_struct(name, accs)
        if not r:
            continue
        sdecl, types = r
        inner = rf'FIELD\(u32, {re.escape(b)}, {k1}\)'

        def sub(text):
            text = re.sub(rf'FIELD\(([\w ]+\*?), {inner}, (\d+)\) = \([\w ]+\*?\)\(',
                          lambda m: f'FIELD({name}*, {b}, {k1})->f_{int(m.group(2)):x} = ({types[int(m.group(2))]})(', text)
            return re.sub(rf'FIELD\(([\w ]+\*?), {inner}, (\d+)\)',
                          lambda m: f'FIELD({name}*, {b}, {k1})->f_{int(m.group(2)):x}' if m.group(1).strip() == types[int(m.group(2))]
                          else f'(*({m.group(1).strip()}*)&FIELD({name}*, {b}, {k1})->f_{int(m.group(2)):x})', text)
        out.append((decls + [sdecl], sub(code)))
        all_d, all_c = all_d + [sdecl], sub(all_c)
    if len(out) > 1:
        out.append((all_d, all_c))
    return out


_CL_SWAP = {'>': '<', '<': '>', '>=': '<=', '<=': '>=', '!=': '!=', '==': '=='}


def _cl_swap_cond(cond):
    """`A op B` as `B op' A` for a comparison whose operator sits at
    paren depth 0, or None."""
    depth = 0
    for k, ch in enumerate(cond):
        depth += ch == '('
        depth -= ch == ')'
        if depth == 0:
            m = re.match(r' (>=|<=|!=|==|>|<) ', cond[k + 1:])
            if m:
                return f'{cond[k + 1 + m.end():]} {_CL_SWAP[m.group(1)]} {cond[:k + 1]}'
    return None


def counted_loops_swapped(code):
    """counted_loops with the loop test's operands swapped
    (fn_0041831c: `i < n` where the lift has `n > i`)."""
    out = []
    for v in counted_loops(code):
        m = re.search(r'for \(([tv]\d+) = \(int\)\(0\); (.+); \1 = ', v)
        if m:
            s = _cl_swap_cond(m.group(2))
            if s:
                out.append(v[:m.start(2)] + s + v[m.end(2):])
    return out


def counted_loops_unsigned(code):
    """counted_loops with the counter declared u32 when the loop test is
    an unsigned compare (fn_0041831c: `u32 i; i < p->n`)."""
    out = []
    for v in counted_loops(code) + counted_loops_swapped(code):
        m = re.search(r'for \(([tv]\d+) = \(int\)\(0\); (.+); \1 = ', v)
        if m and re.search(rf'\(u32\)\({m.group(1)}\)', m.group(2)) and f'    int {m.group(1)};\n' in v:
            out.append(v.replace(f'    int {m.group(1)};\n', f'    u32 {m.group(1)};\n', 1))
    return out


def counted_loops_records(decls, code):
    """[(decls, code)]: counted_loops (and the unsigned ones) with the
    FIELD accesses on the stepped u32 pointer read through a cast to a
    record struct of the step's size (fn_0043f19c: `((E16*)p)->c` keeps
    the offset in the load where FIELD lets GCC fold it into p)."""
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    if not m0:
        return []
    out = []
    for v in counted_loops(code) + counted_loops_unsigned(code):
        ms = re.search(r'^ +([tv]\d+) = \(u32\)\(\1 \+ (\d+)\);$', v, re.M)
        if not ms:
            continue
        vp, step = ms.group(1), int(ms.group(2))
        accs = [(m.group(1).strip(), int(m.group(2))) for m in re.finditer(rf'FIELD\(([\w ]+\*?), {vp}, (\d+)\)', v)]
        if not accs:
            continue
        name = f'cl_{m0.group(1)}_{vp}'
        r = _fm_struct(name, accs)
        if not r:
            continue
        sdecl, types = r
        end = max(k + _FM_SIZES[t] for k, t in types.items())
        if end > step:
            continue
        if end < step:
            sdecl = sdecl[:-3] + f'\n    char pad_e[{step - end}];\n}};'
        out.append((decls + [sdecl], _fm_subst(v, vp, f'(({name}*){vp})->', types).replace(f'(({name}*){vp})->.', f'(({name}*){vp})->')))
    return out


def counted_loops_below(code):
    """counted_loops whose test the lift writes `n != i` written
    `(u32)i < (u32)n` with the counter declared u32 (fn_00964100: GCC
    turns an unsigned `<` loop it can count into `!=`)."""
    out = []
    for v in counted_loops(code):
        m = re.search(r'for \(([tv]\d+) = \(int\)\(0\); (.+); \1 = ', v)
        if not m or f'    int {m.group(1)};\n' not in v:
            continue
        vi = m.group(1)
        cond = m.group(2)
        parts = None
        if cond.endswith(f' != (int)({vi})'):
            parts = cond[:-len(f' != (int)({vi})')]
        elif cond.startswith(f'(int)({vi}) != '):
            parts = cond[len(f'(int)({vi}) != '):]
        if parts is None:
            continue
        n = re.sub(r'^\(int\)', '', parts)
        w = v[:m.start(2)] + f'(u32)({vi}) < (u32){n}' + v[m.end(2):]
        out.append(w.replace(f'    int {vi};\n', f'    u32 {vi};\n', 1))
    return out


_MA_SIZES = {'u8': 1, 's8': 1, 'char': 1, 'signed char': 1, 'u16': 2, 's16': 2, 'short': 2,
             'u32': 4, 'int': 4, 'float': 4, 'void*': 4, 'u64': 8, 'double': 8}


def _ma_split(text, sep):
    """text split at `sep` where the paren depth is 0."""
    out, depth, start, k = [], 0, 0, 0
    while k < len(text):
        ch = text[k]
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        elif depth == 0 and text.startswith(sep, k):
            out.append(text[start:k])
            k += len(sep)
            start = k
            continue
        k += 1
    out.append(text[start:])
    return out


def _ma_close(text, i):
    """Index just past the parenthesis closing the one at text[i]."""
    depth = 0
    for k in range(i, len(text)):
        depth += text[k] == '('
        depth -= text[k] == ')'
        if depth == 0:
            return k + 1
    return None


def member_arrays_at(decls, code):
    """[(decls, code)] with `FIELD(T, B + (int)(((u32)(i) << s) + K1),
    K2)`, T of size 1 << s, read as a member array: `((S*)B)->t[i]`, S
    with `T t[]` at K1 + K2. GCC then splits the offset itself (the
    sign-extended index takes most of it, the load's displacement the
    rest: fn_004279e8, `addi 2288; extsw; add; lfs f1,12`), where the
    lift's sum folds into one. Index as (int) and as the lift has it."""
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    if not m0:
        return []
    out = []
    for kind in ('int', 'keep'):
        new_decls, text, n, pos = list(decls), code, 0, 0
        while True:
            i = text.find('FIELD(', pos)
            if i < 0:
                break
            j = _ma_close(text, i + 5)
            if j is None:
                break
            args = _ma_split(text[i + 6:j - 1], ', ')
            pos = i + 6
            if len(args) != 3 or not args[2].isdigit():
                continue
            t = args[0].strip()
            parts = _ma_split(args[1], ' + ')
            if len(parts) != 2 or t not in _MA_SIZES:
                continue
            base, off = parts
            mo = re.fullmatch(r'\(int\)\(\(\(u32\)(\(.+\)) << ([123])\) \+ (\d+)\)', off)
            if not mo or _MA_SIZES[t] != 1 << int(mo.group(2)):
                continue
            idx = mo.group(1)
            if _ma_close(idx, 0) != len(idx):
                continue
            mb = re.fullmatch(r'\(int\)(\(.+\))|\(char\*\)(.+)', base)
            if not mb:
                continue
            b = mb.group(1) or mb.group(2)
            k = int(mo.group(3)) + int(args[2])
            name = f'ma_{m0.group(1)}_{n}'
            n += 1
            pad = f'char pad_0[{k}]; ' if k else ''
            new_decls.append(f'struct {name} {{ {pad}{t} t[1]; }};')
            ix = f'(int){idx}' if kind == 'int' else f'(u32){idx}'
            rep = f'((({name}*)({b}))->t[{ix}])'
            text = text[:i] + rep + text[j:]
            pos = i + len(rep)
        if n:
            out.append((new_decls, text))
    return out


def all_typed_results(code, calls):
    """[(code, calls)]: lift.typed_results for every such callee at once
    (fn_002e4b94: two callees whose objects get virtual calls, each alone
    leaves the other's clrldi before li r6). [] when there are fewer than
    two."""
    n, cur = 0, (code, calls)
    while n < 8:
        nxt = [r for r in typed_results(*cur) if r[1] != cur[1]]
        if not nxt:
            break
        cur, n = nxt[0], n + 1
    return [cur] if n > 1 else []


def valued_voids(code, calls):
    """[calls] with a callee the lift declared void (its result unread)
    declared to return int instead: each alone (at most four), then all.
    GCC orders the call's argument set-up differently for a function with
    a value (fn_007a1a2c: memset's trampoline, li r5 before mr r3; all six
    of its copies). The reverse of lift.unread_results."""
    keys = [k for k, (rtype, _, _) in calls.items() if rtype == 'void']
    if not keys:
        return []
    out = []
    for sub in [[k] for k in keys[:4]] + ([keys] if len(keys) > 1 else []):
        new = dict(calls)
        for k in sub:
            _, t, local = new[k]
            new[k] = ('int', t, local)
        out.append(new)
    return out


ABS_TEST_HEAD = '(u32)(__builtin_abs((int)('


NARROW_SIGN = '(u32)((unsigned long long)(((long long)(int)'


def _narrow_idiom(code, prefix, tail, op):
    """code with each prefix (X) tail, X a u8 or u16 value, written X op 0."""
    text, k = code, 0
    while True:
        i = text.find(prefix, k)
        if i < 0:
            return text
        a = i + len(prefix)
        e = _balanced(text, a) if a < len(text) and text[a] == '(' else None
        inner = text[a + 1:e - 1] if e else ''
        if e is None or not re.match(r'(\(int\)\()?(\((u8|u16)\)|FIELD\((u8|u16),)', inner) or not text.startswith(tail, e):
            k = a
            continue
        repl = f'(({inner}) {op} 0)'
        text = text[:i] + repl + text[e + len(tail):]
        k = i + len(repl)


def narrow_nonzero_tests(code):
    """narrow_zero_tests for GCC's x != 0 of a u8 or u16 (neg; rldicl 1,63:
    the lifter's sign bit of -(long long)(int)(x))."""
    text = _narrow_idiom(code, '(u32)((unsigned long long)(-(long long)(int)', ') >> 63)', '!=')
    return [] if text == code else _zero_branches(text)


def narrow_zero_tests(code):
    """GCC's own idiom for x == 0 of a u8 or u16 (addi -1; rldicl 1,63, the
    lifter's 64-bit sign bit) written as the test again, and a return of
    its negation as a branch: `if (x == 0) return 0; return 1;` keeps the
    outer test a cntlzw (combine works per block; as one expression it
    knows the value is 0 or 1 and gives xori, fn_004ab4ec)."""
    text = _narrow_idiom(code, NARROW_SIGN, ' + -1)) >> 63)', '==')
    return [] if text == code else _zero_branches(text)


def _narrow_test(z):
    """Whether z is one test X == 0 or X != 0 of a u8 or u16 value X."""
    return z.startswith('((') and z.endswith((' == 0)', ' != 0)')) and _balanced(z, 0) == len(z) and \
        bool(re.match(r'\(\((\(int\)\()?(\((u8|u16)\)|FIELD\((u8|u16),)', z))


def _zero_branches(text):
    """[text, text with negated tests of a narrow test as branches] (the
    second only when there are any)."""
    out = [text]
    lines = text.split('\n')
    for n, l in enumerate(lines):
        m = re.fullmatch(r'(\s*)return \(int\)\(\((.*) == 0\)\);', l)
        z = m and m.group(2)
        if z and _narrow_test(z):
            lines[n] = f'{m.group(1)}if {z} return 0;\n{m.group(1)}return 1;'
            continue
        m = re.fullmatch(r'(\s*)(\w+) = \(int\)\(\((.*) == 0\)\);', l)
        z = m and m.group(3)
        if z and _narrow_test(z):
            lines[n] = f'{m.group(1)}{m.group(2)} = 1;\n{m.group(1)}if {z} {m.group(2)} = 0;'   # fn_006f9ff0
    branched = '\n'.join(lines)
    if branched != text:
        out.append(branched)
    return out


def abs_tests(code):
    """[code] with GCC's test of E == 0 through abs (abs(E) - 1 has its
    top bit set only for E == 0), as the lift writes it:
    `((u32)(__builtin_abs((int)(E)) + -1) >> 31)` as `(E) == 0`, and
    `((((u32)(__builtin_abs((int)(E)) + -1) >> S) & M) + C)` with M the
    shifted top bit as a conditional, `(E) != 0 ? C : C + M` and
    `(E) == 0 ? C + M : C` (fn_000ebe44: `t2 != 0 ? -2 : 0`; the
    other orientation gives other code). abs_selects reads the -abs form.
    [] if there is none."""
    outs = []
    for orient in (0, 1):
        out, i = code, 0
        while True:
            k = out.find(ABS_TEST_HEAD, i)
            if k < 0:
                break
            i = k + 1
            es = k + len(ABS_TEST_HEAD) - 1
            ee = _balanced(out, es)
            if ee is None:
                continue
            e = out[es:ee]
            m = re.match(r'\) \+ -1\) >> (\d+)\) & (0x[0-9a-f]+|\d+)\) \+ (-?\d+)', out[ee:])
            # the select's two grouping parentheses come just before the head
            if m and out[k - 2:k] == '((':
                s, mask, c = int(m.group(1)), int(m.group(2), 0), int(m.group(3))
                if mask != 1 << (31 - s):
                    continue
                new = f'(({e}) != 0 ? {c} : {c + mask})' if orient == 0 else f'(({e}) == 0 ? {c + mask} : {c})'
                out = out[:k - 2] + new + out[ee + m.end():]
                continue
            m = re.match(r'\) \+ -1\) >> 31\)', out[ee:])
            if m and out[k - 1:k] == '(':
                new = f'(({e}) == 0)' if orient == 0 else f'!({e})'
                out = out[:k - 1] + new + out[ee + m.end():]
        if out != code and out not in outs:
            outs.append(out)
    return outs


def wide_narrow_args(code, calls):
    """[(code, calls)] with a callee's u16 or u8 parameter declared u32 and
    each call's argument there cast to u32 instead: the lift types the
    parameter from the narrowest argument it saw, but where one call
    passes a wider value (a product of two u16 members) the original
    zero-extends it from 32 bits (fn_00836fac: clrldi 32 where ours has
    clrldi 48). One variant per such parameter, at most six."""
    names = {callee_name(k, v[2]): k for k, v in calls.items()}
    out = []
    for name, key in names.items():
        rtype, types, local = calls[key]
        for i, t in enumerate(types):
            if t not in ('u16', 'u8') or len(out) >= 6:
                continue
            new, pos = code, 0
            while True:
                m = re.compile(rf'\b{re.escape(name)}\(').search(new, pos)
                if not m:
                    break
                args = _args_at(new, m.end() - 1)
                pos = m.end()
                if not args or len(args) <= i:
                    continue
                s, e = args[i]
                a = new[s:e].strip()
                lead = new[s:e][:len(new[s:e]) - len(new[s:e].lstrip())]
                a2 = f'(u32){a[len(t) + 2:]}' if a.startswith(f'({t})') else f'(u32)({a})'
                new = new[:s] + lead + a2 + new[e:]
            c2, nt = dict(calls), list(types)
            nt[i] = 'u32'
            c2[key] = (rtype, type(types)(nt), local)
            out.append((new, c2))
    return out


BV12_ARGS = re.compile(r'\(u64\)\((\w+)\.f_0\), \(u64\)\(\(\(unsigned long long\)\(0\) & 0xffffffffULL\) \| '
                       r'\(\(\(unsigned long long\)\(\1\.f_8\) << 32\) & 0xffffffff00000000ULL\)\)')
BV12 = 'struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };'


def byval_returns(decls, code, calls):
    """[(decls, code, calls)]: a local struct filled by one call through
    its address and then passed on by value in two registers (the low word
    of the second zero: 12 bytes) as the struct the first call returns,
    passed straight on: `g(make(11), a0, 0)` (fn_001cfb58: GCC builds the
    second doubleword with li 0; rldimi 32,0 from the returned temporary).
    Extern callees only (the placeholder stubs return through a register)."""
    names = {callee_name(k, v[2]): k for k, v in calls.items()}
    new, c2, l = code, dict(calls), None
    while True:
        m = BV12_ARGS.search(new)
        if not m or l is not None and m.group(1) != l:
            break
        l = m.group(1)
        makers = [x for x in re.finditer(rf'^ +((?:fn|stub)_[0-9a-f]{{8}}\w*)\(\(void\*\)\(\(&{l}\)\)(, [^\n]*)?\);\n',
                                         new, re.M) if x.end() <= m.start()]
        if not makers or makers[-1].group(1) not in names:
            return []
        maker = makers[-1]
        mkey = names[maker.group(1)]
        rtype, types, local = calls[mkey]
        if rtype != 'void' or local or not types:
            return []
        rest = (maker.group(2) or '')[2:]
        made = f'{maker.group(1)}({rest})'
        new = new[:m.start()] + made + new[m.end():]
        new = new[:maker.start()] + new[maker.end():]
        # The callee that takes it: the call around the replaced arguments.
        at = m.start() - (maker.end() - maker.start())
        for cm in re.finditer(r'\b((?:fn|stub)_[0-9a-f]{8}\w*)\(', new):
            if cm.end() > at or cm.group(1) not in names:
                continue
            args = _args_at(new, cm.end() - 1)
            if not args or not any(s <= at < e for s, e in args):
                continue
            i = next(n for n, (s, e) in enumerate(args) if s <= at < e)
            ckey = names[cm.group(1)]
            if ckey == mkey:
                return []
            crt, ctypes, clocal = c2[ckey]
            if c2[ckey] is not calls[ckey]:
                break                                    # retyped already by an earlier pair
            if clocal or len(ctypes) < i + 2 or ctypes[i] != 'u64' or ctypes[i + 1] != 'u64':
                return []
            c2[ckey] = (crt, type(ctypes)(list(ctypes[:i]) + ['bv_ret_s12'] + list(ctypes[i + 2:])), clocal)
            break
        else:
            return []
        c2[mkey] = ('bv_ret_s12', type(types)(types[1:]), local)
    if l is None:
        return []
    new = re.sub(rf'^    \w+ {l};\n', '', new, count=1, flags=re.M)
    if re.search(rf'\b{l}\b', new):
        return []                                        # the struct is read elsewhere too
    return [([BV12] + list(decls), new, c2)]


def unsigned_args(code, calls):
    """[(code, calls)] with a callee's int parameter declared u32 and each
    call's argument there cast to u32: where a call passes a u32 (a
    member loaded with lwz) the original passes it without the extsw the
    int needs (fn_0078c250: fn_0004dfc8's third parameter, constants in
    the other calls). Parameters some call passes a non-constant to; one
    variant per parameter, at most six."""
    names = {callee_name(k, v[2]): k for k, v in calls.items()}
    out = []
    for name, key in names.items():
        rtype, types, local = calls[key]
        sites = []
        for m in re.compile(rf'\b{re.escape(name)}\(').finditer(code):
            args = _args_at(code, m.end() - 1)
            if args and len(args) == len(types):
                sites.append(args)
        if not sites:
            continue
        for i, t in enumerate(types):
            if t != 'int' or len(out) >= 6:
                continue
            texts = [code[a[i][0]:a[i][1]].strip() for a in sites]
            if all(re.fullmatch(r'\(int\)\(-?\d+\)|-?\d+', x) for x in texts):
                continue
            new, pos = code, 0
            while True:
                m = re.compile(rf'\b{re.escape(name)}\(').search(new, pos)
                if not m:
                    break
                args = _args_at(new, m.end() - 1)
                pos = m.end()
                if not args or len(args) <= i:
                    continue
                st, e = args[i]
                a = new[st:e].strip()
                lead = new[st:e][:len(new[st:e]) - len(new[st:e].lstrip())]
                a2 = f'(u32){a[5:]}' if a.startswith('(int)') else f'(u32)({a})'
                new = new[:st] + lead + a2 + new[e:]
            c2, nt = dict(calls), list(types)
            nt[i] = 'u32'
            c2[key] = (rtype, type(types)(nt), local)
            out.append((new, c2))
    return out


MINUS_CONST = re.compile(r'(?<=[\w)]) \+ -(\d+)\b(?!\.)')


def minus_consts(code):
    """[code] with the lift's `X + -N` written `X - N`, all at once, then
    each alone (at most four): GCC 4.1's front end folds and reassociates
    the two differently (fn_00230470: `(a1 + v0->f_18) - 2` adds before
    the addi -2, `+ -2` after). [] if there is none."""
    spots = list(MINUS_CONST.finditer(code))
    if not spots:
        return []
    out = [MINUS_CONST.sub(r' - \1', code)]
    if len(spots) > 1:
        for m in spots[:4]:
            out.append(code[:m.start()] + f' - {m.group(1)}' + code[m.end():])
    return out


def null_stores(code):
    """[code] with a zero stored as u32 to a place the function also
    reaches as a pointer (FIELD(void*, B, D) elsewhere) stored as that
    pointer type: `FIELD(void*, g, 0) = (void*)(a0); ... FIELD(u32, g, 0)
    = (u32)(0);` in the lift is one pointer variable set and cleared in the
    source, and GCC then schedules the epilogue as the original does
    (fn_0044531c and its copies, with the stores reordered). Every such
    place at once, then each alone (fn_0044fb60: only the global; the
    same on its other place breaks the register allocation). [] if none."""
    zre = re.compile(r'FIELD\(u32, ([^;=]*?), (-?\d+)\) = \(u32\)\(0\);')
    places = []
    for b, d in dict.fromkeys(zre.findall(code)):
        t = re.search(rf'FIELD\(((?:\w+ ?)\*+), {re.escape(b)}, {d}\)', code)
        if t:
            places.append((b, d, t.group(1)))

    def apply(sel):
        new = code
        for b, d, t in sel:
            new = new.replace(f'FIELD(u32, {b}, {d}) = (u32)(0);', f'FIELD({t}, {b}, {d}) = ({t})(0);')
        return new
    out = [apply(places)] if places else []
    if len(places) > 1:
        out += [apply([p]) for p in places]
    return out

def null_tests(decls, code):
    """[(decls, code)] with a u32 member tested against zero declared void*
    and the test written on the pointer (p->f_X != 0): GCC predicts a
    pointer non-null and lays the blocks out as the original (fn_00377b70:
    the global's member, then the original's branch to the shared tail).
    Its stores become void* stores. FIELD(u32, ...) tests as FIELD(void*,
    ...) too. Each member alone (up to four), then all."""
    base = r'(?:[^()]|\([^()]*\))*?'
    test = re.compile(rf'\(int\)\(({base}(?:->|\.)(f_[0-9a-f]+))\) ([!=]=) \(int\)\(0\)')
    fields = []
    for m in test.finditer(code):
        f = m.group(2)
        if f not in fields and any(re.search(rf'^    u32 {f};$', d, re.M) for d in decls):
            fields.append(f)
    ftest = re.compile(r'\(int\)\((FIELD\()u32(, [^;]*?, -?\d+\))\) ([!=]=) \(int\)\(0\)')
    out = []
    for sub in [[f] for f in fields[:4]] + ([fields] if len(fields) > 1 else []):
        d2, c2 = list(decls), code
        for f in sub:
            d2 = [re.sub(rf'^    u32 {f};$', f'    void* {f};', d, flags=re.M) for d in d2]
            c2 = re.sub(rf'\(int\)\(({base}(?:->|\.){f})\) ([!=]=) \(int\)\(0\)', r'(\1) \2 0', c2)
            c2 = re.sub(rf'((?:->|\.){f}) = \(u32\)\(', r'\1 = (void*)(', c2)
        out.append((d2, c2))
    fc = ftest.sub(r'(\1void*\2) \3 0', code)
    if fc != code:
        out.append((decls, fc))
        if out[:-1]:
            out.append((out[-2][0], ftest.sub(r'(\1void*\2) \3 0', out[-2][1])))
    return out


def bool_tests(decls, code):
    """[(decls, code)] with a u8 member that the function only tests
    against zero ((int)(p->f_X) == (int)(0), or !=) declared bool: GCC
    then schedules the prologue's register saves around the load as the
    original does (fn_006eaa20: std r31 after lbz; li r5). Each member
    alone (up to four), then all of them."""
    test = re.compile(r'\(int\)\((?:[^()]|\([^()]*\))*?(?:->|\.)(f_[0-9a-f]+)\) [!=]= \(int\)\(0\)')
    tested = {}
    for m in test.finditer(code):
        tested[m.group(1)] = tested.get(m.group(1), 0) + 1
    keys = [f for f, n in sorted(tested.items())
            if n == len(re.findall(rf'(?:->|\.){f}\b', code))
            and any(re.search(rf'^    u8 {f};$', d, re.M) for d in decls)]
    # FIELD(u8, P, D) tested against zero: FIELD(bool, P, D) (all of them)
    ftest = re.compile(r'\(int\)\(FIELD\(u8, ([^;]*?), (-?\d+)\)\) ([!=]= \(int\)\(0\))')
    fcode = ftest.sub(r'(int)(FIELD(bool, \1, \2)) \3', code)
    # Members also used otherwise (or another record's member of that name:
    # the counts above cannot tell them apart), each alone.
    loose = [f for f in sorted(tested) if f not in keys
             and any(re.search(rf'^    u8 {f};$', d, re.M) for d in decls)][:3]
    if not keys and not loose:
        return [(decls, fcode)] if fcode != code else []
    out = []
    for sub in [[k] for k in keys[:4]] + ([keys] if len(keys) > 1 else []) + [[f] for f in loose]:
        d2 = list(decls)
        for f in sub:
            d2 = [re.sub(rf'^    u8 {f};$', f'    bool {f};', d, flags=re.M) for d in d2]
        out.append((d2, code))
    if fcode != code:
        out += [(decls, fcode), (out[0][0], fcode)]
    return out


def bool_stores(decls, code, calls):
    """[(decls, code, calls)] with the byte stores of a function (FIELD(u8,
    ...) = (u8)(...) and u8 members assigned) made bool stores. bool is
    not a character type, so GCC may move the epilogue's loads above the
    store, as the original does (fn_004e1254 and four like it). A stored
    variable that holds a call's result also gets the callee returning
    bool (fn_00073430 and three like it), as a second variant."""
    fre = re.compile(r'FIELD\(u8, ([^;=]*?), (-?\d+)\) = \(u8\)')
    mre = re.compile(r'(->|\.)(f_[0-9a-f]+) = \(u8\)')
    members = set(m.group(2) for m in mre.finditer(code))
    members = {m for m in members if any(re.search(rf'^    u8 {m};$', d, re.M) for d in decls)}
    if not fre.search(code) and not members:
        return []
    c2 = fre.sub(lambda m: f'FIELD(bool, {m.group(1)}, {m.group(2)}) = (bool)', code)
    d2 = list(decls)
    for m in members:
        c2 = re.sub(rf'(->|\.)({m}) = \(u8\)', r'\1\2 = (bool)', c2)
        d2 = [re.sub(rf'^    u8 {m};$', f'    bool {m};', d, flags=re.M) for d in d2]
    out = [(d2, c2, calls)]
    # (bool)(tN) of a call's result: the callee returns bool
    names = {callee_name(k, v[2]): k for k, v in calls.items()}
    c3, new = c2, dict(calls)
    for t in set(re.findall(r'= \(bool\)\((t\d+)\);', c2)):
        a = re.search(rf'^    {t} = ((?:fn|stub)_[0-9a-f]{{8}}(?:_\d+)?)\(', c2, re.M)
        if not a or a.group(1) not in names or new[names[a.group(1)]][0] == 'void':
            continue
        k = names[a.group(1)]
        new[k] = ('bool',) + tuple(new[k][1:])
        c3 = re.sub(rf'^    \w[\w ]*\*? {t};$', f'    bool {t};', c3, count=1, flags=re.M)
    if new != calls:
        out.append((d2, c3, new))
    return out


def pure_stubs(calls):
    """[calls] with the callees in the same file that return a value
    declared pure (all of them, then each alone if there are several).
    GCC then moves the copy of a parameter kept across the call after the
    prologue's register saves, as the original does (fn_0047092c and ten
    others: mr r29,r3 after std r28; a callee the original's compiler
    found pure itself)."""
    keys = [t for t, (rtype, _, local) in calls.items() if local and local != 'pure' and rtype != 'void']
    # Extern callees too (fn_005c6e08 and five others: a library compare
    # declared pure lets GCC set up its arguments before the stdu).
    ext = [t for t, (rtype, _, local) in calls.items()
           if not local and local != EXTERN_PURE and rtype != 'void']
    out = []
    subs = ([keys] + ([[k] for k in keys] if len(keys) > 1 else [])) if keys else []
    if ext:
        subs += [ext] + ([[k] for k in ext[:4]] if len(ext) > 1 else [])
        if keys:
            subs.append(keys + ext)
    for sub in subs:
        new = dict(calls)
        for k in sub:
            r, t, l = new[k]
            new[k] = (r, t, 'pure' if l else EXTERN_PURE)
        out.append(new)
    return out


def local_pads(decls, code, address):
    """[(decls, code)] with the local l (char l[N], or struct unk_<a>_l)
    8 to 64 bytes bigger: the original's frame is bigger than ours for the
    same code (fn_00ec8bf8: 144 bytes where the lifted char l[8] gives
    128; the hkReferencedObject_5 clones: 192 for 176; fn_00a987b0: 176 for
    128)."""
    out = []
    are = re.compile(r'^(    char l\[)(\d+)(\])', re.M)
    if are.search(code):
        out += [(decls, are.sub(lambda m: f'{m.group(1)}{int(m.group(2)) + k}{m.group(3)}', code, count=1))
                for k in (8, 16, 24, 32, 40, 48, 56, 64)]
    name = f'struct unk_{address:08x}_l {{'
    for i, d in enumerate(decls):
        if d.startswith(name) and d.rstrip().endswith('};'):
            for k in (8, 16, 24, 32, 40, 48, 56, 64):
                nd = d.rstrip()[:-2] + f'    u32 pad_frame[{k // 4}];\n}};'
                out.append((decls[:i] + [nd] + decls[i + 1:], code))
    return out


def vec_temps(code, limit=8):
    """Vector arithmetic with a nested multiply-add computed first into a
    temporary: `r = vec_nmsub(a, b, vec_madd(c, d, z))` as
    `vector float p = vec_madd(c, d, z); r = vec_nmsub(a, b, p);`. GCC
    then allocates the shuffle masks' registers as the original does
    (fn_000bc114, a cross product; with struct_return). Each nested
    vec_madd/vec_nmsub/vec_add/vec_sub argument of a vector call is tried
    alone, and all of them together. [] if there is none."""
    lines = code.split('\n')
    out = []
    for i, line in enumerate(lines):
        if 'vec_' not in line or i == 0:
            continue
        ind = re.match(r'\s*', line).group(0)
        nested = []                                       # (start, end) of nested call arguments
        for m in VEC_CALL.finditer(line):
            args = _args_at(line, m.end() - 1)
            if not args:
                continue
            for s, e in args:
                a = line[s:e].strip()
                if re.match(r'vec_(madd|nmsub|add|sub)\(', a) and _close(a, a.index('(')) == len(a):
                    lead = len(line[s:e]) - len(line[s:e].lstrip())
                    nested.append((s + lead, e))
        nested = [n for n in nested if not any(o != n and o[0] <= n[0] and n[1] <= o[1] for o in nested)]
        def hoisted(chosen):
            new_line, decls = line, []
            for k, (s, e) in sorted(enumerate(chosen), key=lambda x: -x[1][0]):
                name = f'vt{i}_{k}'
                decls.insert(0, f'{ind}vector float {name} = {line[s:e]};')
                new_line = new_line[:s] + name + new_line[e:]
            return '\n'.join(lines[:i] + decls + [new_line] + lines[i + 1:])
        for n in nested[::-1]:
            out.append(hoisted([n]))
        if len(nested) > 1:
            out.append(hoisted(nested))
    return list(dict.fromkeys(out))[:limit]


def vec_struct_temps(code):
    """vec_temps on the struct-returned form (struct_return)."""
    sret = struct_return(code)
    return vec_temps(sret) if sret else []


def switch_types(code):
    """The code with a parameter it switches on declared u8, then u16: the
    original indexes the jump table with the byte or halfword (rlwinm
    r9,r3,2,22,29), where the lifter declares int (fn_005a2b88)."""
    first, body = code.split('\n', 1)
    out = []
    for name in dict.fromkeys(re.findall(r'\bswitch \((?:\(\w+\))?\(?(a\d+)\)?\)', body)):
        pm = re.search(rf'\b(int|u32) {name}\b(?=[,)])', first)
        if pm:
            out += [first[:pm.start()] + f'{ty} {name}' + first[pm.end():] + '\n' + body for ty in ('u8', 'u16')]
    return out


def _close(text, i):
    """Index just past the parenthesis that closes the one at text[i]."""
    depth = 0
    for j in range(i, len(text)):
        depth += {'(': 1, ')': -1}.get(text[j], 0)
        if depth == 0:
            return j + 1
    return -1


def store_flags(code):
    """The code with GCC's sign-bit forms of a comparison written as the
    comparison: (u32)(x + -1) >> 31 is x == 0 and (u32)(-(x)) >> 31 is
    x != 0 when x is a zero-extended byte or halfword, and GCC then works
    on the 64-bit register (rldicl r,r,1,63) where the shift form gives
    rlwinm (fn_0078d5cc, fn_00862b78). [] if there are none."""
    out, i, changed = [], 0, False
    key = '((u32)('
    while True:
        j = code.find(key, i)
        if j < 0:
            out.append(code[i:])
            break
        inner_start = j + len('((u32)')
        inner_end = _close(code, inner_start)
        tail = code[inner_end:inner_end + len(' >> 31)')]
        if inner_end < 0 or tail != ' >> 31)':
            out.append(code[i:j + 1])
            i = j + 1
            continue
        inner = code[inner_start + 1:inner_end - 1]
        new = None
        if inner.endswith(' + -1'):
            new = f'({inner[:-len(' + -1')]} == 0)'
        elif inner.startswith('-(int)(') and _close(inner, len('-(int)')) == len(inner):
            new = f'({inner[len('-(int)'):]} != 0)'
        elif inner.startswith('-(') and _close(inner, 1) == len(inner):
            new = f'({inner[1:]} != 0)'
        if new is None:
            out.append(code[i:j + 1])
            i = j + 1
            continue
        out.append(code[i:j] + new)
        i = inner_end + len(' >> 31)')
        changed = True
    return [''.join(out)] if changed else []


RETURN_TYPES = {'u8': ('u32', 'int'), 'u16': ('u32', 'int'), 's8': ('int', 'u32'), 's16': ('int', 'u32'),
                'int': ('u32',), 'u32': ('int',)}


def return_types(code):
    """The code with another declared return type: the lifter reads it from
    how the caller-visible register is extended, but a byte field returned
    as unsigned int is zero-extended the same way (clrldi r3,r0,56 for
    u32, fn_003f9e74), and int and u32 differ only in extsw/clrldi."""
    first, rest = code.split('\n', 1)
    m = re.match(r'^(\w+) (fn_[0-9a-f]{8}\(.*)$', first)
    if not m or m.group(1) not in RETURN_TYPES:
        return []
    return [f'{ty} {m.group(2)}\n{rest}' for ty in RETURN_TYPES[m.group(1)]]


def _statements(lines, ind):
    """lines (one block's body at indentation ind) grouped into statements:
    a compound statement keeps all its lines up to its closing brace."""
    out, i = [], 0
    pad = ' ' * ind
    while i < len(lines):
        j = i + 1
        if lines[i].endswith('{'):
            while j < len(lines) and not (lines[j].startswith(pad + '}') and lines[j][ind:ind + 1] == '}' and lines[j] == pad + '}'):
                j += 1
            j += 1
        out.append(lines[i:j])
        i = j
    return out


def _tail_returns(stmt, ind, var, template):
    """The compound statement stmt (an if/else chain at indentation ind)
    with each branch's final assignment to var turned into a return of
    template, or None when a branch does not end in one (or in a return)."""
    pad = ' ' * ind
    if not stmt[0].startswith(pad + 'if ') or not stmt[0].endswith('{'):
        return None
    heads = [k for k, l in enumerate(stmt) if l.startswith(pad + '}') or k == 0]
    if not stmt[heads[-1]].startswith(pad + '} else {') and len(heads) and stmt[-1] != pad + '}':
        return None
    if not any(stmt[k] == pad + '} else {' for k in heads):
        return None                                      # a path that skips every branch
    out = []
    for n, k in enumerate(heads):
        end = heads[n + 1] if n + 1 < len(heads) else len(stmt) - 1
        if k == len(stmt) - 1:
            break
        body = stmt[k + 1:end]
        out.append(stmt[k])
        parts = _statements(body, ind + 4)
        if not parts:
            return None
        last = parts[-1]
        m = re.fullmatch(rf' {{{ind + 4}}}{var} = (.*);', last[0]) if len(last) == 1 else None
        if m:
            parts[-1] = [f'{pad}    return {template.replace("@", "(" + m.group(1) + ")")};']
            parts = _fold_returns(parts, ind + 4) or parts
        elif len(last) == 1 and last[0].strip().startswith('return'):
            pass
        else:
            new = _tail_returns(last, ind + 4, var, template)
            if new is None:
                return None
            parts[-1] = new
        out += [l for part in parts for l in part]
    out.append(stmt[-1])
    return out


def _fold_returns(parts, ind):
    """parts (statements of one block at indentation ind) with a final
    return of one variable folded into the if/else before it (see
    branch_returns), or None when it does not end that way."""
    pad = ' ' * ind
    m = re.fullmatch(rf'{pad}return (.*);', parts[-1][0]) if parts and len(parts[-1]) == 1 else None
    if not m:
        return None
    names = set(re.findall(r'\b([vt]\d+)\b', m.group(1)))
    if len(names) != 1:
        return None
    var = names.pop()
    template = re.sub(rf'\b{var}\b', '@', m.group(1))
    parts = parts[:-1]
    while parts and len(parts[-1]) == 1:                 # v2 = (int)(v1); before the return
        a = re.fullmatch(rf'{pad}{var} = (.*);', parts[-1][0])
        inner = set(re.findall(r'\b([vt]\d+)\b', a.group(1))) if a else set()
        if not a or len(inner) != 1:
            return None
        name = inner.pop()
        template = template.replace('@', '(' + re.sub(rf'\b{name}\b', '@', a.group(1)) + ')')
        var = name
        parts = parts[:-1]
    if not parts:
        return None
    new = _tail_returns(parts[-1], ind, var, template)
    return None if new is None else parts[:-1] + [new]


def branch_returns(code):
    """The code with a final return of a variable set in each branch of the
    if/else before it written as a return in each branch, recursively: GCC
    lays out and predicts early returns differently (fn_00a0a3ac). [] if
    the function does not end that way."""
    lines = code.split('\n')
    parts = _fold_returns(_statements(lines[1:-1], 4), 4)
    if parts is None:
        return []
    return ['\n'.join([lines[0]] + [l for part in parts for l in part] + [lines[-1]])]

WIDE_OP = re.compile(r'\(u64\)\(\(u32\)\(([^()]*(?:\([^()]*\))*[^()]*)\) ([|^&]) (0x[0-9a-f]+)\)')


def wide_ops(code):
    """The code with a 64-bit value combined with a constant without first
    being cut to 32 bits ((u64)((u32)(x) | K) as (u64)((x) | K)): the
    original reads and writes the doubleword (ld; oris; std, fn_000fcd2c).
    [] if there is none."""
    new = WIDE_OP.sub(r'(u64)((\1) \2 \3)', code)
    return [new] if new != code else []


XOR_COMPARE = re.compile(r'\(int\)\(\(u32\)\(([^()]*(?:\([^()]*\))*[^()]*)\) \^ 0x([0-9a-f]{1,4})0000\) ([!=]=) \(int\)\((-?\d+)\)')


def xor_compares(code):
    """The code with GCC's comparison against a 32-bit constant (xoris
    then cmpwi: (int)((u32)(x) ^ 0xHHHH0000) != (int)(L)) written as the
    comparison it was, (int)(x) != 0xHHHHLLLL: GCC then puts the xor in
    a scratch register (fn_0059ad84). [] if there is none."""
    def fold(m):
        value = ((int(m.group(2), 16) << 16) ^ (int(m.group(4)) & 0xffffffff)) & 0xffffffff
        signed = value - (1 << 32) if value & 0x80000000 else value
        return f'(int)({m.group(1)}) {m.group(3)} (int)({signed})'
    new = XOR_COMPARE.sub(fold, code)
    return [new] if new != code else []


ZERO_TEST_B = re.compile(r'^( +)if \(\((int|u32)\)\(([^()]*(?:\([^()]*\))*[^()]*)\) ([!=]=) \((?:int|u32)\)\(0\)\) \{$', re.M)


def hinted(words):
    """Whether any conditional branch in words carries a static prediction
    hint (BO 01z1t/0011t with the a bit set: beq-, bne+ ...)."""
    for w in words:
        if w >> 26 in (16, 19):
            bo = (w >> 21) & 31
            if bo in (6, 7, 14, 15):
                return True
    return False


def expect_tests(code, limit=6):
    """The code with tests against zero marked unlikely to be zero
    (__builtin_expect((int)(x) == 0, 0)), each alone and then all: the
    original's branch carries a static hint (beq-) that GCC gives only to
    such tests (fn_00a43dfc). [] if there is none."""
    tests = list(ZERO_TEST_B.finditer(code))
    if not tests:
        return []

    def mark(m, likely=0):
        ind, ty, x, op = m.groups()
        cond = f'__builtin_expect(({ty})({x}) == 0, {likely})'
        return f'{ind}if ({cond} == 0) {{' if op == '!=' else f'{ind}if ({cond}) {{'
    out = []
    for m in tests[:limit]:
        out.append(code[:m.start()] + mark(m) + code[m.end():])
    if len(tests) > 1:
        out.append(ZERO_TEST_B.sub(mark, code))
    return out


def composites(code):
    """Two whole-function transforms one after the other (a void version
    with int parameters, merged ifs with a flipped tail, ...): the single
    transforms are tried already, but a function may need two."""
    single = [lambda c: [voided(c)], lambda c: [struct_return(c)], lambda c: int_params(c)[-1:], lambda c: uint_params(c)[-1:],
              merge_ors, lambda c: tail_flips(c)[-1:], memsets, lambda c: pointer_tests(c)[-1:],
              lambda c: inline_helpers(c)[-1:], lambda c: flips(c)[:2], lambda c: swaps(c)[:2], hoist_loads, lambda c: hoist_args_b(c, 2),
              store_flags, switch_types, return_types, branch_returns, wide_ops, xor_compares,
              unsigned_counts, wide_signs]
    firsts = []
    for f in single:
        firsts += [(i, v) for i, v in [(single.index(f), v) for v in f(code)] if v and v != code]
    out = []
    for i, first in firsts:
        for j, g in enumerate(single):
            if j <= i:
                continue
            try:
                out += [v for v in g(first) if v and v != first]
            except (IndexError, AttributeError, ValueError):
                continue
    return list(dict.fromkeys(out))[:MAX_COMPOSITES]


def u32_objects_unread(code, calls):
    """u32_objects, each also with unread call results dropped
    (unread_results): fn_006ee7b8 needs the u32 object, the bool flag and
    its callee declared void."""
    out = []
    for c, k in u32_objects(code, calls):
        out.append((c, k))
        unread = unread_results(c, k)
        if unread is not None:
            out.append(unread)
    return out


def nested_calls(code):
    """The code with a call's result that only the next statement reads
    written into that statement: all such results at once, then each
    alone. A virtual call's function is then loaded before the inner call
    (fn_003c546c, 38 near-misses: `a0->vf313(fn_000769b4(...), a2)`)."""
    lines = code.split('\n')
    found = []
    for i in range(1, len(lines) - 1):
        m = re.fullmatch(r'(\s+)(t\d+) = (.*\b(?:fn|stub)_[0-9a-f]{8}(?:_\d+)?\(.*\));', lines[i])
        if not m or not re.search(rf'\b{m.group(2)}\b', lines[i + 1]) or re.match(r'\s*(?:if|while|for|switch|return)\b', lines[i + 1]):
            continue
        if len(re.findall(rf'\b{m.group(2)}\b', code)) != 3 or len(re.findall(rf'\b{m.group(2)}\b', lines[i + 1])) != 1:
            continue
        if not re.search(r'->vf\d+\(|\b(?:fn|stub)_[0-9a-f]{8}(?:_\d+)?\(', lines[i + 1]):
            continue
        found.append(i)
    def apply(sel):
        out = list(lines)
        temps = []
        for i in sorted(sel, reverse=True):
            m = re.fullmatch(r'(\s+)(t\d+) = (.*);', out[i])
            temps.append(m.group(2))
            out[i + 1] = re.sub(rf'\b{m.group(2)}\b', lambda _: f'({m.group(3)})', out[i + 1])
            del out[i]
        return '\n'.join(l for l in out if not any(re.fullmatch(rf'\s+[\w ]+\*? {t};', l) for t in temps))
    if not found:
        return []
    sets = [found] + ([[i] for i in found][:4] if len(found) > 1 else [])
    return [apply(x) for x in sets]


def variants(code):
    """Other forms of a lifted function: statement orders, inverted ifs,
    swapped comparisons, a void version, a struct returned by value, and a
    few statement orders of each."""
    void = voided(code)
    sret = struct_return(code)
    extras = [v for v in (sret, void) if v]
    for other in unsigned_counts(code) + wide_signs(code) + xor_compares(code) + wide_ops(code) + branch_returns(code) + return_types(code) + store_flags(code) + switch_types(code) + hoist_loads(code) + held_stores(code) + nested_calls(code) + hoist_args_b(code) + uint_params(code) + uint_composites(code) + vec_temps(code) + vec_struct_temps(code) + inline_helpers(code) + memsets(code) + pointer_tests(code) + int_params(code) + merge_ors(code) + tail_flips(code) + flips(code) + swaps(code) + ([void] if void else []):
        extras.append(other)
        extras += reorders(other)[:24]
    extras = list(dict.fromkeys(extras))[:MAX_EXTRAS]
    return list(dict.fromkeys(extras + reorders(code) + composites(code)))


_GA_INDEX = [
    (re.compile(r'\(int\)\(\(int\)\(\(u32\)\((.+)\) << (\d)\)\)'), lambda x, m: f'(int)({x})'),
    (re.compile(r'\(int\)\(\(unsigned long long\)\((.+)\) << (\d)\)'), lambda x, m: f'(u32)({x})'),
    (re.compile(r'\(int\)\(\(\(u32\)\((.+)\) << (\d)\) & (0x[0-9a-f]+)\)'),
     lambda x, m: {0xff: f'(u8)({x})', 0xffff: f'(u16)({x})'}.get(int(m.group(3), 16) >> int(m.group(2)))),
]


def global_arrays(decls, code):
    """[(decls, code)]: an extern char global read only through
    FIELD(T, (char*)g + (i << S), D) declared as an array of records of
    1 << S bytes with a member at each D, g[i].v: GCC indexes a global
    array with a sign-extended offset and no clrldi of the address
    (fn_00739d0c). A member at or past the record's end is a flexible
    array, g[i].x[k] (there: struct { char p[4]; u32 x[]; }, D 4)."""
    fa = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    tag = fa.group(1) if fa else 'x'
    out = []
    for d in decls:
        gm = re.fullmatch(r'extern char (g_[0-9a-f]{8}_\d+)\[\];', d)
        if not gm:
            continue
        g = gm.group(1)
        spans, i = [], 0
        while True:
            j = code.find(f'FIELD(', i)
            if j < 0:
                break
            depth, e = 0, None
            for n in range(j + 5, len(code)):
                if code[n] == '(':
                    depth += 1
                elif code[n] == ')':
                    depth -= 1
                    if depth == 0:
                        e = n
                        break
            if e is None:
                break
            args = _top_split(code[j + 6:e])
            i = j + 6
            if len(args) == 3 and args[1].startswith(f'(char*){g} + '):
                spans.append((j, e + 1, args))
        if not spans or len(spans) != len(re.findall(rf'\b{g}\b', code)):
            continue
        acc, shift = [], None
        for st, en, (t, base, disp) in spans:
            off = base[len(f'(char*){g} + '):]
            idx = None
            for rx, mk in _GA_INDEX:
                m = rx.fullmatch(off)
                if m and m.group(1).count('(') == m.group(1).count(')'):
                    idx = mk(m.group(1), m)
                    break
            sz = SIZES.get(t)
            if idx is None or not sz or not disp.isdigit() or shift not in (None, int(m.group(2))):
                break
            shift = int(m.group(2))
            acc.append((st, en, t, sz, int(disp), idx))
        else:
            e = 1 << shift
            inside = sorted({(dd, t, sz) for _, _, t, sz, dd, _ in acc if dd + sz <= e})
            past = {(t, sz) for _, _, t, sz, dd, _ in acc if dd + sz > e}
            if len(past) > 1 or any(dd < e < dd + sz for _, _, t, sz, dd, _ in acc):
                continue
            if any(dd % sz for dd, _, sz in inside) or any(e % sz for _, _, _, sz, _, _ in acc):
                continue
            if any(x[0] < y[0] + y[2] for x, y in zip(inside[1:], inside)):
                continue                           # overlapping members
            name = f'ga_{tag}_{g[11:]}'
            mem, pos = [], 0
            for dd, t, sz in inside:
                if dd > pos:
                    mem.append(f'    char p_{pos:x}[{dd - pos}];')
                mem.append(f'    {t} f_{dd:x};')
                pos = dd + sz
            if e > pos:
                mem.append(f'    char p_{pos:x}[{e - pos}];')
            if past:
                (pt, psz), = past
                mem.append(f'    {pt} x[];')
            if past and any(dd >= e and (dd - e) % psz for _, _, t, sz, dd, _ in acc if dd + sz > e):
                continue
            new = code
            for st, en, t, sz, dd, idx in reversed(acc):
                ref = f'{g}[{idx}].f_{dd:x}' if dd + sz <= e else f'{g}[{idx}].x[{(dd - e) // sz}]'
                new = new[:st] + ref + new[en:]
            d2 = [x if x != d else f'struct {name} {{\n' + '\n'.join(mem) + f'\n}};\nextern {name} {g}[];' for x in decls]
            out.append((d2, new))
    return out


_MA_BASE = re.compile(r'\(int\)\((a\d+)\) \+ (.+)')
_MA_OFFS = [   # (index, element size, base offset) of the offset added to the parameter
    (re.compile(r'\(int\)\(\(\(int\)\(\(u32\)\((\w+)\) \* (\d+)\) \+ (\d+)\) \+ (\d+)\)'),
     lambda m: (m.group(1), int(m.group(2)), int(m.group(3)) + int(m.group(4)))),
    (re.compile(r'\(int\)\(\(int\)\(\(u32\)\((\w+)\) \* (\d+)\) \+ (\d+)\)'),
     lambda m: (m.group(1), int(m.group(2)), int(m.group(3)))),
    (re.compile(r'\(int\)\(\(int\)\(\(u32\)\((\w+)\) << (\d)\) \+ (\d+)\)'),
     lambda m: (m.group(1), 1 << int(m.group(2)), int(m.group(3)))),
]


def param_arrays(decls, code):
    """[(decls, code)]: a parameter used only as FIELD(T, (int)(aN) + i * K
    + C, D) declared a pointer to a struct with an array of K-byte records
    at C, aN->e[i].f_D: GCC adds the base offset to the scaled index,
    sign-extends that and adds the pointer with no clrldi (fn_0075b704,
    48-byte records at 0x22e90; the lift declares the parameter int)."""
    head = code.split('\n', 1)[0]
    fa = re.search(r'\bfn_([0-9a-f]{8})\(', head)
    tag = fa.group(1) if fa else 'x'
    out = []
    for pm in re.finditer(r'\b(int|u32|void\*) (a\d+)\b', head):
        a = pm.group(2)
        spans, j = [], 0
        while True:
            j = code.find('FIELD(', j)
            if j < 0:
                break
            e = _balanced(code, j + 5)
            if e is None:
                break
            args = _top_split(code[j + 6:e - 1])
            if len(args) == 3 and (bm := _MA_BASE.fullmatch(args[1])) and bm.group(1) == a:
                spans.append((j, e, args, bm.group(2)))
            j += 6
        uses = len(re.findall(rf'\b{a}\b', code)) - 1
        if not spans or len(spans) != uses:
            continue
        acc = []
        for st, en, (t, _, disp), off in spans:
            got = next((mk(m) for rx, mk in _MA_OFFS if (m := rx.fullmatch(off))), None)
            sz = SIZES.get(t)
            if got is None or not sz or not disp.isdigit() or int(disp) + sz > got[1] or int(disp) % sz:
                break
            acc.append((st, en, t, sz, int(disp)) + got)
        else:
            if len({(k, c) for *_, k, c in acc}) != 1:
                continue
            k, c = acc[0][-2], acc[0][-1]
            fields = sorted({(dd, t, sz) for _, _, t, sz, dd, _, _, _ in acc})
            if any(x[0] < y[0] + y[2] for x, y in zip(fields[1:], fields)) or k % max(sz for _, _, sz in fields):
                continue
            name = f'ma_{tag}_{a}'
            mem, pos = [], 0
            for dd, t, sz in fields:
                if dd > pos:
                    mem.append(f'    char p_{pos:x}[{dd - pos}];')
                mem.append(f'    {t} f_{dd:x};')
                pos = dd + sz
            if k > pos:
                mem.append(f'    char p_{pos:x}[{k - pos}];')
            outer = ([f'    char pad[{c}];'] if c else []) + [f'    {name}_e e[1];']
            new = code
            for st, en, t, sz, dd, idx, _, _ in reversed(acc):
                new = new[:st] + f'{a}->e[{idx}].f_{dd:x}' + new[en:]
            new = new.replace(pm.group(0), f'{name}* {a}', 1)
            d2 = list(decls) + [f'struct {name}_e {{\n' + '\n'.join(mem) + '\n};',
                                f'struct {name} {{\n' + '\n'.join(outer) + '\n};']
            out.append((d2, new))
    return out


def defined_globals(decls):
    """The declarations with each typed extern global (extern T g_...;)
    turned into a definition in this file."""
    return [re.sub(r'^extern (?!char )(\S.*\bg_[0-9a-f]{8}_\d+;)$', r'\1', d) for d in decls]



STATIC_INDEX = re.compile(
    r'FIELD\((\w+(?: \w+)?), (?:\(char\*\)\(\(char\*\)(?:\(&)?(g_[0-9a-f]{8}_\d+)\)? \+ (\d+)\)|\(char\*\)(?:\(&)?(g_[0-9a-f]{8}_\d+)\)?)'
    r' \+ \(int\)\((?:\(\(int\)\((\w+)\) \* (\d+)\) \+ (\d+)|\(int\)\((\w+)\) \* (\d+))\), (\d+)\)')


def static_arrays(decls, code, address):
    """The code with a global read only as an array of records (FIELD(T,
    g + i * S + X, Y)) defined in this file as a static array placed Y bytes
    into the file's data: GCC then reaches it from the section anchor, adds
    the field offset X to the scaled index before sign-extending it and
    keeps Y in the address (fn_0003565c). (decls, code) or None."""
    found = list(STATIC_INDEX.finditer(code))
    if not found:
        return None
    names, sizes, ys, fields = set(), set(), set(), {}
    for m in found:
        ty, g1, hi, g2, v1, s1, x1, v2, s2, lo = m.groups()
        names.add(g1 or g2)
        sizes.add(int(s1 or s2))
        ys.add(int(hi or 0) + int(lo))
        x = int(x1 or 0)
        if fields.setdefault(x, ty) != ty:
            return None
    if len(names) != 1 or len(sizes) != 1 or len(ys) != 1:
        return None
    g, size, y = names.pop(), sizes.pop(), ys.pop()
    rest = STATIC_INDEX.sub('', code)
    if re.search(rf'\b{g}\b', rest):
        return None                                      # used some other way too
    lines, pos = [], 0
    for x in sorted(fields):
        if x < pos:
            return None
        if x > pos:
            lines.append(f'    char pad_{pos:x}[{x - pos}];')
        lines.append(f'    {fields[x]} f_{x:x};')
        pos = x + SIZES.get(fields[x], 4)
    if pos > size:
        return None
    if pos < size:
        lines.append(f'    char pad_{pos:x}[{size - pos}];')
    tag = f'unk_{address:08x}_e'

    def repl(m):
        ty, g1, hi, g2, v1, s1, x1, v2, s2, lo = m.groups()
        return f'{g}[{v1 or v2}].f_{int(x1 or 0):x}'
    new = [d for d in decls if not re.search(rf'\b{g}\b', d)]
    new += ['struct ' + tag + ' {\n' + '\n'.join(lines) + '\n};',
            f'static char g_pad_{address:08x}[{y}];',          # referenced first, so placed first
            f'void* stub_keep_{address:08x}() {{ return g_pad_{address:08x}; }}',
            f'static {tag} {g}[64];']
    return new, STATIC_INDEX.sub(repl, code)

LOOP_HEAD = re.compile(r'^( +)for \((v\d+) = 0; \2 < (\d+); \2\+\+\) \{$')
STRUCT_LINE = re.compile(r'^    (\S.*?) (f_[0-9a-f]+|pad_[0-9a-f]+(?:\[\d+\])?);$')


def _field_size(ty):
    if ty == 'BF8':
        return 1
    return SIZES.get(ty, 4)


def indexed_loops(decls, code, address):
    """The code with pointers stepped through a counted loop (p = &a0->f_X;
    for (i = 0; i < N; i++) { ... FIELD(T, p, off) ...; p += S; }) written
    as an array of records indexed by the counter, a0->r_X[i].f_off, with
    the struct's fields in the array's range made fields of its records:
    GCC reduces the strength of a declared array's index differently from
    a stepped pointer (fn_000196b4). (decls, code) or None."""
    lines = code.split('\n')
    decls = list(decls)
    changed = False
    h = 0
    while h < len(lines):
        m = LOOP_HEAD.match(lines[h])
        if not m:
            h += 1
            continue
        ind, iv, count = m.group(1), m.group(2), int(m.group(3))
        e = next((k for k in range(h + 1, len(lines)) if lines[k] == ind + '}'), None)
        if e is None:
            return None
        steps, k = {}, e - 1
        while k > h:
            sm = re.fullmatch(rf'{ind}    (v\d+) = \(void\*\)\(\(char\*\)\1 \+ (\d+)\);', lines[k])
            if not sm:
                break
            steps[sm.group(1)] = (int(sm.group(2)), k)
            k -= 1
        if not steps or any(re.match(rf'^ +{iv} = ', l) for l in lines):
            h = e + 1
            continue
        groups, drop = {}, set()
        for var, (stride, si_) in steps.items():
            sets = [i for i, l in enumerate(lines) if re.match(rf'^ +{var} = ', l)]
            inits = [i for i in sets if i < h]
            if len(inits) != 1 or len(sets) != 2:
                return None
            lb = _loop_base(lines[inits[0]], var)
            if lb is None:
                return None
            groups.setdefault((lb[0], stride), []).append((var, lb[1]))
            drop |= {inits[0], si_}
        lines = [l for i, l in enumerate(lines) if i not in drop
                 and not re.fullmatch(r'    void\* (v\d+);', l) or (re.fullmatch(r'    void\* (v\d+);', l)
                                                                  and l.split()[-1][:-1] not in steps)]
        text = '\n'.join(lines)
        for (base, stride), members in groups.items():
            low = min(off for _, off in members)
            end = low + count * stride
            tag = _base_tag(base, lines[0], decls, text)
            if tag is None:
                return None
            si = next((i for i, d in enumerate(decls) if d.startswith(f'struct {tag} {{')), None)
            if si is None:
                return None
            struct_fields = []
            for l in decls[si].split('\n')[1:-1]:
                fm = STRUCT_LINE.match(l)
                if not fm:
                    return None
                if not fm.group(2).startswith('pad_'):
                    struct_fields.append((int(fm.group(2)[2:], 16), fm.group(1), fm.group(2)))
            fields = {}
            arr = f'{base}->r_{low:x}'

            def note(r, ty):
                if fields.setdefault(r, ty) != ty:
                    raise ValueError
            try:
                for var, off in members:
                    rel = off - low

                    def access(fm):
                        r = rel + int(fm.group(2) or 0) + int(fm.group(3))
                        note(r, fm.group(1))
                        return f'{arr}[{iv}].f_{r:x}'
                    text = re.sub(rf'FIELD\(([\w ]+), (?:\(char\*\){var} \+ (-?\d+)|{var}), (-?\d+)\)', access, text)
                    addr = f'&{arr}[{iv}]'
                    text = re.sub(rf'\b{var}\b', f'((void*)({addr}))' if rel == 0 else f'((void*)((char*)({addr}) + {rel}))', text)
                kept = []
                for off, ty, name in struct_fields:
                    if not low <= off < end:
                        kept.append((off, ty, name))
                        continue
                    idx, r = divmod(off - low, stride)
                    pat = re.escape(f'{base}->f_{off:x}') + r'\b'
                    if re.search(pat, text):
                        note(r, ty)
                        text = re.sub(pat, f'{arr}[{idx}].f_{r:x}', text)
            except ValueError:
                return None
            if re.search(r'(?<![\]\w])f_(' + '|'.join(f'{o:x}' for o, _, _ in struct_fields if low <= o < end) + r')\b', text) \
                    if any(low <= o < end for o, _, _ in struct_fields) else False:
                return None                              # a field of the range reached some other way
            pos, rec = 0, []
            for r in sorted(fields):
                if r < pos or r < 0:
                    return None
                if r > pos:
                    rec.append(f'    char pad_{pos:x}[{r - pos}];')
                rec.append(f'    {fields[r]} f_{r:x};')
                pos = r + _field_size(fields[r])
            if pos > stride:
                return None
            if pos < stride:
                rec.append(f'    char pad_{pos:x}[{stride - pos}];')
            rtag = f'unk_{address:08x}_r{low:x}'
            kept.append((low, rtag, f'r_{low:x}[{count}]'))
            out, pos = [], 0
            for off, ty, name in sorted(kept):
                if off < pos:
                    return None
                if off > pos:
                    out.append(f'    char pad_{pos:x}[{off - pos}];')
                out.append(f'    {ty} {name};')
                pos = off + (count * stride if ty == rtag else _field_size(ty))
            decls[si] = f'struct {tag} {{\n' + '\n'.join(out) + '\n};'
            decls.insert(si, f'struct {rtag} {{\n' + '\n'.join(rec) + '\n};')
        lines = text.split('\n')
        changed = True
        h += 1
    return (decls, '\n'.join(lines)) if changed else None

def _loop_base(line, var):
    """(base, offset) of a pointer's start: v = &a0->f_X, v = a0,
    v = (char*)a0 + N, the same on a global or on the local struct l.
    None for any other start."""
    for pat, hexa in ((rf' +{var} = \(void\*\)\(\(&(a\d+|\(&g_[0-9a-f]{{8}}_\d+\)|\(&l\))->f_([0-9a-f]+)\)\);', True),
                      (rf' +{var} = \(void\*\)\((a\d+)\)();', True),
                      (rf' +{var} = \(void\*\)\(\((&l)\)\)();', True),
                      (rf' +{var} = \(void\*\)\(\(char\*\)(a\d+) \+ (\d+)\);', False),
                      (rf' +{var} = \(void\*\)\(\(\(char\*\)(&l) \+ (\d+)\)\);', False)):
        m = re.fullmatch(pat, line)
        if m:
            base = '(&l)' if m.group(1) in ('&l', '(&l)') else m.group(1)
            return base, int(m.group(2) or '0', 16 if hexa else 10)
    return None


def _base_tag(base, header, decls, text):
    """The struct tag of a loop's base: a parameter's pointee, a global's
    type or the local struct l's type. None if unknown."""
    if base.startswith('a'):
        m = re.search(rf'(unk_\w+)\* {base}\b', header)
    elif base == '(&l)':
        m = re.search(r'^    (unk_\w+) l;$', text, re.M)
    else:
        g = base[2:-1]
        m = next((x for x in (re.match(rf'^extern (unk_\w+) {g};$', d) for d in decls) if x), None)
    return m.group(1) if m else None


def _array_struct(decls, header, base, low, count, stride, fields, text, address):
    """decls with base's struct holding an array of count records of stride
    bytes at low (fields: offset -> type, added to by references in text to
    the struct's fields in that range, which become array elements), and
    text with those references rewritten. (decls, text, record tag) or
    None."""
    end = low + count * stride
    tag = _base_tag(base, header, decls, text)
    if tag is None:
        return None
    si = next((i for i, d in enumerate(decls) if d.startswith(f'struct {tag} {{')), None)
    if si is None:
        return None
    struct_fields = []
    for l in decls[si].split('\n')[1:-1]:
        fm = STRUCT_LINE.match(l)
        if not fm:
            return None
        if not fm.group(2).startswith('pad_'):
            struct_fields.append((int(fm.group(2)[2:], 16), fm.group(1), fm.group(2)))
    arr = f'{base}->r_{low:x}'
    kept = []
    for off, ty, name in struct_fields:
        if not low <= off < end:
            kept.append((off, ty, name))
            continue
        idx, r = divmod(off - low, stride)
        pat = re.escape(f'{base}->f_{off:x}') + r'\b'
        if re.search(pat, text):
            if fields.setdefault(r, ty) != ty:
                return None
            text = re.sub(pat, f'{arr}[{idx}].f_{r:x}', text)
    inside = [f'{o:x}' for o, _, _ in struct_fields if low <= o < end]
    if inside and re.search(r'(?<![\]\w>])f_(' + '|'.join(inside) + r')\b', text):
        return None                                      # a field of the range reached some other way
    pos, rec = 0, []
    for r in sorted(fields):
        if r < pos or r < 0:
            return None
        if r > pos:
            rec.append(f'    char pad_{pos:x}[{r - pos}];')
        rec.append(f'    {fields[r]} f_{r:x};')
        pos = r + _field_size(fields[r])
    if pos > stride:
        return None
    if pos < stride:
        rec.append(f'    char pad_{pos:x}[{stride - pos}];')
    rtag = f'unk_{address:08x}_r{low:x}'
    kept.append((low, rtag, f'r_{low:x}[{count}]'))
    out, pos = [], 0
    for off, ty, name in sorted(kept):
        if off < pos:
            return None
        if off > pos:
            out.append(f'    char pad_{pos:x}[{off - pos}];')
        out.append(f'    {ty} {name};')
        pos = off + (count * stride if ty == rtag else _field_size(ty))
    decls = list(decls)
    decls[si] = f'struct {tag} {{\n' + '\n'.join(out) + '\n};'
    decls.insert(si, f'struct {rtag} {{\n' + '\n'.join(rec) + '\n};')
    return decls, text, rtag


def pointer_loops(decls, code, address):
    """The code with a pointer stepped through a do-while loop up to an end
    address (p = &a0->f_X; do { ... p += S; } while (&a0->f_END != p);)
    written as a typed pointer over an array of records, for (p = a0->r_X;
    p != a0->r_X + N; p++): only a declared array lets GCC count the
    iterations and predict the loop branch (fn_0003dca4). (decls, code) or
    None."""
    lines = code.split('\n')
    changed = False
    h = 0
    while h < len(lines):
        if not lines[h].endswith('do {'):
            h += 1
            continue
        ind = lines[h][:-len('do {')]
        e = next((k for k in range(h + 1, len(lines)) if lines[k].startswith(ind + '} while (')), None)
        if e is None:
            return None
        sm = re.fullmatch(rf'{ind}    (v\d+) = \(void\*\)\(\(char\*\)\1 \+ (\d+)\);', lines[e - 1])
        if not sm:
            h = e + 1
            continue
        var, stride = sm.group(1), int(sm.group(2))
        cm = re.fullmatch(rf'{ind}\}} while \(\(int\)\(\(&(a\d+|\(&g_[0-9a-f]{{8}}_\d+\)|\(&l\))->f_([0-9a-f]+)\)\) != \(int\)\({var}\)\);', lines[e]) \
            or re.fullmatch(rf'{ind}\}} while \(\(int\)\({var}\) != \(int\)\(\(&(a\d+|\(&g_[0-9a-f]{{8}}_\d+\)|\(&l\))->f_([0-9a-f]+)\)\)\);', lines[e])
        sets = [i for i, l in enumerate(lines) if re.match(rf'^ +{var} = ', l)]
        if not cm or len(sets) != 2 or sets[0] >= h:
            h = e + 1
            continue
        base, end = cm.group(1), int(cm.group(2), 16)
        lb = _loop_base(lines[sets[0]], var)
        if lb is None or lb[0] != base or any(re.search(rf'\b{var}\b', l) for l in lines[e + 1:]):
            h = e + 1
            continue
        low = lb[1]
        if end <= low or (end - low) % stride:
            h = e + 1
            continue
        count = (end - low) // stride
        fields = {}

        def access(fm):
            r = int(fm.group(2) or 0) + int(fm.group(3))
            if fields.setdefault(r, fm.group(1)) != fm.group(1):
                raise ValueError
            return f'{var}->f_{r:x}'
        body = '\n'.join(lines[h + 1:e - 1])
        try:
            body = re.sub(rf'FIELD\(([\w ]+), (?:\(char\*\){var} \+ (-?\d+)|{var}), (-?\d+)\)', access, body)
        except ValueError:
            return None
        rest = '\n'.join(lines[:sets[0]] + lines[sets[0] + 1:h] + ['@BODY@'] + lines[e + 1:])
        made = _array_struct(decls, lines[0], base, low, count, stride, fields, rest.replace('@BODY@', body), address)
        if made is None:
            h = e + 1
            continue
        decls, text, rtag = made
        arr = f'{base}->r_{low:x}'
        text = re.sub(rf'^    void\* {var};$', f'    {rtag}* {var};', text, flags=re.M)
        new_lines = text.split('\n')
        # put the loop back around the body: the body sits where the do was
        start = sets[0] - (1 if sets[0] < h else 0)
        head = h - 1                                     # index of the body's first line now
        new_lines.insert(head, f'{ind}for ({var} = {arr}; {var} != {arr} + {count}; {var}++) {{')
        body_len = len(body.split('\n')) if body else 0
        new_lines.insert(head + 1 + body_len, f'{ind}}}')
        lines = new_lines
        changed = True
        h = head + 1
    return (decls, '\n'.join(lines)) if changed else None

SCALED = re.compile(r'\(char\*\)(a\d+) \+ \(int\)\(\(u32\)\(([av]\d+)\) << ([1-6])\)')


def indexed_offsets(decls, code, address):
    """The code with a parameter's address plus a scaled index,
    (char*)a0 + (int)((u32)(i) << S), written as the address of an element
    of a member array at offset 0, &a0->r_0[i] with records of 1 << S
    bytes: GCC then adds the base first (add r3,r3,r11, fn_0003dde0).
    (decls, code) or None."""
    m = SCALED.search(code)
    if not m:
        return None
    base, stride = m.group(1), 1 << int(m.group(3))
    if any(x.group(1) == base and int(x.group(3)) != int(m.group(3)) for x in SCALED.finditer(code)):
        return None
    tag = _base_tag(base, code.split('\n', 1)[0], decls, code)
    if tag is None:
        return None
    struct = next((d for d in decls if d.startswith(f'struct {tag} {{')), None)
    if struct is None:
        return None
    offsets = [int(f.group(2)[2:], 16) for f in (STRUCT_LINE.match(l) for l in struct.split('\n')[1:-1])
               if f and not f.group(2).startswith('pad_')]
    first = min(offsets) if offsets else stride
    count = first // stride
    if count < 1:
        return None
    text = SCALED.sub(lambda x: f'(char*)(&{base}->r_0[{x.group(2)}])' if x.group(1) == base else x.group(0), code)
    made = _array_struct(decls, code.split('\n', 1)[0], base, 0, count, stride, {}, text, address)
    if made is None:
        return None
    return made[0], made[1]


def _balanced(text, start):
    """The index just past the parenthesis closing the one at start."""
    depth = 0
    for k in range(start, len(text)):
        depth += (text[k] == '(') - (text[k] == ')')
        if depth == 0:
            return k + 1
    return None


def _strip_parens(text):
    while text.startswith('(') and _balanced(text, 0) == len(text):
        text = text[1:-1]
    return text


_IDX = r'([avt]\d+(?:->f_[0-9a-f]+)?(?: \+ -?\d+)?)'
SCALE_FORMS = [
    # u8 index into a byte table: (u32)(i + -1) & 0xff
    (re.compile(rf'\(u32\)\({_IDX}\) & 0x(ff)'), lambda g: 1),
    # u8 index masked after the shift: ((u32)(i + -1) << 1) & 0x1fe
    (re.compile(rf'\(\(u32\)\({_IDX}\) << (\d+)\) & 0x([0-9a-f]+)'),
     lambda g: 1 << int(g[1]) if int(g[2], 16) == 0xff << int(g[1]) else 0),
    (re.compile(rf'\(int\)\(\(u32\)\({_IDX}\) << (\d+)\)'), lambda g: 1 << int(g[1])),
    (re.compile(rf'\(u32\)\({_IDX}\) << (\d+)'), lambda g: 1 << int(g[1])),
    (re.compile(rf'\(int\)\(\(u32\)\({_IDX}\) << (\d+)\) \+ \(int\)\(\(u32\)\(\1\) << (\d+)\)'),
     lambda g: (1 << int(g[1])) + (1 << int(g[2]))),
    (re.compile(rf'\(int\)\(\(u32\)\({_IDX}\) << (\d+)\) - \(int\)\(\(u32\)\(\1\) << (\d+)\)'),
     lambda g: (1 << int(g[1])) - (1 << int(g[2]))),
    (re.compile(rf'\(int\)\(\(u32\)\(\(int\)\({_IDX}\) \* (\d+)\) << (\d+)\)'), lambda g: int(g[1]) << int(g[2])),
    (re.compile(rf'\(u32\)\(\(int\)\({_IDX}\) \* (\d+)\) << (\d+)'), lambda g: int(g[1]) << int(g[2])),
    (re.compile(rf'\(int\)\({_IDX}\) \* (\d+)'), lambda g: int(g[1])),
]


def _scaled(text):
    """(index variable, stride, offset) of an int offset written as a scaled
    variable plus a constant. None for any other text."""
    text = _strip_parens(text)
    off = 0
    m = re.fullmatch(r'(.*) \+ (-?\d+)', text)
    if m and _balanced('(' + m.group(1) + ')', 0) == len(m.group(1)) + 2:
        text, off = _strip_parens(m.group(1)), int(m.group(2))
    for pat, size in SCALE_FORMS:
        g = pat.fullmatch(text)
        if g:
            stride = size(g.groups())
            index = f'(u8)({g.group(1)})' if ' & 0x' in pat.pattern else g.group(1)
            return (index, stride, off) if stride > 1 or (stride == 1 and index.startswith('(u8)')) else None
    return None


def record_indexes(decls, code, address):
    """The code with fields reached through a parameter's address plus a
    scaled index (FIELD(T, (char*)a0 + (int)(i*72 + 272), 4), the stride
    written as GCC's shifts and adds) as fields of records in a member
    array, a0->r_114[i].f_0: GCC then computes the address as the
    original does (fn_000186ec). (decls, code) or None."""
    header = code.split('\n', 1)[0]
    found = {}                                      # (base, var, stride) -> [(start, end, kind, off, type, k)]
    for m in re.finditer(r'FIELD\(([\w ]+), \(char\*\)(a\d+|\(&l\)) \+ \(int\)\(', code):
        open_ = m.end() - 1
        close = _balanced(code, open_)
        if close is None:
            continue
        sc = _scaled(code[open_ + 1:close - 1])
        km = re.match(r', (-?\d+)\)', code[close:])
        if sc is None or not km:
            continue
        off_key = sc[2] + int(km.group(1)) if sc[1] == 1 else None   # byte tables: one array per offset
        found.setdefault((m.group(2), sc[0], sc[1], off_key), []).append(
            (m.start(), close + km.end(), 'field', sc[2] + int(km.group(1)), m.group(1)))
    if not found:
        return None
    text = code
    lows = {}                                             # base -> offsets where arrays start
    for (b_, _, _, _), us in found.items():
        lows.setdefault(b_, []).append(min(u[3] for u in us))
    for (base, var, stride, off_key), uses in found.items():
        low = min(off for *_, off, _ in uses)
        fields = {}
        for *_, off, ty in uses:
            rel = off - low
            if rel >= stride or fields.setdefault(rel, ty) != ty:
                return None
        tag = _base_tag(base, header, decls, text)
        struct = next((d for d in decls if tag and d.startswith(f'struct {tag} {{')), None)
        if struct is None:
            return None
        offsets = sorted(int(re.match(r'[fr]_([0-9a-f]+)', f.group(2)).group(1), 16)
                         for f in (STRUCT_LINE.match(l) for l in struct.split('\n')[1:-1])
                         if f and re.match(r'[fr]_[0-9a-f]+', f.group(2))) + sorted(lows[base])
        after = [o for o in offsets if o >= low + stride]
        count = max(1, (after[0] - low) // stride) if after else 1
        arr = f'{base}->r_{low:x}'

        def sub(m):
            sc = _scaled(m.group(3))
            if sc is None or sc[0] != var or sc[1] != stride or m.group(2) != base:
                return m.group(0)
            if off_key is not None and sc[2] + int(m.group(4)) != off_key:
                return m.group(0)
            return f'{arr}[{var}].f_{sc[2] + int(m.group(4)) - low:x}'
        pattern = (r'FIELD\(([\w ]+), \(char\*\)(a\d+|\(&l\)) \+ \(int\)\(((?:[^()]|\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\))*)\), (-?\d+)\)')
        text = re.sub(pattern, sub, text)
        made = _array_struct(decls, header, base, low, count, stride, fields, text, address)
        if made is None:
            return None
        decls, text = made[0], made[1]
    return (decls, text) if text != code else None

DEFINED = re.compile(r'^(unk_[0-9a-f]{8}_(g\w+)) (g_[0-9a-f]{8}_\d+);$')
STRUCT_BODY = re.compile(r'^struct (unk_\w+) \{\n(.*)\n\};$', re.S)
FIELD_LINE = re.compile(r'^    (\S.*?) (f_[0-9a-f]+);$', re.M)


COUNT_LOOP = re.compile(r'for \((v\d+) = 0; \1 < \(int\)\(((?:[^()]|\((?:[^()]|\([^()]*\))*\))*)\); \1\+\+\)')


def unsigned_counts(code):
    """Loops counting from 0 to a value written as signed compares made
    unsigned, each alone and all together: the original tests the count
    with an unsigned compare (beq on entry where ours has ble,
    fn_009a5cec, fn_00423560, fn_00961828)."""
    ms = list(COUNT_LOOP.finditer(code))
    if not ms:
        return []

    def fix(m):
        return f'for ({m.group(1)} = 0; (u32)({m.group(1)}) < (u32)({m.group(2)}); {m.group(1)}++)'
    out = [COUNT_LOOP.sub(fix, code)]
    if len(ms) > 1:
        out += [code[:m.start()] + fix(m) + code[m.end():] for m in ms[:4]]
    return out


def wide_signs(code):
    """GCC's x != 0 sign trick (-abs(x) >> 31) done on the 64-bit register:
    the original extracts the bit with rldicl r,r,33,63 where ours has
    rlwinm (fn_00c7a760). All occurrences, then each alone."""
    marks = [m.start() for m in re.finditer(r'\(\(u32\)\(-__builtin_abs\(', code)]
    if not marks:
        return []

    def widen(text, starts):
        for s0 in sorted(starts, reverse=True):
            inner = s0 + len('((u32)')
            end = _balanced(text, inner)
            if end is None or not text.startswith(' >> 31)', end):
                continue
            text = text[:s0] + '((u64)' + text[inner:end] + ' >> 63)' + text[end + len(' >> 31)'):]
        return text
    out = [widen(code, marks)]
    if len(marks) > 1:
        out += [widen(code, [m]) for m in marks[:4]]
    return [v for v in dict.fromkeys(out) if v != code]


MULT = re.compile(r'\(char\*\)(a\d+) \+ \(int\)\(\(int\)\(([avt]\d+)\) \* (\d+)\)')
MULT_INT = re.compile(r'\(int\)\((a\d+)\) \+ \(int\)\(\(int\)\(([avt]\d+)\) \* (\d+)\)')


def multiplied_offsets(decls, code, address):
    """A parameter's address plus an index times a record size,
    (char*)a0 + (int)((int)(i) * 368), as the address of an element of a
    member array at offset 0, &a0->r_0[i]: GCC adds the base last, as the
    original does (fn_00152388, fn_0056e2b0, fn_002802a4). A void*
    parameter gets a struct of its own. (decls, code) or None."""
    m2 = MULT_INT.search(code)
    if MULT.search(code) is None and m2 is not None:
        # The base an int parameter: a pointer to a struct of its own.
        base = m2.group(1)
        header = code.split('\n', 1)[0]
        if not re.search(rf'\bint {base}\b', header):
            return None
        code = re.sub(rf'\bint {base}\b', f'void* {base}', header, count=1) + code[len(header):]
        code = MULT_INT.sub(lambda x: f'(int)((char*){x.group(1)} + (int)((int)({x.group(2)}) * {x.group(3)}))'
                            if x.group(1) == base else x.group(0), code)
    m = MULT.search(code)
    if not m:
        return None
    base, stride = m.group(1), int(m.group(3))
    if stride < 2 or any(x.group(1) == base and int(x.group(3)) != stride for x in MULT.finditer(code)):
        return None
    header = code.split('\n', 1)[0]
    if re.search(rf'\bvoid\* {base}\b', header):
        tag = f'unk_{address:08x}_{base}'
        if any(d.startswith(f'struct {tag} {{') for d in decls):
            return None
        new_header = re.sub(rf'\bvoid\* {base}\b', f'{tag}* {base}', header)
        code = new_header + code[len(header):]
        header = new_header
        decls = decls + [f'struct {tag} {{\n}};']
    tag = _base_tag(base, header, decls, code)
    if tag is None:
        return None
    struct = next((d for d in decls if d.startswith(f'struct {tag} {{')), None)
    if struct is None:
        return None
    offsets = [int(f.group(2)[2:], 16) for f in (STRUCT_LINE.match(l) for l in struct.split('\n')[1:-1])
               if f and not f.group(2).startswith('pad_')]
    first = min(offsets) if offsets else stride
    count = max(1, first // stride)
    if offsets and first < stride:
        return None
    text = MULT.sub(lambda x: f'(char*)(&{base}->r_0[{x.group(2)}])' if x.group(1) == base else x.group(0), code)
    made = _array_struct(decls, header, base, 0, count, stride, {}, text, address)
    if made is None:
        return None
    return made[0], made[1]


REC_HEAD = '(int)((int)((u32)('                      # inside any cast: (int)(, (void*)( (fn_0045c824)


def record_pointers(decls, code):
    """An address computed as a scaled count plus a base,
    (int)((int)((int)((u32)(X) << a) - (int)((u32)(X) << b)) + (int)(P)),
    written as the address of a record in an array of records of that size,
    (int)(&((rec_S*)(P))[X]): GCC then scales the count as the original
    does (fn_0046c0b4, fn_0043cd80: lwz r0; rlwinm r29,r0,6 where ours keeps
    the count in r29). (decls, code) or None."""
    out, i, strides = code, 0, set()
    # Named after the function: two functions of one file may use the same
    # size (a shared rec_56 was redefined and the file did not compile).
    fn = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0]).group(1)
    while True:
        k = out.find(REC_HEAD, i)
        if k < 0:
            break
        i = k + 1
        if k == 0 or out[k - 1] != '(':
            continue
        xs = k + len(REC_HEAD) - 1                       # the '(' of (X)
        xe = _balanced(out, xs)
        if xe is None:
            continue
        x = out[xs:xe]
        m = re.match(r' << (\d+)\) ([-+]) \(int\)\(\(u32\)', out[xe:])
        if not m:
            continue
        ys = xe + m.end()
        ye = _balanced(out, ys)
        if ye is None or out[ys:ye] != x:
            continue
        m2 = re.match(r' << (\d+)\)\) \+ \(int\)', out[ye:])
        if not m2:
            continue
        ps = ye + m2.end()
        pe = _balanced(out, ps)
        if pe is None or out[pe:pe + 1] != ')':
            continue
        a, b = int(m.group(1)), int(m2.group(1))
        stride = (1 << a) - (1 << b) if m.group(2) == '-' else (1 << a) + (1 << b)
        if stride <= 0:
            continue
        strides.add(stride)
        new = f'(int)(&((rec_{fn}_{stride}*){out[ps:pe]})[{x}])'
        out = out[:k] + new + out[pe:]                   # the enclosing cast and its ')' kept
    if out == code:
        return None
    return decls + [f'struct rec_{fn}_{s} {{ char d[{s}]; }};' for s in sorted(strides)
                    if not any(d.startswith(f'struct rec_{fn}_{s} ') for d in decls)], out


def defined_slots(decls):
    """The TOC slots of the globals these declarations define in the file
    (a static array placed after padding counts as a slot of its own: two
    in one file would move each other)."""
    return {m.group(2) for m in map(DEFINED.match, decls) if m} \
        | {m.group(1) for m in (re.match(r'^static char (g_pad_\w+)\[', d) for d in decls) if m}


def merge_slots(keep):
    """Functions of one file that define a global on the same TOC slot read
    one object: GCC reaches all of them from one section anchor, so separate
    copies would move each other's members. Returns keep with one merged
    object per such slot, or None when their fields disagree."""
    owners = defaultdict(list)                       # slot -> [(index, tag, var)]
    for i, (_, decls, _) in enumerate(keep):
        for m in map(DEFINED.match, decls):
            if m:
                owners[m.group(2)].append((i, m.group(1), m.group(3)))
    shared = {s: o for s, o in owners.items() if len(o) > 1}
    if not shared:
        return keep
    bodies = {}
    for _, decls, _ in keep:
        for d in decls:
            m = STRUCT_BODY.match(d)
            if m:
                bodies[m.group(1)] = m.group(2)
    keep = [(a, list(d), c) for a, d, c in keep]
    for slot, own in shared.items():
        fields = {}
        for _, tag, _ in own:
            for ty, name in FIELD_LINE.findall(bodies.get(tag, '')):
                off = int(name[2:], 16)
                if fields.setdefault(off, ty) != ty:
                    return None
        lines, pos = [], 0
        for off in sorted(fields):
            if off < pos:
                return None
            if off > pos:
                lines.append(f'    char pad_{pos:x}[{off - pos}];')
            lines.append(f'    {fields[off]} f_{off:x};')
            pos = off + SIZES.get(fields[off], 4)
        i0, tag0, var0 = own[0]
        refs = sorted(set(re.findall(r'\bunk_\w+', ''.join(fields.values()))) - {tag0})
        a, decls, code = keep[i0]
        decls = [('\n'.join(f'struct {r};' for r in refs) + '\n' if refs else '')
                 + f'struct {tag0} {{\n' + '\n'.join(lines) + '\n};'
                 if STRUCT_BODY.match(d) and STRUCT_BODY.match(d).group(1) == tag0 else d for d in decls]
        keep[i0] = (a, decls, code)
        for i, tag, var in own[1:]:
            a, decls, code = keep[i]
            decls = [d for d in decls if not (STRUCT_BODY.match(d) and STRUCT_BODY.match(d).group(1) == tag)
                     and not (DEFINED.match(d) and DEFINED.match(d).group(3) == var)]
            sub = lambda s: re.sub(rf'\b{var}\b', var0, re.sub(rf'\b{tag}\b', tag0, s))
            keep[i] = (a, [sub(d) for d in decls], sub(code))
    return keep


_W = {}


# WKC2_PERM_ONLY=hoist_args,float_zeros,builtin_calls: generate only these
# forms. For a machine without build/perm_tried.txt: the other forms were
# compiled in earlier runs (where that file is) and, while the lifter output
# is the same, fail again; recompiling them all takes hours on a few cores.
ONLY = {f for f in os.environ.get('WKC2_PERM_ONLY', '').split(',') if f}


def counted_records(code):
    """[(new declarations, code)]: a pointer stepped by a constant through a
    counted loop, v = (int)(B + C) before for (i = 0; i < N; i++) and
    v = (int)((char*)v + S) in the body, written as the address of element i
    of a member array of S-byte records, v = &((marr*)(B))->e[i] at the top
    of the body; a second form also returns that record type where the
    function returned void* (fn_00043548, fn_0040c3d4: bdz search loops,
    whose original keeps the element address in its own register)."""
    lines = code.split('\n')
    header = lines[0]
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', header)
    if not m0:
        return []
    address = m0.group(1)
    out = []
    for i, line in enumerate(lines):
        m = re.fullmatch(r'(\s*)for \((v\d+) = 0; \2 < .+; \2\+\+\) \{', line)
        if not m:
            continue
        ind, idx = m.group(1), m.group(2)
        end = next((j for j in range(i + 1, len(lines)) if lines[j] == ind + '}'), None)
        if end is None:
            continue
        for j in range(i - 1, max(0, i - 4), -1):
            mi = re.fullmatch(re.escape(ind) + r'(v\d+) = \(int\)\((.+)\);', lines[j])
            if not mi:
                continue
            var, base = mi.group(1), mi.group(2)
            if any(re.search(rf'\b{var}\b', lines[k]) for k in range(j + 1, i)):
                continue
            body = lines[i + 1:end]
            steps = [k for k, b in enumerate(body)
                     if re.fullmatch(rf'\s*{var} = \(int\)\(\(char\*\){var} \+ \d+\);', b)]
            sizes = {int(re.search(r'\+ (\d+)\);', body[k]).group(1)) for k in steps}
            if not steps or len(sizes) != 1:
                continue
            if any(re.search(rf'\b{var} = ', b) for k, b in enumerate(body) if k not in steps):
                continue
            if any(re.search(rf'\b{var}\b', l) for l in lines[end + 1:]) or re.search(rf'\b{idx}\b', base):
                continue
            size = sizes.pop()
            mb = re.fullmatch(r'(.+) \+ (\d+)', base)
            x, off = (mb.group(1), int(mb.group(2))) if mb and mb.group(1).count('(') == mb.group(1).count(')') else (base, 0)
            rec, marr = f'rec_{address}_{size}', f'marr_{address}_{off}_{size}'
            decls = [f'struct {rec} {{ char b[{size}]; }};',
                     f'struct {marr} {{ char pad[{off}]; {rec} e[1]; }};' if off else f'struct {marr} {{ {rec} e[1]; }};']
            new_body = [b for k, b in enumerate(body) if k not in steps]
            new = lines[:j] + lines[j + 1:i + 1] + [f'{ind}    {var} = &(({marr}*)({x}))->e[{idx}];'] + new_body + lines[end:]
            text = '\n'.join(new)
            text = re.sub(rf'^(\s+)int {var};$', rf'\1{rec}* {var};', text, count=1, flags=re.M)
            out.append((decls, text))
            if header.startswith('void* ') and re.search(rf'return \(void\*\)\({var}\);', text):
                t2 = text.replace('void* ', f'{rec}* ', 1).replace('return (void*)(', f'return ({rec}*)(')
                out.append((decls, t2))
            break
    return out


def bf_narrow(code):
    """[(new declarations, code)]: 64-bit bit field stores of at most 32 bits
    (((BF64<P, W>*)&f)->b = x) through a struct whose field is unsigned int
    in a long long container. With an unsigned long long field GCC computes
    the stored value in 64 bits (rldicl 33,63 for a sign bit, extsw for a
    comparison), the original in 32 (rlwinm 1,31,31; fn_00344fd0)."""
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    if not m0 or 'BF64<' not in code:
        return []
    address = m0.group(1)
    decls, new = [], code
    for p, w in dict.fromkeys(re.findall(r'\bBF64<(\d+), (\d+)>', code)):
        p, w = int(p), int(w)
        if w > 32:
            continue
        name = f'bfn_{address}_{p}_{w}'
        q = 64 - p - w
        fields = ([f'unsigned long long p : {p};'] if p else []) + [f'unsigned int b : {w};'] \
            + ([f'unsigned long long q : {q};'] if q else [])
        decls.append(f'struct {name} {{ {" ".join(fields)} }};')
        new = new.replace(f'BF64<{p}, {w}>', name)
    return [(decls, new)] if decls else []


def bool_bits(code):
    """[(new declarations, code)]: one bit read from a word or doubleword in
    memory, ((u32)(X) >> N) & 0x1, as a bool bit-field of a struct at X. GCC
    folds a shift that is only tested into a mask of the word (rlwinm; cmpwi);
    a bool member keeps the extraction (lwz; rldicl rA,rS,64-N,63; cmpwi, and
    for the top bit of a doubleword rldicl 1,63; cmpdi cr0), as the game's
    flags do (fn_00108228, fn_003c82b4)."""
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    if not m0:
        return []
    decls, out, i, last = {}, [], 0, 0
    for m in re.finditer(r' >> (\d+)\)(?: & 0x1\))?', code):
        n, one = int(m.group(1)), m.group(0).endswith('0x1)')
        if not one and n != 63:
            continue
        # the operand's opening parenthesis: ((u32)(X) >> N) or (X >> N)
        depth, j = 0, m.start() - 1
        while j >= last:
            if code[j] == ')':
                depth += 1
            elif code[j] == '(':
                if depth == 0:
                    break
                depth -= 1
            j -= 1
        if j < last or code[j] != '(' or (one and code[j - 1:j] != '('):
            continue
        x, bits = code[j + 1:m.start()], 64
        c = re.fullmatch(r'\(u32\)\((.*)\)', x)
        if c:
            x, bits = c.group(1), 32
        if n >= bits or not re.search(r'->|\bFIELD\(|^\*', x) or x.startswith('(') and not x.startswith('(&'):
            continue
        if bits == 64 and not x.startswith('FIELD(') and not re.fullmatch(r'[\w>.()&-]+', x):
            continue
        word, name = ('u32', 'u64')[bits == 64], f'bb_{m0.group(1)}_{bits}_{n}'
        fields = ([f'{word} p : {bits - 1 - n};'] if n < bits - 1 else []) + ['bool b : 1;'] \
            + ([f'{word} q : {n};'] if n else [])
        decls[name] = f'struct {name} {{ {" ".join(fields)} }};'
        start = j - 1 if one else j
        out.append(code[last:start] + f'((({name}*)&({x}))->b)')
        last = m.end()
    if not out:
        return []
    return [(list(decls.values()), ''.join(out) + code[last:])]


def pointer_compares(code):
    """[code]: equality tests of a void* variable against an int-cast value,
    (int)(v3) != (int)(X), written as pointer tests, v3 != (void*)(X):
    GCC then orders the compare's operands as the original (cmpw r31,r30
    in a loop over a table of function pointers, fn_00b82594). All at once,
    then loop conditions only."""
    ptrs = set(re.findall(r'^    void\* (v\d+);$', code, re.M))
    if not ptrs:
        return []
    pat = re.compile(r'\(int\)\((v\d+)\) ([!=]=) \(int\)\(')
    def sub(text, only_loops):
        out, pos = [], 0
        for m in pat.finditer(text):
            if m.group(1) not in ptrs:
                continue
            line_start = text.rfind('\n', 0, m.start()) + 1
            line = text[line_start:text.find('\n', m.start())]
            if only_loops and not re.match(r'\s*(\} )?while \(|\s*for \(', line):
                continue
            # the right operand: balanced parentheses from the cast's (
            i, depth = m.end() - 1, 0
            while i < len(text):
                if text[i] == '(':
                    depth += 1
                elif text[i] == ')':
                    depth -= 1
                    if depth == 0:
                        break
                i += 1
            out.append(text[pos:m.start()] + f'{m.group(1)} {m.group(2)} (void*)' + text[m.end() - 1:i + 1])
            pos = i + 1
        out.append(text[pos:])
        return ''.join(out)
    res = [sub(code, False), sub(code, True)]
    return [v for v in dict.fromkeys(res) if v != code]


def char_params(code):
    """[code]: an int parameter used as the base of field accesses
    (FIELD(T, (int)(a0) + K, D)) declared char* and added to directly,
    a0 + K: the original adds the offset to the pointer as it came, where
    an int base is zero-extended first (clrldi, fn_00714868). Each such
    parameter alone, then all; with the bases in FIELD only and everywhere."""
    first, body = code.split('\n', 1)
    m = re.match(r'^(.*?\bfn_[0-9a-f]{8}\()(.*?)(\)(?: throw\(\))? \{)$', first)
    if not m or not m.group(2) or m.group(2) == 'void':
        return []
    params = [s.strip() for s in m.group(2).split(',')]
    cands = [p.split()[1] for p in params if re.fullmatch(r'int a\d+', p)
             and re.search(rf'FIELD\(\w+\*?, \(int\)\({p.split()[1]}\) \+ ', body)]
    if not cands:
        return []
    out = []
    for chosen in [[c] for c in cands] + ([cands] if len(cands) > 1 else []):
        for everywhere in (False, True):
            new_params = [f'char* {p.split()[1]}' if p.split()[1] in chosen else p for p in params]
            b = body
            for a in chosen:
                if everywhere:
                    b = re.sub(rf'\(int\)\({a}\) \+ ', f'{a} + ', b)
                else:
                    b = re.sub(rf'(FIELD\(\w+\*?, )\(int\)\({a}\) \+ ', rf'\1{a} + ', b)
            out.append(m.group(1) + ', '.join(new_params) + m.group(3) + '\n' + b)
    return [v for v in dict.fromkeys(out) if v != code]


def narrowed_returns(code, callees):
    """[(code, callees)]: wide_returns with the function itself kept int: a
    call result it returns comes from a callee declared long long and is
    cast back, return (int)(t0). GCC then sign-extends it after the call
    (extsw) instead of tail-calling, as the original does (fn_00ae1970)."""
    first = code.split('\n', 1)[0]
    m = re.match(r'^(int|u32) (fn_[0-9a-f]{8}\(.*)$', first)
    if not m:
        return []
    out = []
    for wcode, wcallees in wide_returns(code, callees):
        wfirst, wbody = wcode.split('\n', 1)
        wbody = re.sub(r'^( +)return \((.*)\);$', rf'\1return ({m.group(1)})(\2);', wbody, flags=re.M)
        out.append((first + '\n' + wbody, wcallees))
    return out


_SPLIT_TYPES = {1: 'u8', 2: 'u16', 4: 'u32', 8: 'u64'}


def split_locals(decls, code):
    """[(decls, code)]: the local block l (a struct of the slots read or
    written, or raw bytes) as separate variables, one for each offset whose
    address is taken or that is accessed ((char*)&l + K, l.f_K), each as
    large as the gap to the next: the original declares them apart, and
    GCC's addresses and stack layout differ from a struct's (fn_0004db50:
    short l0, l1; f(&l0, &l1)). Declared in offset order and reversed."""
    first, body = code.split('\n', 1)
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', first)
    if not m0:
        return []
    tag = f'unk_{m0.group(1)}_l'
    fields, total = {}, None
    md = re.search(r'^    (?:' + tag + r' l;|char l\[(\d+)\] __attribute__\(\(aligned\(8\)\)\);)$', body, re.M)
    if not md:
        return []
    sdecl = next((d for d in decls if d.startswith(f'struct {tag} {{')), None)
    if md.group(1):
        total = int(md.group(1))
    elif sdecl:
        pos = 0
        for line in sdecl.split('\n')[1:-1]:
            mf = re.fullmatch(r'    (.+?) (\w+)(?:\[(\d+)\])?;', line)
            if not mf:
                return []
            ty, name, n = mf.group(1), mf.group(2), int(mf.group(3) or 1)
            size = 4 if ty.endswith('*') else SIZES.get(ty, 1 if ty == 'char' else None)
            if size is None:
                return []
            if name.startswith('f_'):
                fields[int(name[2:], 16)] = ty
            pos += size * n
        total = pos
    else:
        return []
    offs = set()
    text = body
    if re.search(r'\bl\[', text):
        return []
    for k in re.findall(r'\(\(char\*\)&l \+ (\d+)\)', text):
        offs.add(int(k))
    if '(&l)' in text:
        offs.add(0)
    for k in re.findall(r'\bl\.f_([0-9a-f]+)\b', text):
        offs.add(int(k, 16))
    if not offs:
        return []
    order = sorted(offs)
    results = []
    lasts = [total - order[-1]] if total > order[-1] else \
        list(dict.fromkeys(([order[-1] - order[-2]] if len(order) > 1 else []) + [4]))
    for last in lasts:
        results += _split_with(first, body, decls, tag, md, fields, order, order[-1] + last)
    return results


def _split_with(first, text, decls, tag, md, fields, order, end):
    names, out_decl = {}, []
    for i, k in enumerate(order):
        gap = (order[i + 1] if i + 1 < len(order) else end) - k
        ty = fields.get(k)
        if ty is not None and (4 if ty.endswith('*') else SIZES.get(ty)) == gap:
            out_decl.append((k, f'{ty} l{k};', f'l{k}', True))
        elif ty is None and gap in _SPLIT_TYPES:
            out_decl.append((k, f'{_SPLIT_TYPES[gap]} l{k};', f'l{k}', True))
        else:
            if gap <= 0:
                return []
            el = 'u32' if gap % 4 == 0 and k % 4 == 0 else ('u16' if gap % 2 == 0 and k % 2 == 0 else 'u8')
            n = gap // SIZES[el]
            out_decl.append((k, f'{el} l{k}[{n}];', f'l{k}', False))
    new = text
    for k, decl, name, scalar in out_decl:
        addr = f'(&{name})' if scalar else f'({name})'
        new = new.replace(f'((char*)&l + {k})', addr)
        if k == 0:
            new = new.replace('(&l)', addr)
        if scalar:
            new = re.sub(rf'\bl\.f_{k:x}\b', name, new)
        elif re.search(rf'\bl\.f_{k:x}\b', new):
            ty = fields.get(k, 'u32')
            new = re.sub(rf'\bl\.f_{k:x}\b', f'(*({ty}*)({name}))', new)
    if re.search(r'(?<![\w.])l\b(?!\d)', new.replace(md.group(0), '')):
        return []                                        # l used some other way
    out = []
    for decl_order in (out_decl, out_decl[::-1]):
        lines = '\n'.join(f'    {d}' for _, d, _, _ in decl_order)
        v = first + '\n' + new.replace(md.group(0), lines, 1)
        nd = [d for d in decls if not d.startswith(f'struct {tag} {{') and d != f'struct {tag};']
        out.append((nd, v))
    return out


def varargs(decls, code):
    """[(decls, code)]: a function that stores the address of the caller's
    parameter area in its first local (l.f_0 = (char*)&l + K) as a varargs
    function: the lifter's l is the va_list, set by va_start from the last
    named parameter (GCC stores r(n+1)..r10 above the frame, fn_00aca940:
    int f(int a0, int a1, ...) { va_list ap; va_start(ap, a1); return
    vf(a0, a1, ap); })."""
    first, body = code.split('\n', 1)
    m = re.match(r'^(.*?\bfn_([0-9a-f]{8})\()(.*?)(\)(?: throw\(\))? \{)$', first)
    if not m or not m.group(3) or m.group(3) == 'void':
        return []
    tag = f'unk_{m.group(2)}_l'
    ms = re.search(r'^    l\.f_0 = \(void\*\)\(\(\(char\*\)&l \+ (\d+)\)\);$', body, re.M)
    if not ms:
        return []
    k = ms.group(1)
    new = body.replace(ms.group(0), '', 1)
    new = new.replace(f'((char*)&l + {k})', 'ap')
    new = re.sub(r'\(\(void\*\)\(ap\)\)', '(ap)', new)
    ldecl = r'^    (?:' + tag + r' l;|char l\[\d+\] __attribute__\(\(aligned\(8\)\)\);)$'
    keep = bool(re.search(r'(?<![\w.])l\b(?!\d)', re.sub(ldecl, '', new, flags=re.M)))
    params = [p.strip() for p in m.group(3).split(',')]
    last = params[-1].split()[-1]
    new = re.sub(ldecl, lambda d: (d.group(0) + '\n' if keep else '') +
                 f'    __builtin_va_list ap;\n    __builtin_va_start(ap, {last});', new, count=1, flags=re.M)
    new = re.sub(r'\n\n+', '\n', new)
    head = m.group(1) + m.group(3) + ', ...' + m.group(4)
    nd = decls if keep else [d for d in decls if not d.startswith(f'struct {tag} {{') and d != f'struct {tag};']
    return [(nd, head + '\n' + new)]


PF_TEST = re.compile(r'\((?:int|u32)\)\(((a\d+|v\d+)->(f_[0-9a-f]+))\) ([!=]=) \((?:int|u32)\)\(0\)')


def _u32_return(code):
    """void* fn(...) returning (void*)(x) as u32 fn(...) returning (u32)(x)."""
    first, rest = code.split('\n', 1)
    if not first.startswith('void* fn_'):
        return None
    return 'u32 ' + first[len('void* '):] + '\n' + rest.replace('return (void*)(', 'return (u32)(')


def pointer_fields(decls, code):
    """[(decls, code)]: u32 members only tested against zero declared char*,
    tests written `p->f != 0`: GCC predicts a pointer non-null (the null
    path is laid out last, fn_00453a68), an integer test is not predicted.
    Each member alone and all at once, each also with a void* return
    declared u32."""
    types = dict((v, t) for t, v in re.findall(r'\b(unk_\w+)\* (a\d+|v\d+)\b', code))
    found = []
    for m in PF_TEST.finditer(code):
        var, field = m.group(2), m.group(3)
        tag = types.get(var)
        if not tag or (tag, field) in found:
            continue
        if any(d.startswith(f'struct {tag} {{') and f'\n    u32 {field};' in d for d in decls):
            found.append((tag, field))
    if not found:
        return []
    sets = [found] + ([[f] for f in found][:4] if len(found) > 1 else [])
    out = []
    for fs in sets:
        nd = []
        for d in decls:
            for tag, field in fs:
                if d.startswith(f'struct {tag} {{'):
                    d = d.replace(f'\n    u32 {field};', f'\n    char* {field};')
            nd.append(d)
        vars_of = {}
        for v, t in types.items():
            vars_of.setdefault(t, []).append(v)
        c = code
        for tag, field in fs:
            for var in vars_of.get(tag, []):
                acc = f'{var}->{field}'
                c = re.sub(r'\((?:int|u32)\)\(' + re.escape(acc) + r'\) ([!=]=) \((?:int|u32)\)\(0\)',
                           lambda m: f'{acc} {m.group(1)} 0', c)
                c = re.sub(re.escape(acc) + r' = \((?:u32|int|void\*)\)\(', f'{acc} = (char*)(', c)
        out.append((nd, c))
        r = _u32_return(c)
        if r:
            out.append((nd, r))
        out += [(nd, x) for x in return_types(c)]
    return out


MH_SIZES = {'u8': 1, 's8': 1, 'char': 1, 'bool': 1, 'u16': 2, 's16': 2, 'short': 2, 'u32': 4, 'int': 4, 's32': 4,
            'float': 4, 'void*': 4, 'u64': 8, 's64': 8, 'long long': 8, 'double': 8}
MH_INDEXED = re.compile(r'^    \(\(([\w ]+\**)\*\)\(&(a\d+|v\d+)->(f_[0-9a-f]+)\)\)\[(\d+)\] = (.*);$')
MH_FIELD = re.compile(r'^    FIELD\(([\w ]+\**), \(&(a\d+|v\d+)->(f_[0-9a-f]+)\), (\d+)\) = (.*);$')
MH_PLAIN = re.compile(r'^    (a\d+|v\d+)->(f_[0-9a-f]+) = \(([\w ]+\**)\)\((.*)\);$')
MH_CONST = re.compile(r'^[\s\d()+\-x*a-fA-Fu]*$|^[\s()\w*+-]*$')


def _mh_store(line):
    """(var, field, type, offset, rhs) of a store into a member or through
    its address, or None."""
    m = MH_INDEXED.match(line)
    if m:
        ty, var, field, k, rhs = m.groups()
        if ty not in MH_SIZES:
            return None
        return var, field, ty, int(k) * MH_SIZES[ty], rhs
    m = MH_FIELD.match(line)
    if m:
        ty, var, field, off, rhs = m.groups()
        return var, field, ty, int(off), rhs
    m = MH_PLAIN.match(line)
    if m:
        var, field, ty, rhs = m.groups()
        return var, field, ty, 0, f'({ty})({rhs})'
    return None


def _mh_constant(rhs):
    """Whether rhs names no variable (only casts and numbers)."""
    return not re.search(r'\b(?:a|v|t|l)\d*\b|->|\bg_|\bfn_|&', rhs)


def member_helpers(code, ordered=False):
    """[code]: runs of stores into one member's bytes (((u32*)(&a0->f_24))[2]
    and the like, constants only) as a static inline helper taking the
    member's address: the helper's parameter is a pointer of its own, so
    the first store becomes a store with update (stwu r9,36(r29) after
    copying a0, fn_000981e8: an inlined constructor of a sub-object). Each
    run alone, then all."""
    lines = code.split('\n')
    head_m = re.match(r'^\S.*? (fn_[0-9a-f]{8})\(', lines[0])
    if not head_m:
        return []
    name = head_m.group(1)
    runs = []
    i = 1
    while i < len(lines):
        s = _mh_store(lines[i])
        if not s or not _mh_constant(s[4]):
            i += 1
            continue
        j = i + 1
        indexed = MH_INDEXED.match(lines[i]) or MH_FIELD.match(lines[i])
        while j < len(lines):
            t = _mh_store(lines[j])
            if not t or t[:2] != s[:2] or not _mh_constant(t[4]):
                break
            indexed = indexed or MH_INDEXED.match(lines[j]) or MH_FIELD.match(lines[j])
            j += 1
        if j - i >= 2 and indexed:
            runs.append((i, j))
        i = j
    if not runs:
        return []

    def make(chosen):
        out, helpers = list(lines), []
        for n, (i, j) in reversed(list(enumerate(runs))):
            if n not in chosen:
                continue
            hname = f'mh_{name[3:]}_{n}'
            var, field = _mh_store(lines[i])[:2]
            body = []
            run = lines[i:j]
            if ordered:                                  # member order (member_ctors)
                run = sorted(run, key=lambda l: _mh_store(l)[3])
            for line in run:
                _, _, ty, off, rhs = _mh_store(line)
                body.append(f'    FIELD({ty}, p, {off}) = {rhs};')
            helpers.append(f'static inline void {hname}(char* p) {{\n' + '\n'.join(body) + '\n}')
            out[i:j] = [f'    {hname}((char*)&{var}->{field});']
        return '\n'.join(reversed(helpers)) + '\n' + '\n'.join(out)
    res = [make({n}) for n in range(len(runs))][:5]
    if len(runs) > 1:
        res.append(make(set(range(len(runs)))))
    return res


HK_SIZE = {'u32': 4, 'int': 4, 'void*': 4, 'float': 4, 'u16': 2, 'short': 2, 'u64': 8, 'double': 8, 'vec': 16, 'u8': 1}


def _hk_array(size, cap):
    """(pointer text, data text) of the hkArray whose m_size and
    m_capacityAndFlags the lifter wrote as size and cap, or None."""
    m = re.fullmatch(r'\(\(u32\*\)(.+)\)\[1\]', size)
    if m and cap == f'((u32*){m.group(1)})[2]':
        return m.group(1), f'((u32*){m.group(1)})[0]'
    m = re.fullmatch(r'FIELD\(u32, (.+), (\d+)\)', size)
    if m and int(m.group(2)) >= 4 and cap == f'FIELD(u32, {m.group(1)}, {int(m.group(2)) + 4})':
        off = int(m.group(2)) - 4
        return (f'((char*)({m.group(1)}) + {off})' if off else f'({m.group(1)})'), f'FIELD(u32, {m.group(1)}, {off})'
    m = re.fullmatch(r'(\w+)->f_([0-9a-f]+)', size)
    if m and int(m.group(2), 16) >= 4 and cap == f'{m.group(1)}->f_{int(m.group(2), 16) + 4:x}':
        off = int(m.group(2), 16) - 4
        return (f'((char*)({m.group(1)}) + {off})' if off else f'({m.group(1)})'), \
            f'FIELD(u32, {m.group(1)}, {off})|{m.group(1)}->f_{off:x}'
    return None


def hk_pushes(code):
    """[(extra decls, code)]: Havok's hkArray<T>::pushBack inlined, which
    the lifter writes as two copies of the rest of the block, one after the
    capacity test and one after the _reserveMore call (with the call's
    leftover r3 as a result):
        if (A[1] != (A[2] & 0x3fffffff)) { A.data[A[1]] = v; A[1]++; rest }
        t = fn_R(A, sizeof(T)); A.data[A[1]] = v; A[1]++; rest'
    becomes `((hkarr_k*)(A))->pushBack(v); rest` with the method on a small
    hkArray struct (fn_00e6d640: `if (a1) { a1->addReference();
    m_array.pushBack(a1); }`). The array's members as the lifter writes
    them: ((u32*)A)[1], FIELD(u32, B, N), p->f_N. The pushes one by one,
    the first k together; the caller also tries the function void."""
    head = re.compile(r'^(\s+)if \(\(int\)\((.+)\) != \(int\)\(\(u32\)\((.+)\) & 0x3fffffff\)\) \{$')
    def one(lines, k):
        for i, l in enumerate(lines):
            m = head.match(l)
            if not m:
                continue
            ind, size, cap = m.groups()
            arr = _hk_array(size, cap)
            if arr is None:
                continue
            ptr, datas = arr
            j = next((x for x in range(i + 1, len(lines)) if lines[x] == ind + '}'), None)
            if j is None or j + 1 >= len(lines):
                continue
            c = None
            for x in (j + 1, j + 2):
                if x < len(lines):
                    c = re.fullmatch(rf'{ind}(?:t\d+ = )?(fn_[0-9a-f]{{8}}(?:_\d+)?)\(\(void\*\)\((.+)\), \(int\)\((\d+)\)\);', lines[x])
                    if c:
                        break
            if not c:
                continue
            sz = int(c.group(3))
            body = lines[i + 1:j]
            datas_ = datas.split('|')
            def mentions(t, names):
                return any(n in t for n in names)
            # Temporaries computed from the array's members, the element
            # store and the size increment: the push, in whatever order the
            # scheduler left them; the other statements are the rest.
            temps, drop = [], set()
            for x, b in enumerate(body):
                t = re.fullmatch(rf'{ind}    (v\d+) = (.*);', b)
                if t and mentions(t.group(2), [size] + datas_ + temps):
                    temps.append(t.group(1))
                    drop.add(x)
            st = [(x, re.fullmatch(rf'{ind}    FIELD\(([\w ]+\*?), (.+), 0\) = (.*);', b)) for x, b in enumerate(body)]
            st = [(x, m_) for x, m_ in st if m_ and mentions(m_.group(2), [size] + temps)]
            inc = [x for x, b in enumerate(body) if b == f'{ind}    {size} = (u32)({size} + 1);'
                   or any(b == f'{ind}    {size} = (u32)({t});' for t in temps)]
            if len(st) != 1 or len(inc) != 1:
                continue
            x, sm = st[0]
            ty, rhs = sm.group(1), sm.group(3)
            cm = re.fullmatch(rf'\({re.escape(ty)}\)\((.*)\)', rhs)
            val = cm.group(1) if cm else rhs
            if HK_SIZE.get(ty) != sz or mentions(val, [size] + temps):
                continue
            drop |= {x, inc[0]}
            keep = [b for y, b in enumerate(body) if y not in drop]
            if any(re.search(rf'\b{t}\b', b) for t in temps for b in keep):
                continue
            first = min(drop)
            rest = [b[4:] for b in keep]
            pre = [b[4:] for y, b in enumerate(body) if y not in drop and y < first]
            rest = rest[len(pre):]
            end = next((z for z in range(j + 1, len(lines)) if len(lines[z]) - len(lines[z].lstrip()) < len(ind)), len(lines))
            tag = f'hkarr_{fname}_{k}'                     # one per function: a src/perm file holds several
            decl = (f'struct {tag} {{\n    {ty}* m_data;\n    int m_size;\n    int m_capacityAndFlags;\n'
                    f'    void pushBack({ty} e) {{\n        if (m_size == (m_capacityAndFlags & 0x3fffffff))\n'
                    f'            {c.group(1)}((void*)this, {sz});\n        m_data[m_size++] = e;\n    }}\n}};')
            new = lines[:i] + pre + [f'{ind}(({tag}*){ptr})->pushBack(({ty})({val}));'] + rest + lines[end:]
            return decl, new
        return None
    fm = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n')[0])
    fname = fm.group(1) if fm else 'x'
    out, cur, extra, k = [], code.split('\n'), [], 0
    while k < 8:
        r = one(cur, k)
        if r is None:
            break
        extra.append(r[0])
        cur = r[1]
        k += 1
        out.append((list(extra), '\n'.join(cur)))
    return out[-1:] + out[:-1] if out else []


def member_ctors(decls, code):
    """[(decls, code)]: member_helpers with each helper's stores in member
    order (the inlined constructor of a sub-object sets its words in
    declaration order; sched1 shuffles them, and the lift copies the
    shuffled order), the other stores also in member order and with two
    neighbouring ones exchanged, and the u8 members set only to 0/1
    declared bool. Constructors only (fn_00626a60: stwu r0,132(r9) for
    the helper, then f_74, f_24, f_9c)."""
    if not re.search(r'^    a0->f_[0-9a-f]+ = \(void\*\)\(g_[0-9a-f]{8}_\d+\);$', code, re.M):
        return []                                        # constructors only
    out = []
    for v in member_helpers(code, ordered=True):
        bases = list(dict.fromkeys([v] + sorted_stores(v)))
        bases += [x for b in list(bases) for x in adjacent_swaps(b)]
        sets = [decls] + bool_sets(decls, v)[:1]
        for x in dict.fromkeys(bases + reorders(v)[:8]):
            lines = x.split('\n')
            k = next(i for i, l in enumerate(lines) if re.match(r'^\S.*? fn_[0-9a-f]{8}\(', l))
            head, fn = '\n'.join(lines[:k]), '\n'.join(lines[k:])
            for d in sets:
                # the vtable members may_alias (ctor_chain's types, no
                # alternation), so no store moves above the vtable's
                out += [(cd, head + '\n' + cc) for cd, cc in ctor_chain(d, fn, routes=[(0, 0)])]
    return out[:200]



ROT_CLEAR = re.compile(r'^(\s+)((?:\(&\w+\)|\w+)->f_[0-9a-f]+) = \(u32\)\(\(\(\(u32\)\(\(\(\(u32\)\((.+?)\) << (\d+)\) \| \(\(u32\)\(\3\) >> (\d+)\)\) & (0x[0-9a-f]+)\) << (\d+)\) \| \(\(u32\)\(\(\(\(u32\)\(\3\) << \4\) \| \(\(u32\)\(\3\) >> \5\)\) & \6\) >> \4\)\) & 0xffffffff\);$')


def bitfield_clears(decls, code):
    """(decls, code) or None: the lift's rotate-mask-rotate of a member
    (x = rotr(rotl(x, k) & M, k), M clearing the top w bits) written as a
    bit field of width w at bit k set to 0, which GCC compiles to the same
    rlwinm/rotlwi pair. As a bit field the store also conflicts with the
    stores after it, so a sub-object's stwu/sthu stays after it
    (fn_00636bb4: `((wkc2_bf_00636bb4_1_1*)&a0->f_24)->b = 0;` with
    member_ctors)."""
    lines = code.split('\n')
    head = re.search(r'\bfn_([0-9a-f]{8})\(', code)
    tag = f'wkc2_bf_{head.group(1)}' if head else 'wkc2_bf'        # one per function: files merge
    kinds, changed = set(), False
    for i, l in enumerate(lines):
        m = ROT_CLEAR.match(l)
        if not m or m.group(2) != m.group(3) or int(m.group(4)) + int(m.group(5)) != 32 \
                or int(m.group(7)) != int(m.group(5)):
            continue
        k, mask = int(m.group(4)), int(m.group(6), 16)
        w = 32 - mask.bit_length()
        if mask != (1 << (32 - w)) - 1 or not 0 < w < 32 or k + w > 32:
            continue
        kinds.add((k, w))
        lines[i] = f'{m.group(1)}(({tag}_{k}_{w}*)&{m.group(2)})->b = 0;'
        changed = True
    if not changed:
        return None
    extra = []
    for k, w in sorted(kinds):
        fields = ([f'u32 a : {k};'] if k else []) + [f'u32 b : {w};'] + ([f'u32 c : {32 - k - w};'] if k + w < 32 else [])
        extra.append(f'struct {tag}_{k}_{w} {{ {" ".join(fields)} }};')
    return extra + decls, '\n'.join(lines)


BF_INSERT = re.compile(r'^(\s+)(.+?) = \(u32\)\((.+) \| \(u32\)\(\(\(u32\)\((.+)\) << (\d+)\) & (0x[0-9a-f]+)\)\);$')


def local_vtables(decls, code, calls):
    """[(decls, code, calls)]: a local object whose vtable is stored first
    and a base's stored again as the last statement (the base destructor's
    store, the derived one's dropped as dead) as a class with an inline
    virtual destructor, its other fields assigned as before; the callees
    declared throw(), so no landing pad runs the destructor (fn_00dae9a0:
    `L l; l.f_4 = ...; f(..., &l);`, the Havok-range functions that pass a
    hkp collector to a query)."""
    addr = re.search(r' fn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    if not addr or '_g;' in code or any(local for _, _, local in calls.values()):
        return []
    tag = f'unk_{addr.group(1)}_l'
    decl = next((d for d in decls if d.startswith(f'struct {tag} {{\n    void* f_0;\n')), None)
    lines = code.split('\n')
    if not decl or f'    {tag} l;' not in lines:
        return []
    first = [i for i, l in enumerate(lines) if re.fullmatch(r'    l\.f_0 = \(void\*\)\((g_\w+|\(&g_\w+\))\);', l)]
    last = [i for i, l in enumerate(lines) if re.fullmatch(r'    \(&l\)->f_0 = \(void\*\)\((g_\w+|\(&g_\w+\))\);', l)]
    if len(first) != 1 or len(last) != 1 or first[0] > last[0] or lines[first[0]][11:] == lines[last[0]][15:]:
        return []
    rest = lines[last[0] + 1:]
    if not all(l == '}' or l.startswith('    return ') for l in rest):
        return []
    body = '\n'.join(l for i, l in enumerate(lines) if i not in (first[0], last[0]))
    if 'l.f_0' in body or '(&l)->f_0' in body:
        return []
    name = f'lv_{addr.group(1)}'
    fields = decl.split('\n')[2:-1]                  # without the closing };
    body = body.replace(f'    {tag} l;', f'    {name} l;', 1)
    c2 = {k: (r, t, EXTERN_NOTHROW) for k, (r, t, _) in calls.items()}
    out = []
    # The first k fields in the base, their constant stores in its inline
    # constructor (fn_00dae944: `f_4 = 0` there, the store then scheduled
    # as the original's).
    cuts = [k for k in range(len(fields)) if k == 0 or not fields[k].strip().startswith('char pad_')]
    for k in cuts[:4]:
        base, own, b = fields[:k], fields[k:], body
        while base and base[-1].strip().startswith('char pad_'):
            base = base[:-1]                        # tail padding instead: a pad array there moves the stores
        sets = []
        for f in base:
            fm = re.search(r'\b(f_[0-9a-f]+);$', f)
            st = fm and re.search(rf'^    l\.{fm.group(1)} = (\([\w ]+\)\((-?[\d.e+x]+f?)\)|-?[\d.e+]+f?);\n', b, re.M)
            if st:
                sets.append(f'{fm.group(1)} = {st.group(1)};')
                b = b.replace(st.group(0), '', 1)
        ctor = f' {name}_b() {{ {" ".join(sets)} }}' if sets else ''
        if k and not sets:
            continue
        # lv_k: an undefined key function, so the vtables stay extern and
        # the inline destructors are not emitted here.
        d2 = list(decls) + [f'struct {name}_b {{\n    virtual ~{name}_b() {{}}\n    virtual void lv_k();\n' + ''.join(x + '\n' for x in base) + (f'   {ctor}\n' if ctor else '') + '};',
                            f'struct {name} : {name}_b {{\n    virtual void lv_k();\n' + '\n'.join(own) + '\n};']
        out.append((d2, b, c2))
    return out


BF_CONST = re.compile(r'^(\s+)(.+?) = \(u32\)\(\(u32\)\((.+)\) ([|&]) (0x[0-9a-f]+)\);$')


def bitfield_inserts(decls, code):
    """[(decls, code)]: the lift's insert of a value into bits of a word
    (x = clear(x) | ((v << S) & M), M contiguous from bit S) written as a
    bit field store, ((bf*)&x)->b = v (fn_0013cd14: one bit at 9 from a
    u8 member; GCC's own rlwinm/rotlwi expansion of the store). Each
    insert alone and all of them."""
    lines = code.split('\n')
    head = re.search(r'\bfn_([0-9a-f]{8})\(', code)
    tag = f'wkc2_bfi_{head.group(1)}' if head else 'wkc2_bfi'
    spots = []
    for i, l in enumerate(lines):
        m = BF_INSERT.match(l)
        if not m:
            continue
        lhs, clear, v, sh, mask = m.group(2), m.group(3), m.group(4), int(m.group(5)), int(m.group(6), 16)
        if lhs not in clear or v.count('(') != v.count(')') or mask & ((1 << sh) - 1) or not mask:
            continue
        w = (mask >> sh).bit_length()
        if mask >> sh != (1 << w) - 1 or sh + w > 32 or w == 32:
            continue
        k = 32 - sh - w
        spots.append((i, f'{m.group(1)}(({tag}_{k}_{w}*)&({lhs}))->b = {v};', (k, w)))
    # Constant bits set or cleared: x | M as the field of M set to all
    # ones, x & ~M as it set to 0 (fn_005ac690: the or through a bit field
    # gives lwz where the lift's gives lwzu).
    for i, l in enumerate(lines):
        m = BF_CONST.match(l)
        if not m or m.group(3) != m.group(2):
            continue
        c = int(m.group(5), 16)
        mask = c if m.group(4) == '|' else ~c & 0xffffffff
        if not mask or mask == 0xffffffff:
            continue
        sh = (mask & -mask).bit_length() - 1
        w = (mask >> sh).bit_length()
        if mask >> sh != (1 << w) - 1:
            continue
        k = 32 - sh - w
        val = (1 << w) - 1 if m.group(4) == '|' else 0
        spots.append((i, f'{m.group(1)}(({tag}_{k}_{w}*)&({m.group(2)}))->b = {val};', (k, w)))
    spots.sort()
    if not spots:
        return []
    def make(chosen):
        new = list(lines)
        for i, text, _ in chosen:
            new[i] = text
        extra = []
        for k, w in sorted({kw for _, _, kw in chosen}):
            fields = ([f'u32 a : {k};'] if k else []) + [f'u32 b : {w};'] + ([f'u32 c : {32 - k - w};'] if k + w < 32 else [])
            extra.append(f'struct {tag}_{k}_{w} {{ {" ".join(fields)} }};')
        return extra + list(decls), '\n'.join(new)
    out = [make(spots)]
    if len(spots) > 1:
        out += [make([x]) for x in spots[:4]]
    return out


def ctor_bitfields(decls, code):
    """[(decls, code)]: constructors with bitfield_clears, plain, as
    ctor_chain, member_ctors and the first ctor_tails forms."""
    if not re.search(r'^    a0->f_[0-9a-f]+ = \(void\*\)\(g_[0-9a-f]{8}_\d+\);$', code, re.M):
        return []
    r = bitfield_clears(decls, code)
    if r is None:
        return []
    d, v = r
    out = [(d, v)] + ctor_chain(d, v) + member_ctors(d, v) + ctor_tails(d, v)[:40]
    return out


def bit_clears(decls, code):
    """[(decls, code)]: any function but a constructor (ctor_bitfields
    has those) with bitfield_clears, plain, with its statements reordered
    and its branches flipped."""
    if re.search(r'^    a0->f_[0-9a-f]+ = \(void\*\)\(g_[0-9a-f]{8}_\d+\);$', code, re.M):
        return []
    r = bitfield_clears(decls, code)
    if r is None:
        return []
    d, v = r
    return [(d, x) for x in dict.fromkeys([v] + reorders(v)[:16] + flips(v)[:4])]


def ctor_floats(decls, code):
    """[(decls, code)]: constructors with float_zeros' float members (the
    zero register groups of the original first), as ctor_chain and the
    first ctor_tails forms, in the lifted and in member order: a float set
    to 0.0f gets a zero register of its own, and the chain keeps the
    store order (fn_00833434: f_24 and f_28 from r9, the rest from r0)."""
    if not re.search(r'^    a0->f_[0-9a-f]+ = \(void\*\)\(g_[0-9a-f]{8}_\d+\);$', code, re.M):
        return []
    out = []
    for fd in float_zeros(decls, code)[:6]:
        for v in dict.fromkeys([code] + sorted_stores(code)):
            out += ctor_chain(fd, v)
        out += ctor_tails(fd, code)[:24]
    return out


def const_globals(decls):
    """decls with the extern objects a function reads declared const, all of
    them, then each alone (up to four): a load from a const object can't be
    changed by a store, so it does not wait for the saved link register
    (which has no alias set) and the arguments are set up in another order
    (fn_00a6a4e0: 33 calls through the const table of the middleware)."""
    form = re.compile(r'extern (?!const\b|"C")([\w ]+?)(\**) ?(g_\w+)((?:\[\d*\])*);')
    at = {i: m for i, d in enumerate(decls) if (m := form.fullmatch(d.strip()))
          and not (m.group(1) == 'char' and m.group(4) == '[]')}

    def with_const(some):
        out = list(decls)
        for i in some:
            t, stars, name, dims = at[i].groups()
            out[i] = f'extern {t}{stars} const {name}{dims};' if stars else f'extern const {t} {name}{dims};'
        return out
    if not at:
        return []
    return [with_const(at)] + ([with_const([i]) for i in list(at)[:4]] if len(at) > 1 else [])


def _split_top(s):
    out, depth, start = [], 0, 0
    for i, ch in enumerate(s):
        depth += (ch in '([{') - (ch in ')]}')
        if ch == ',' and depth == 0:
            out.append(s[start:i].strip())
            start = i + 1
    return out + [s[start:].strip()]


def shorter_calls(code):
    """code with the last one or two arguments of every call through a
    pointer dropped: a register that holds a copy of a parameter at the call
    looks like one more argument (r9 in fn_00a6a4e0)."""
    def cut(n):
        out, pos, changed = '', 0, False
        for m in re.finditer(r'\(\(([\w ]+\**) \(\*\)\(([^()]*)\)\)\(', code):
            if m.start() < pos:
                continue
            i, depth = m.end(), 1                        # the end of the callee expression
            while depth and i < len(code):
                depth += (code[i] == '(') - (code[i] == ')')
                i += 1
            if code[i:i + 2] != ')(':
                continue
            j, depth = i + 2, 1
            while depth and j < len(code):
                depth += (code[j] == '(') - (code[j] == ')')
                j += 1
            types, args = _split_top(m.group(2)), _split_top(code[i + 2:j - 1])
            if len(types) != len(args) or len(args) <= n or any(re.search(r'\bfn_|\(\*\)', a) for a in args[-n:]):
                continue
            out += code[pos:m.start()] + f'(({m.group(1)} (*)({", ".join(types[:-n])}))(' + code[m.end():i] + ')(' \
                + ', '.join(args[:-n]) + ')'
            pos, changed = j, True
        return out + code[pos:] if changed else None
    return [c for c in (cut(1), cut(2)) if c]


def only_forms(decls, code, calls, address):
    """The forms named in WKC2_PERM_ONLY, as _forms makes them."""
    forms = []
    if 'hoist_args' in ONLY:
        forms += [(decls, v, calls) for v in hoist_args(code)]
    if 'const_globals' in ONLY:
        for cdecls in const_globals(decls):
            for short in shorter_calls(code):
                forms += [(cdecls, x, calls) for x in [short] + flips(short)[:4] + reorders(short)[:8]]
            forms += [(cdecls, x, calls) for x in dict.fromkeys([code] + flips(code)[:6] + tail_flips(code)[:2] + reorders(code)[:24])]
            forms += [(cdecls, c, k) for c, k in u32_objects_unread(code, calls)]
    if 'held_stores' in ONLY:
        for v in held_stores(code):
            forms += [(decls, x, calls) for x in [v] + store_swaps(v, 80)]
    if 'hk_pushes' in ONLY:
        for extra, v in hk_pushes(code):
            vv = voided(v)
            forms += [(decls + extra, x, calls) for x in dict.fromkeys([v] + ([vv] if vv else []) + reorders(v)[:4])]
    if 'float_zeros' in ONLY:
        for fdecls in float_zeros(decls, code):
            forms += [(fdecls, v, calls) for v in [code] + reorders(code)[:24]]
    if 'shared_returns' in ONLY:
        for v in shared_returns(code):
            forms += [(decls, x, calls) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    if 'bool_fields' in ONLY:
        for bdecls in bool_fields(decls, code):
            forms += [(bdecls, v, calls) for v in [code] + reorders(code)[:8]]
            forms += [(bdecls, c, k) for c, k in u32_objects_unread(code, calls)]
        for v in bool_bytes(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:8]]
    for name in ('unsigned_counts', 'wide_signs', 'nested_calls', 'word_memsets'):
        if name in ONLY:
            for v in globals()[name](code):
                forms += [(decls, x, calls) for x in [v] + reorders(v)[:24]]
    if 'inline_copies' in ONLY:
        for d, v in inline_copies(decls, code):
            forms += [(d, x, calls) for x in [v] + reorders(v)[:4]]
    if 'float_orders' in ONLY:
        # Float members (the original's zero groups, float_zeros) with the
        # lifted order or member order, and orders near them (fn_0018aa40).
        for fdecls in float_zeros(decls, code)[:6]:
            # ... and with word-zero runs as a memset (fn_00654e84).
            for v in [code] + sorted_stores(code) + word_memsets(code) \
                    + [s for w in word_memsets(code) for s in sorted_stores(w)]:
                forms += [(fdecls, x, calls) for x in dict.fromkeys([v] + store_swaps(v) + reorders(v)[:8])]
    if 'goto_returns' in ONLY:
        hint = hinted(struct.unpack(f'>{_W["functions"][address] // 4}I', _W['orig'].read(address, _W['functions'][address])))
        for v in goto_returns(code):
            forms += [(decls, x, calls) for x in dict.fromkeys([v] + flips(v)[:4] + reorders(v)[:8]
                                                               + (expect_tests(v) if hint else []))]
    if 'wide_consts' in ONLY:
        for d, v in wide_consts(decls, code):
            forms += [(d, x, calls) for x in [v] + reorders(v)[:24]]
    if 'sorted_stores' in ONLY:
        for v in sorted_stores(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:4]]
    if 'ctor_bases' in ONLY:
        for d, v in ctor_bases(decls, code):
            forms += [(d, x, calls) for x in dict.fromkeys([v] + store_swaps(v) + reorders(v)[:24])]
    if 'ctor_chain' in ONLY:
        for d, v in ctor_chain(decls, code):
            forms += [(d, x, calls) for x in [v] + reorders(v)[:4]]
    if 'ctor_swaps' in ONLY:
        forms += [(d, v, calls) for d, v in ctor_swaps(decls, code)]
    if 'ctor_bitfields' in ONLY:
        forms += [(d, v, calls) for d, v in ctor_bitfields(decls, code)]
    if 'bit_clears' in ONLY:
        forms += [(d, v, calls) for d, v in bit_clears(decls, code)]
    if 'ctor_floats' in ONLY:
        forms += [(d, v, calls) for d, v in ctor_floats(decls, code)]
    if 'member_ctors' in ONLY:
        forms += [(d, v, calls) for d, v in member_ctors(decls, code)]
    if 'ctor_tails' in ONLY:
        forms += [(d, v, calls) for d, v in ctor_tails(decls, code)]
    if 'ctor_nested' in ONLY:
        for d, v in ctor_nested(decls, code):
            forms += [(d, x, calls) for x in dict.fromkeys([v] + store_swaps(v) + reorders(v)[:24])]
    if 'ctor_copies' in ONLY:
        for d, v in ctor_copies(decls, code):
            forms += [(d, x, calls) for x in [v] + reorders(v)[:24]]
    if 'word_memsets' in ONLY:
        for v in word_memsets(code):
            for fdecls in float_zeros(decls, v):
                forms += [(fdecls, x, calls) for x in [v] + reorders(v)[:24]]
    if 'unsigned_counts' in ONLY:
        for v in unsigned_counts(code):
            forms += [(decls, x, calls) for x in swaps(v) + flips(v)[:4]]
    if 'multiplied_offsets' in ONLY:
        mult = multiplied_offsets(decls, code, address)
        if mult is not None:
            forms += [(mult[0], v, calls) for v in [mult[1]] + flips(mult[1])[:4] + tail_flips(mult[1])[-1:]
                      + unsigned_counts(mult[1])]
    if 'record_pointers' in ONLY:
        recp = record_pointers(decls, code)
        if recp is not None:
            forms += [(recp[0], v, calls) for v in [recp[1]] + reorders(recp[1])[:8]]
    if 'float_returns' in ONLY:
        forms += [(decls, c, k) for c, k in float_returns(code, calls)]
    if 'fma_swaps' in ONLY:
        for v in fma_swaps(code):
            forms += [(decls, x, calls) for x in [v] + flips(v)[:4] + tail_flips(v)[:4] + reorders(v)[:4]]
    if 'abs_selects' in ONLY:
        for v in abs_selects(code):
            forms += [(decls, x, calls) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    if 'magic_divides' in ONLY:
        for v in magic_divides(code):
            forms += [(decls, x, calls) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    if 'member_arrays' in ONLY:
        for extra, v in member_arrays(code):
            forms += [(decls + extra, x, calls) for x in [v] + reorders(v)[:4]]
    if 'member_bases' in ONLY:
        for extra, v in member_bases(code):
            forms += [(decls + extra, x, calls) for x in [v] + reorders(v)[:8]]
    if 'shift_mults' in ONLY:
        for v in shift_mults(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:4] + flips(v)[:4]]
            forms += [(decls, v, c) for c in pure_stubs(calls)]
    if 'bool_params' in ONLY:
        for v in bool_params(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:4] + flips(v)[:4]]
            forms += [(decls, v, c) for c in pure_stubs(calls)]
    if 'param_homes' in ONLY:
        for d2, v in param_homes(decls, code, address):
            forms += [(d2, x, calls) for x in [v] + reorders(v)[:4] + flips(v)[:6]]
            forms += [(d2, v, c) for c in pure_stubs(calls)]
    if 'offset_fields' in ONLY:
        for extra, v in offset_fields(code):
            forms += [(decls + extra, x, calls) for x in [v] + reorders(v)[:4] + flips(v)[:4]]
    if 'modulos' in ONLY:
        for v in modulos(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:4] + flips(v)[:4]]
            forms += [(decls, v, c) for c in pure_stubs(calls)]
    if 'global_arrays' in ONLY:
        for d2, v in global_arrays(decls, code):
            forms += [(d2, x, calls) for x in [v] + reorders(v)[:4] + flips(v)[:2]]
            forms += [(d2, v, c) for c in valued_voids(v, calls) + pure_stubs(calls)]
    if 'wide_mixed_params' in ONLY:
        for v, c in wide_mixed_params(code, calls):
            forms += [(decls, x, c) for x in [v] + reorders(v)[:4] + flips(v)[:2]]
            forms += [(decls, v, c2) for c2 in pure_stubs(c)]
    if 'valued_voids' in ONLY:
        for c in valued_voids(code, calls):
            forms += [(decls, x, c) for x in [code] + reorders(code)[:8]]
    if 'byval_returns' in ONLY:
        for d, v, c in byval_returns(decls, code, calls):
            forms += [(d, x, c) for x in [v] + reorders(v)[:4]]
    if 'unsigned_args' in ONLY:
        for v, c in unsigned_args(code, calls):
            forms += [(decls, x, c) for x in [v] + reorders(v)[:2]]
    if 'param_arrays' in ONLY:
        for d, v in param_arrays(decls, code):
            forms += [(d, x, calls) for x in [v] + reorders(v)[:2]]
    if 'local_vtables' in ONLY:
        for d, v, c in local_vtables(decls, code, calls):
            forms += [(d, x, c) for x in [v] + reorders(v)[:2]]
    if 'default_params' in ONLY:
        for v in default_params(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:2]]
    if 'stack_swaps' in ONLY:
        for v in stack_swaps(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:2]]
    if 'ptr_hoists' in ONLY:
        for v in ptr_hoists(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:2]]
    if 'hoist_receivers' in ONLY:
        for v in hoist_receivers(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:4]]
    if 'field_indexes' in ONLY:
        for v in field_indexes(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:2] + flips(v)[:2]]
    if 'member_stores' in ONLY:
        for v in member_stores(code):
            forms += [(d, v, calls) for d in (decls, defined_globals(decls))]
        void = voided(code) or (code if code.startswith('void ') else None)
        for f in (tail_flips(void) if void else []):
            forms += [(d, v, calls) for v in member_stores(f, 2) for d in (defined_globals(decls), defined_objects(decls, void))]
    if 'min_arity' in ONLY:
        for d, v in min_arity_forms(decls, code, calls):
            forms += [(d, x, calls) for x in [v] + reorders(v)[:2]]
        ma = min_arity(code, calls)
        if ma:
            # with other forms (a wider search than the default's)
            forms += [(decls, x, calls) for x in dict.fromkeys(flips(ma)[:4] + tail_flips(ma) + reorders(ma)[2:10])]
            forms += [(decls, ma, c) for c in pure_stubs(calls)]
            defined = defined_globals(decls)
            if defined != decls:
                forms += [(defined, x, calls) for x in [ma] + tail_flips(ma)]
            vm = voided(ma)
            if vm:
                forms += [(decls, x, calls) for x in [vm] + tail_flips(vm)[:2]]
    if 'chain_switches' in ONLY:
        for v in chain_switches(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:2]]
            ma = min_arity(v, calls)
            if ma:
                forms.append((decls, ma, calls))
    if 'tree_switches' in ONLY:
        for v in tree_switches(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:2]]
    if 'field_members' in ONLY:
        for d, v in field_members(decls, code):
            forms += [(d, x, calls) for x in [v] + reorders(v)[:2] + tail_flips(v)[:2]]
    if 'counted_loops' in ONLY:
        for v in counted_loops(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:2]]
            forms += [(d, x, calls) for d, x in field_member_locals(decls, v, ('u32',))[-1:]]
            forms += [(decls, x, calls) for x in tail_flips(v)[:2]]
    if 'member_arrays_at' in ONLY:
        for d, v in member_arrays_at(decls, code):
            forms += [(d, x, calls) for x in [v] + reorders(v)[:2] + tail_flips(v)[:2]]
            forms += [(d2, x, calls) for d2, x in field_member_locals(d, v)[-1:] + field_members(d, v)[-1:]]
            vd = voided(v)
            forms += [(d, vd, calls)] if vd else []
    if 'counted_below' in ONLY:
        for v in counted_loops_below(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:2] + tail_flips(v)[:1]]
            forms += [(d, x, calls) for d, x in field_member_locals(decls, v, ('u32',))[-1:]]
    if 'counted_variants' in ONLY:
        for v in counted_loops_swapped(code) + counted_loops_unsigned(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:2] + tail_flips(v)[:1]]
        for d, v in counted_loops_records(decls, code):
            forms += [(d, x, calls) for x in [v] + reorders(v)[:2] + tail_flips(v)[:1]]
    if 'field_globals' in ONLY:
        for d, v in field_globals(decls, code) + field_nested(decls, code):
            forms += [(d, x, calls) for x in [v] + reorders(v)[:2]]
        for d, v in field_members(decls, code)[-1:]:
            for d2, v2 in field_globals(d, v)[-1:] + field_nested(d, v)[-1:]:
                forms.append((d2, v2, calls))
    if 'field_member_words' in ONLY:
        for d, v in field_member_locals(decls, code, ('u32',)):
            forms += [(d, x, calls) for x in [v] + reorders(v)[:2]]
        for d, v in field_member_locals(decls, code, ('void*', 'u32'))[-1:]:
            forms.append((d, v, calls))
    if 'field_member_locals' in ONLY:
        for d, v in field_member_locals(decls, code):
            forms += [(d, x, calls) for x in [v] + reorders(v)[:2]]
        for d, v in field_members(decls, code):
            for d2, v2 in field_member_locals(d, v)[-1:]:
                forms.append((d2, v2, calls))
    if 'elem_ptrs' in ONLY:
        for v in elem_ptrs(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:2]]
            for w in elem_ptrs(v):
                forms.append((decls, w, calls))
    if 'join_tails' in ONLY:
        for v in join_tails(code):
            forms += [(decls, x, calls) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    if 'void_flips' in ONLY:
        void = voided(code) or (code if code.startswith('void ') else None)
        if void:
            forms += [(d, v, calls) for v in tail_flips(void) for d in (decls, defined_globals(decls), defined_objects(decls, void))]
        sg = static_guards(void or code)
        if sg:
            forms += [(d, v, calls) for v in [sg[0]] + tail_flips(sg[0]) for d in (decls, defined_except(decls, sg[1]))]
    if 'wide_ptr_args' in ONLY:
        for v, c in wide_ptr_args(code, calls):
            forms += [(decls, x, c) for x in [v] + reorders(v)[:2]]
    if 'bitfield_inserts' in ONLY:
        for d, v in bitfield_inserts(decls, code):
            forms += [(d, x, calls) for x in [v] + reorders(v)[:2]]
            forms += [(d, v, c) for c in pure_stubs(calls)]
    if 'narrow_nonzero_tests' in ONLY:
        for v in narrow_nonzero_tests(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:4] + flips(v)[:4]]
            forms += [(decls, v, c) for c in pure_stubs(calls)]
    if 'narrow_zero_tests' in ONLY:
        for v in narrow_zero_tests(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:4] + flips(v)[:4]]
            forms += [(decls, v, c) for c in pure_stubs(calls)]
    if 'abs_tests' in ONLY:
        for v in abs_tests(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:4] + flips(v)[:4]]
            forms += [(decls, v, c) for c in pure_stubs(calls)]
    if 'wide_narrow_args' in ONLY:
        for v, c in wide_narrow_args(code, calls):
            forms += [(decls, x, c) for x in [v] + reorders(v)[:2]]
    if 'minus_consts' in ONLY:
        for v in minus_consts(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:2] + flips(v)[:2]]
            forms += [(decls, v, c) for c in pure_stubs(calls)]
    if 'null_stores' in ONLY:
        for v in null_stores(code):
            forms += [(decls, x, calls) for x in [v] + reorders(v)[:8] + flips(v)[:4]]
    if 'bool_stores' in ONLY:
        for d2, v, c in bool_stores(decls, code, calls):
            forms += [(d2, x, c) for x in [v] + reorders(v)[:4] + flips(v)[:4]]
            forms += [(d2, v, c2) for c2 in pure_stubs(c)]
            # with void callees given a value (fn_00719bf8: memset's
            # arguments as the original, then a reorder of the byte stores)
            for c2 in valued_voids(v, c):
                forms += [(d2, x, c2) for x in [v] + reorders(v)[:8]]
            # with null_stores (fn_0043d9a0: a bool member set, a global
            # pointer cleared, then a reorder of the stores)
            for v2 in null_stores(v):
                forms += [(d2, x, c) for x in [v2] + reorders(v2)[:8]]
    if 'null_tests' in ONLY:
        for d2, v in null_tests(decls, code):
            forms += [(d2, x, calls) for x in [v] + reorders(v)[:4] + flips(v)[:4]]
            forms += [(d2, v, c) for c in pure_stubs(calls) + valued_voids(v, calls)]
    if 'bool_tests' in ONLY:
        for d2, v in bool_tests(decls, code):
            forms += [(d2, x, calls) for x in [v] + reorders(v)[:4] + flips(v)[:2]]
            forms += [(d2, v, c) for c in pure_stubs(calls) + valued_voids(v, calls)]
    if 'pure_stubs' in ONLY:
        for c in pure_stubs(calls):
            forms += [(decls, x, c) for x in [code] + reorders(code)[:4] + flips(code)[:4]]
            # with a tail call made to return its result (fn_00432a24)
            forms += [(decls, v, c2) for v, c2 in float_returns(code, c)]
    if 'local_pads' in ONLY:
        for d2, v in local_pads(decls, code, address):
            forms += [(d2, x, calls) for x in [v] + reorders(v)[:4]]
    if 'end_loops' in ONLY:
        for extra, v in end_loops(code):
            forms += [(decls + extra, x, calls) for x in [v] + reorders(v)[:4]]
    if 'pointer_walks' in ONLY:
        for extra, v in pointer_walks(code):
            forms += [(decls + extra, x, calls) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    if 'index_loops' in ONLY:
        for extra, v in index_loops(code):
            forms += [(decls + extra, x, calls) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    if 'int_index_loops' in ONLY:
        for extra, v in int_index_loops(code):
            forms += [(decls + extra, x, calls) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    if 'member_addrs' in ONLY:
        for extra, v in member_addrs(code) + member_addrs(code, 'int') + member_addrs(code, 'u32'):
            forms += [(decls + extra, x, calls) for x in [v] + reorders(v)[:8]]
    if 'element_addresses' in ONLY:
        for extra, v in element_addresses(code):
            forms += [(decls + extra, v, calls)]
    if 'bf_narrow' in ONLY:
        for extra, v in bf_narrow(code):
            forms += [(decls + extra, x, calls) for x in [v] + reorders(v)[:8]]
    if 'pointer_compares' in ONLY:
        for v in pointer_compares(code):
            forms += [(decls, x, calls) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    if 'char_params' in ONLY:
        for v in char_params(code):
            forms += [(decls, x, calls) for x in [v] + flips(v)[:4] + tail_flips(v)[:2] + reorders(v)[:4]]
    if 'narrowed_returns' in ONLY:
        forms += [(decls, c, k) for c, k in narrowed_returns(code, calls)]
    if 'split_locals' in ONLY:
        forms += [(d, x, calls) for d, v in split_locals(decls, code) for x in [v] + reorders(v)[:2]]
    if 'varargs' in ONLY:
        forms += [(d, x, calls) for d, v in varargs(decls, code) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    if 'pointer_fields' in ONLY:
        forms += [(d, x, calls) for d, v in pointer_fields(decls, code) for x in [v] + flips(v)[:2] + reorders(v)[:2]]
    if 'member_helpers' in ONLY:
        forms += [(decls, x, calls) for v in member_helpers(code) for x in [v] + reorders(v)[:8]]
    if 'counted_records' in ONLY:
        for extra, v in counted_records(code):
            forms += [(decls + extra, x, calls) for x in [v] + reorders(v)[:4]]
    if 'bool_bits' in ONLY:
        for extra, v in bool_bits(code):
            forms += [(decls + extra, x, calls) for x in [v] + variants(v)]
            for v2 in pointer_compares(v) + char_params(v) + goto_returns(v):
                forms += [(decls + extra, x, calls) for x in [v2] + flips(v2)[:4] + reorders(v2)[:4]]
            for more, v2 in counted_records(v) + pointer_walks(v) + index_loops(v):
                forms += [(decls + extra + more, x, calls) for x in [v2] + flips(v2)[:4] + reorders(v2)[:4]]
            forms += [(decls + extra, c, k) for c, k in fewer_args(v, calls) + int_args(v, calls) + wide_params(v, calls)
                      + pointer_params(v, calls) + u32_objects(v, calls) + u32_voids(v, calls)]
    if 'builtin_calls' in ONLY:
        forms += [(decls, c, k) for c, k in builtin_calls(code, calls)]
    if 'pointer_params' in ONLY:
        forms += [(decls, c, k) for c, k in pointer_params(code, calls)]
    if 'u32_objects' in ONLY:
        forms += [(decls, c, k) for c, k in u32_objects(code, calls)]
    if 'u32_voids' in ONLY:
        forms += [(decls, c, k) for c, k in u32_voids(code, calls)]
    if 'typed_results' in ONLY:
        for c, k in typed_results(code, calls) + all_typed_results(code, calls):
            forms += [(decls, x, k) for x in [c] + flips(c)[:4] + reorders(c)[:4]]
    return forms


def _worker_init():
    """A pool worker's own copy of the executable and the lifter's tables."""
    _W['orig'] = Original()
    _W['functions'] = load_functions()
    _W['arity'] = arity_finder(_W['orig'], _W['functions'])


def _forms(item):
    """(address, calls, [(decls, code)]): the variants tried for a near-miss."""
    address, big = item
    size = _W['functions'][address]
    result = lift(address, struct.unpack(f'>{size // 4}I', _W['orig'].read(address, size)), _W['arity'])
    if result is None:
        return address, {}, []
    decls, code, calls = result
    if ONLY:
        return address, calls, only_forms(decls, code, calls, address)
    forms = [(decls, v, calls) for v in (cheap_variants(code) if big else variants(code))]
    # A read held before a run of stores (held_stores) with two stores of
    # a run exchanged: the Havok static initializers' globals are written
    # neither in the lifted nor in member order (fn_00dee8e8).
    for v in held_stores(code):
        forms += [(decls, x, calls) for x in store_swaps(v, 80)]
    # Havok hkArray pushBacks as an inline method (hk_pushes), also void.
    for extra, v in hk_pushes(code):
        vv = voided(v)
        forms += [(decls + extra, x, calls) for x in dict.fromkeys([v] + ([vv] if vv else []) + reorders(v)[:4])]
    # Results nothing reads dropped and their callees void (unread_results),
    # with the plain order and a few others.
    passed = passed_results(code, calls)
    if passed is not None:
        forms.append((decls, passed[0], passed[1]))
    # Call arguments read into variables first (hoist_args).
    forms += [(decls, v, calls) for v in hoist_args(code)]
    # u32 members only ever set to 0 declared float (float_zeros), with a
    # few orders.
    for fdecls in float_zeros(decls, code):
        forms += [(fdecls, v, calls) for v in [code] + reorders(code)[:24]]
    # Runs on the object in inline helpers taking a copy of its struct
    # (inline_copies).
    for d, v in inline_copies(decls, code):
        forms += [(d, x, calls) for x in [v] + reorders(v)[:4]]
    # Stores to one object in member order (sorted_stores).
    for v in sorted_stores(code):
        forms.append((decls, v, calls))
    # Constructors: vtable stores through a may_alias pointer, the derived
    # part in an inline helper on a struct copy (ctor_copies).
    for d, v in ctor_copies(decls, code):
        forms += [(d, x, calls) for x in [v] + reorders(v)[:4]]
    # Constructors: the base class's part in an inline helper on a struct
    # copy, so both vtable stores survive (ctor_bases), with store orders.
    for d, v in ctor_bases(decls, code):
        forms += [(d, x, calls) for x in dict.fromkeys([v] + store_swaps(v) + reorders(v)[:8])]
    # Constructors: stores alternately through a0 and an inline cast to a
    # struct copy, so that each store waits for the one before (ctor_chain).
    for d, v in ctor_chain(decls, code):
        forms.append((d, v, calls))
    # ... with flags declared bool, stores in member order, byte runs in
    # index order or as a memset, and shorter alternations (ctor_tails).
    forms += [(d, v, calls) for d, v in ctor_tails(decls, code)]
    # ... on store orders with two neighbouring stores exchanged (ctor_swaps).
    forms += [(d, v, calls) for d, v in ctor_swaps(decls, code)]
    # Constructors: a sub-object's words set by an inline helper in member
    # order, so the first store is a stwu (member_ctors).
    forms += [(d, v, calls) for d, v in member_ctors(decls, code)]
    # ... with the lift's rotate-mask-rotate bit clears as bit fields (ctor_bitfields).
    forms += [(d, v, calls) for d, v in ctor_bitfields(decls, code)]
    # The same bit clears in any other function (bit_clears).
    forms += [(d, v, calls) for d, v in bit_clears(decls, code)]
    # ... and with a run of word zeros as a memset (word_memsets).
    for v in word_memsets(code):
        for fdecls in float_zeros(decls, v):
            forms += [(fdecls, x, calls) for x in [v] + reorders(v)[:8]]
    # An early return that is also the last one nested around the rest
    # (shared_returns), with its branches flipped.
    for v in shared_returns(code):
        forms += [(decls, x, calls) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    # Records in member arrays written as subscripts (member_arrays).
    for extra, v in member_arrays(code):
        forms += [(decls + extra, x, calls) for x in [v] + reorders(v)[:4]]
    # Accesses at a constant past a computed base through a member's address
    # taken first (member_bases), lifted and in offset order.
    for extra, v in member_bases(code):
        forms += [(decls + extra, x, calls) for x in [v] + reorders(v)[:4]]
    # Multiplies the lift wrote as two shifts (shift_mults).
    for v in shift_mults(code):
        forms += [(decls, x, calls) for x in [v] + reorders(v)[:4]]
    # Locals past the original's frame as parameters' addresses (param_homes).
    for d2, v in param_homes(decls, code, address):
        forms += [(d2, x, calls) for x in [v] + reorders(v)[:2] + flips(v)[:2]]
    # Parameters stored as a byte declared bool (bool_params).
    for v in bool_params(code):
        forms += [(decls, x, calls) for x in [v] + reorders(v)[:2]]
    # Fields at a constant from a pointer read through a record (offset_fields).
    for extra, v in offset_fields(code):
        forms += [(decls + extra, x, calls) for x in [v] + reorders(v)[:2]]
    # Remainders the lift wrote as divide, multiply, subtract (modulos).
    for v in modulos(code):
        forms += [(decls, x, calls) for x in [v] + reorders(v)[:2]]
    # Void callees declared with a value (valued_voids).
    for c in valued_voids(code, calls):
        # with reorders: fn_003305ec, memset's li r4 before the clrldi and
        # then the stores after it in the third order
        forms += [(decls, x, c) for x in [code] + reorders(code)[:3]]
    # Globals read as arrays of records (global_arrays).
    for d2, v in global_arrays(decls, code):
        forms += [(d2, x, calls) for x in [v] + reorders(v)[:2]]
        forms += [(d2, v, c) for c in valued_voids(v, calls)]
    # Parameters passed on and used elsewhere, wide (wide_mixed_params).
    for v, c in wide_mixed_params(code, calls):
        forms += [(decls, x, c) for x in [v] + reorders(v)[:2]]
    # Tests of E == 0 through abs (abs_tests).
    for v in abs_tests(code):
        forms += [(decls, x, calls) for x in [v] + reorders(v)[:2] + flips(v)[:2]]
    # x == 0 of a narrow value back from GCC's idiom (narrow_zero_tests).
    for v in narrow_zero_tests(code):
        forms += [(decls, x, calls) for x in [v] + reorders(v)[:2] + flips(v)[:2]]
    for v in narrow_nonzero_tests(code):
        forms += [(decls, x, calls) for x in [v] + reorders(v)[:2] + flips(v)[:2]]
    # A struct returned and passed on by value (byval_returns).
    for d, v, c in byval_returns(decls, code, calls):
        forms += [(d, x, c) for x in [v] + reorders(v)[:2]]
    # Int callee parameters declared u32 (unsigned_args).
    for v, c in unsigned_args(code, calls):
        forms += [(decls, v, c)]
    # A parameter indexed as an array member (param_arrays).
    for d, v in param_arrays(decls, code):
        forms += [(d, v, calls)]
    # A parameter defaulted by a call (default_params).
    for v in default_params(code):
        forms += [(decls, v, calls)]
    # Pointer arguments on the stack the other way round (stack_swaps).
    for v in stack_swaps(code):
        forms += [(decls, v, calls)]
    # Element addresses tested for null as pointers (ptr_hoists).
    for v in ptr_hoists(code):
        forms += [(decls, v, calls)]
    # Objects of virtual calls read before the first call (hoist_receivers).
    for v in hoist_receivers(code):
        forms += [(decls, v, calls)]
    # A local object with a vtable as a class (local_vtables).
    for d, v, c in local_vtables(decls, code, calls):
        forms += [(d, v, c)]
    # Bits inserted into a word as a bit field store (bitfield_inserts).
    for d, v in bitfield_inserts(decls, code):
        forms += [(d, v, calls)]
        # with the callees pure (fn_005ac690: stdu before the argument mr)
        forms += [(d, v, c) for c in pure_stubs(calls)]
    # A scaled index plus a base as an array element (field_indexes).
    for v in field_indexes(code):
        forms += [(decls, v, calls)]
    # Stores to one base's members in member order, temporaries inlined
    # (member_stores).
    for v in member_stores(code):
        forms += [(decls, v, calls)]
    # A callee declared with several arities called with the fewest
    # (min_arity), also as a static initializer.
    if not big:
        forms += [(d, v, calls) for d, v in min_arity_forms(decls, code, calls)]
    # A compare chain on one value as a switch (chain_switches).
    for v in chain_switches(code):
        forms += [(decls, v, calls)]
    # A compare tree on one value as a switch (tree_switches).
    forms += [(decls, v, calls) for v in tree_switches(code)]
    # A member array's elements read through a pointer (elem_ptrs).
    forms += [(decls, v, calls) for v in elem_ptrs(code)[:4]]
    # A void* parameter's FIELD accesses as struct members (field_members).
    forms += [(d, v, calls) for d, v in field_members(decls, code)]
    forms += [(d, v, calls) for d, v in field_member_locals(decls, code)[-2:]]
    forms += [(decls, v, calls) for v in counted_loops(code)]
    forms += [(decls, v, calls) for v in counted_loops_unsigned(code)]
    forms += [(decls, v, calls) for v in counted_loops_below(code)]
    forms += [(d, v, calls) for d, v in member_arrays_at(decls, code)]
    forms += [(d, v, calls) for d, v in counted_loops_records(decls, code)]
    forms += [(d, v, calls) for d, v in (field_globals(decls, code) + field_nested(decls, code))[-2:]]
    # A tail GCC copied into both branches written once (join_tails).
    for v in join_tails(code):
        forms += [(decls, x, calls) for x in [v] + flips(v)[:2]]
    # Pointers passed zero-extended to a long long parameter (wide_ptr_args).
    for v, c in wide_ptr_args(code, calls):
        forms += [(decls, v, c)]
    # Narrow callee parameters declared u32 (wide_narrow_args).
    for v, c in wide_narrow_args(code, calls):
        forms += [(decls, v, c)]
    # Constants subtracted, not added negated (minus_consts).
    for v in minus_consts(code):
        forms += [(decls, x, calls) for x in [v] + reorders(v)[:2]]
    # Zeros stored as the pointer type the place has elsewhere (null_stores).
    for v in null_stores(code):
        forms += [(decls, x, calls) for x in [v] + reorders(v)[:4]]
    # Byte stores as bool stores (bool_stores).
    for d2, v, c in bool_stores(decls, code, calls):
        forms += [(d2, x, c) for x in [v] + reorders(v)[:2] + flips(v)[:2]]
        for c2 in valued_voids(v, c):
            forms += [(d2, x, c2) for x in [v] + reorders(v)[:4]]
        for v2 in null_stores(v):
            forms += [(d2, x, c) for x in [v2] + reorders(v2)[:4]]
    # Words tested against zero as pointers (null_tests).
    for d2, v in null_tests(decls, code):
        forms += [(d2, x, calls) for x in [v] + reorders(v)[:2] + flips(v)[:2]]
    # Bytes only tested against zero as bool members (bool_tests).
    for d2, v in bool_tests(decls, code):
        forms += [(d2, x, calls) for x in [v] + reorders(v)[:2]]
    # Callees in the same file declared pure (pure_stubs).
    for c in pure_stubs(calls):
        forms += [(decls, x, c) for x in [code] + reorders(code)[:2] + flips(code)[:2]]
        forms += [(decls, v, c2) for v, c2 in float_returns(code, c)]
    # The local l bigger, for a bigger frame (local_pads).
    for d2, v in local_pads(decls, code, address):
        forms += [(d2, x, calls) for x in [v] + reorders(v)[:2]]
    # Search loops to an end pointer as record pointers (end_loops).
    for extra, v in end_loops(code):
        forms += [(decls + extra, x, calls) for x in [v] + reorders(v)[:4]]
    # Pointers stepped in a loop as walked record pointers (pointer_walks).
    for extra, v in pointer_walks(code):
        forms += [(decls + extra, x, calls) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    # ... widened: any bound, do loops, other bases (index_loops).
    for extra, v in index_loops(code):
        forms += [(decls + extra, x, calls) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    # Int pointers stepped through a counted loop from a parameter as an
    # indexed array of records (int_index_loops).
    for extra, v in int_index_loops(code):
        forms += [(decls + extra, x, calls) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    # ... and pointer values at a constant past a computed base (member_addrs).
    for extra, v in member_addrs(code) + member_addrs(code, 'int') + member_addrs(code, 'u32'):
        forms += [(decls + extra, x, calls) for x in [v] + reorders(v)[:4]]
    # Element addresses of member arrays as subscripts (element_addresses).
    for extra, v in element_addresses(code):
        forms += [(decls + extra, v, calls)]
    # A pointer stepped through a counted loop as an element address (counted_records).
    for extra, v in counted_records(code):
        forms += [(decls + extra, x, calls) for x in [v] + reorders(v)[:4]]
    # 64-bit bit fields of up to 32 bits stored as unsigned int (bf_narrow).
    for extra, v in bf_narrow(code):
        forms += [(decls + extra, x, calls) for x in [v] + reorders(v)[:8]]
    # Bits read from words as bool bit-fields (bool_bits). Every form of that
    # matched 2 functions in 195,000 variants: WKC2_PERM_ONLY=bool_bits tries them.
    for extra, v in bool_bits(code):
        forms += [(decls + extra, x, calls) for x in [v] + reorders(v)[:4]]
    # Equality tests of void* variables as pointer tests (pointer_compares).
    for v in pointer_compares(code):
        forms += [(decls, x, calls) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    # int parameters used as bases declared char* (char_params).
    for v in char_params(code):
        forms += [(decls, x, calls) for x in [v] + flips(v)[:4] + tail_flips(v)[:2] + reorders(v)[:4]]
    # A returned call result from a callee declared long long (narrowed_returns).
    forms += [(decls, c, k) for c, k in narrowed_returns(code, calls)]
    # The local block as separate variables (split_locals).
    forms += [(d, x, calls) for d, v in split_locals(decls, code) for x in [v] + reorders(v)[:2]]
    # Varargs functions: va_list and va_start for the local block (varargs).
    forms += [(d, x, calls) for d, v in varargs(decls, code) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    # u32 members tested against zero declared char*: pointer tests are
    # predicted non-null (pointer_fields).
    forms += [(d, x, calls) for d, v in pointer_fields(decls, code) for x in [v] + flips(v)[:2] + reorders(v)[:2]]
    # Stores into one member's bytes as an inline helper taking its address
    # (member_helpers).
    forms += [(decls, x, calls) for v in member_helpers(code) for x in [v] + reorders(v)[:8]]
    # Divisions by constants written as divisions (magic_divides).
    for v in magic_divides(code):
        forms += [(decls, x, calls) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    # Branch-free selects written as conditionals (abs_selects).
    for v in abs_selects(code):
        forms += [(decls, x, calls) for x in [v] + flips(v)[:4] + reorders(v)[:4]]
    # Multiply-adds written addend first (fma_swaps).
    for v in fma_swaps(code):
        forms += [(decls, x, calls) for x in [v] + flips(v)[:4] + tail_flips(v)[:4] + reorders(v)[:4]]
    # u8 members only ever set to 0 or 1 declared bool (bool_fields).
    for bdecls in bool_fields(decls, code):
        forms += [(bdecls, v, calls) for v in [code] + reorders(code)[:8]]
        # with an object parameter taken as u32 (u32_objects), the flag
        # tested first and set last (fn_00921164, fn_00703848)
        forms += [(bdecls, c, k) for c, k in u32_objects_unread(code, calls)]
    for v in bool_bytes(code):
        forms += [(decls, x, calls) for x in [v] + reorders(v)[:8]]
    # A constant returned from several places reached by one return at the
    # end (goto_returns).
    for v in goto_returns(code):
        forms += [(decls, x, calls) for x in [v] + flips(v)[:2] + reorders(v)[:4]]
    # A constant's word store before its narrow stores, so they share one
    # register (wide_consts), with zero-only words as void* and flags as bool.
    for d, v in wide_consts(decls, code):
        forms += [(d, x, calls) for x in [v] + reorders(v)[:24]]
    forms += [(decls, c, k) for c, k in fewer_args(code, calls) + int_args(code, calls) + wide_params(code, calls)
              + wide_returns(code, calls) + float_returns(code, calls) + wide_tests(code, calls) + builtin_calls(code, calls)
              + wide_passes(code, calls) + short_args(code, calls) + pointer_params(code, calls) + u32_objects(code, calls)
              + u32_voids(code, calls)]
    # an int parameter only passed on to virtual calls, as long long (fn_00dcc4fc)
    forms += [(d, c, calls) for d, c in wide_virtual_params(decls, code)]
    # constant member stores as an inline init of a struct (fn_00e643c8)
    for d, c in member_inits(decls, code):
        forms += [(d, x, calls) for x in [c] + reorders(c)[:4]]
    for c, k in typed_results(code, calls) + all_typed_results(code, calls):
        forms += [(decls, x, k) for x in [c] + flips(c)[:4] + reorders(c)[:4]]
    unread = unread_results(code, calls)
    if unread is not None:
        forms += [(decls, v, unread[1]) for v in ([unread[0]] + (cheap_variants(unread[0])[:2] if big
                                                              else reorders(unread[0])[:8]))]
    # Globals defined in this file: GCC then reaches every member from the
    # one TOC slot of the object (section anchors), as the original does
    # for a file's own data; an extern member's address gets a slot of its own.
    # Fields written only as zero, declared float (float_zeros).
    forms += [(d, v, calls) for d, c in float_zeros_b(decls, code)
              for v in [c] + ([] if big else flips(c)[:2] + reorders(c)[:8])]
    if hinted(struct.unpack(f'>{size // 4}I', _W['orig'].read(address, size))):
        forms += [(decls, v, calls) for v in expect_tests(code)]
    recs = record_indexes(decls, code, address)
    if recs is not None:
        forms += [(recs[0], v, calls) for v in [recs[1]] + flips(recs[1])[:4] + reorders(recs[1])[:8]]
    mult = multiplied_offsets(decls, code, address)
    if mult is not None:
        forms += [(mult[0], v, calls) for v in [mult[1]] + flips(mult[1])[:4] + tail_flips(mult[1])[-1:]
                  + unsigned_counts(mult[1])]
    recp = record_pointers(decls, code)
    if recp is not None:
        forms += [(recp[0], v, calls) for v in [recp[1]] + reorders(recp[1])[:8]]
    offs = indexed_offsets(decls, code, address)
    if offs is not None:
        forms += [(offs[0], v, calls) for v in [offs[1]] + flips(offs[1])[:4] + tail_flips(offs[1])[-1:]]
    ptrs = pointer_loops(decls, code, address)
    if ptrs is not None:
        forms += [(ptrs[0], v, calls) for v in [ptrs[1]] + flips(ptrs[1])[:4] + reorders(ptrs[1])[:8]]
    indexed = indexed_loops(decls, code, address)
    if indexed is not None:
        forms += [(indexed[0], v, calls) for v in [indexed[1]] + flips(indexed[1])[:4] + tail_flips(indexed[1])[-1:]]
    static = static_arrays(decls, code, address)
    if static is not None:
        forms += [(static[0], v, calls) for v in [static[1]] + tail_flips(static[1]) + flips(static[1])[:4]]
    defined = defined_globals(decls)
    if defined != decls:
        forms += [(defined, v, calls) for v in ([code] + merge_ors(code) + tail_flips(code)[-1:] if big
                                                else [code] + tail_flips(code) + flips(code))]
    # Void, the file's globals defined, early returns as if/else (fn_008b3c80:
    # static initialization and destruction, `if (a0 == 1) { if (a1 !=
    # 65535) return; ctors } else ...`; the lift returns the last call's r3).
    void = voided(code)
    if void and defined != decls and not big:
        forms += [(defined, v, calls) for v in tail_flips(void)]
        objects = defined_objects(decls, void)
        if objects != defined:
            forms += [(objects, v, calls) for v in tail_flips(void)]
    elif not void and code.startswith('void ') and not big:
        # lifted void already: only the objects defined (fn_00929bdc)
        objects = defined_objects(decls, code)
        if objects not in (decls, defined):
            forms += [(objects, v, calls) for v in tail_flips(code)]
        # with the members set in order (member_stores; fn_006ab0ec)
        forms += [(d, v2, calls) for v in tail_flips(code)[:1] for v2 in member_stores(v, 2)
                  for d in (defined, objects)]
    # with template static members' guards as `if (++G == 1)` (static_guards)
    sg = static_guards(void or code) if not big else None
    if sg:
        forms += [(defined_except(decls, sg[1]), v, calls) for v in [sg[0]] + tail_flips(sg[0])]
    return address, calls, forms


_UNIT_FLAGS = {}


def flags_at(address):
    """The flags a function's src/perm file gets from config/flags.txt (the
    Havok units: -O2 -fno-strict-aliasing), so a form found by permute.py
    or randperm.py is one that matches once installed. WKC2_CFLAGS set:
    CFLAGS for every function (an experiment)."""
    if 'units' not in _UNIT_FLAGS:
        units = load_units()
        _UNIT_FLAGS['units'] = (units, [u[1] for u in units],
                                [] if os.environ.get('WKC2_CFLAGS') else load_flags())
    units, starts, overrides = _UNIT_FLAGS['units']
    i = bisect.bisect_right(starts, address) - 1
    unit = units[i][0] if i >= 0 and address < units[i][2] else 'unknown'
    if unit not in _UNIT_FLAGS:
        rel = f'src/perm/{short_name(unit)}.cpp'
        _UNIT_FLAGS[unit] = next((f for pattern, f in overrides if fnmatch.fnmatch(rel, pattern)), CFLAGS)
    return _UNIT_FLAGS[unit]


def _compare(task):
    """(path, address) when the compiled variant at path matches, else (None, address)."""
    path, obj_path, address = task
    obj = Object(obj_path)
    for name, section, start, size in obj.functions():
        if name == f'.fn_{address:08x}':
            ours = obj.section_bytes(section)[start:start + size]
            fuzzy, exact = compare(ours, _W['orig'].read(address, _W['functions'][address]),
                                   reloc_masks(obj, section, start, size))
            return (path if exact else None), address
    return None, address


def main():
    log = Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace')
    misses = {int(m.group(1), 16): float(m.group(2))
              for m in re.finditer(r'^([0-9a-f]{8}) +([\d.]+)% (?!MATCH)', log, re.M)}
    orig, functions = Original(), load_functions()
    arity = arity_finder(orig, functions)
    units = load_units()
    starts = [u[1] for u in units]
    done = set()
    for f in PERM.glob('*.cpp') if PERM.exists() else ():
        done |= {int(m, 16) for m in re.findall(r'^\S.*?\bfn_([0-9a-f]{8})\([^\n]*[^;\n]$', f.read_text(), re.M)}
    # Variants of every candidate, one file each.
    shutil.rmtree(WORK, ignore_errors=True)                       # files of earlier versions of this tool
    shutil.rmtree(BUILD / 'obj' / WORK.relative_to(ROOT), ignore_errors=True)
    # Variants compiled in earlier runs that did not match: skipped (their
    # text, the flags and the compiler decide the result). Writing, compiling
    # and comparing ~270,000 files each run was most of a cycle.
    salt = hashlib.sha1((_headers_digest() + _compiler_digest() + ' '.join(CFLAGS)).encode()).hexdigest()
    tried_path = BUILD / 'perm_tried.txt'
    tried = set(tried_path.read_text().split()) if tried_path.exists() else set()
    skipped = 0
    todo = []
    # WKC2_PERM_ADDRS=<file of hex addresses>: only these functions (those
    # a lifter change gave new code, on a machine without perm_tried.txt).
    only_at = os.environ.get('WKC2_PERM_ADDRS')
    if only_at:
        keep = {int(x, 16) for x in Path(only_at).read_text().split()}
        misses = {a: f for a, f in misses.items() if a in keep}
    for address, fuzzy in sorted(misses.items()):
        size = functions.get(address)
        big = size and size // 4 > MAX_WORDS
        if not size or address in done or big and fuzzy < BIG_FUZZY:
            continue
        todo.append((address, bool(big)))
    # Lifting and variant generation run in a pool of workers, one per CPU:
    # it is plain Python, and serial it left all but one core idle.
    # In chunks of functions: their new variants are compiled, compared and
    # recorded before the next chunk is made (all of them at once took more
    # memory than the machine has once the limits went up).
    # Each variant with its file's flags (flags_at); flags other than CFLAGS
    # go into the tried digest, so a variant tried at plain -O2 is tried again.
    found, total = {}, 0
    with multiprocessing.Pool(JOBS, initializer=_worker_init) as pool, tried_path.open('a') as record:
        for c in range(0, len(todo), CHUNK):
            jobs, info, digests, texts, flags_of = [], {}, {}, {}, {}
            for address, _, forms in pool.imap(_forms, todo[c:c + CHUNK], chunksize=4):
                for k, (form_decls, variant, form_calls) in enumerate(forms):
                    text = file_text([], form_calls, [(address, form_decls, variant)])
                    fl = flags_at(address)
                    digest = hashlib.sha1((salt + ('' if fl == CFLAGS else ' '.join(fl)) + text).encode('utf-8')).hexdigest()[:20]
                    if digest in tried:
                        skipped += 1
                        continue
                    tried.add(digest)                    # the same text twice in one run: once
                    path = WORK / f'{address:08x}_{k}.cpp'      # a name only: compiled from memory
                    texts[path] = text
                    flags_of[path] = fl
                    jobs.append(path)
                    info[path] = (address, form_decls, variant, form_calls)
                    digests[path] = digest
            total += len(jobs)
            if not jobs:
                continue
            compiled = compile_texts(texts, flags_of)
            tasks = [(str(path), compiled[path], info[path][0]) for path in jobs if not isinstance(compiled[path], str)]
            for path, address in pool.imap(_compare, tasks, chunksize=64):
                if path is not None and address not in found:
                    found[address] = info[Path(path)]
            # Remember the variants that did not match (or did not compile):
            # the next run skips them.
            for path in jobs:
                if info[path][0] not in found:
                    record.write(digests[path] + '\n')
            record.flush()
            print(f'  {min(c + CHUNK, len(todo))}/{len(todo)} functions: {total} new variants, '
                  f'{len(found)} match', flush=True)
    print(f'{total} variants of {len(todo)} functions ({skipped} tried in earlier runs without a match)')
    print(f'{len(found)} functions match in another order')
    install(found)


def install(found):
    """Write matched forms ({address: (_, decls, code, calls)}) to src/perm/,
    grouped by unit (also used by tools/randperm.py)."""
    units = load_units()
    starts = [u[1] for u in units]
    # Group by unit; a file holds functions whose callee declarations agree
    # and that do not call each other.
    PERM.mkdir(parents=True, exist_ok=True)
    groups = defaultdict(list)
    for address, (_, decls, code, calls) in sorted(found.items()):
        i = bisect.bisect_right(starts, address) - 1
        unit = units[i][0] if i >= 0 and address < units[i][2] else 'unknown'
        groups[unit].append((address, decls, code, calls))
    for unit, items in groups.items():
        files = []                                       # [(callees, keep)]
        for address, decls, code, calls in items:
            # A file defines globals of at most one TOC slot (one section
            # anchor), merged into one object when several functions use it.
            for callees, keep in files:
                if all(callees.get(t, c) == c for t, c in calls.items()) \
                        and not any(t in {a for a, *_ in keep} for t in calls) and address not in callees \
                        and may_throw(decls, code) == may_throw(*keep[0][1:]) \
                        and len(set().union(defined_slots(decls), *(defined_slots(d) for _, d, _ in keep))) <= 1 \
                        and merge_slots(keep + [(address, decls, code)]) is not None:
                    callees.update(calls)
                    keep.append((address, decls, code))
                    break
            else:
                files.append((dict(calls), [(address, decls, code)]))
        for n, (callees, keep) in enumerate(files):
            path = PERM / f'{short_name(unit)}{"" if n == 0 else f"_{n}"}.cpp'
            if path.exists():                            # extend an earlier run's file
                path = PERM / f'{short_name(unit)}_{n}_{keep[0][0]:08x}.cpp'
            header = ['// Generated by tools/permute.py: lifted functions of unit ' + unit + ' whose',
                      '// statements needed another order to compile to the original bytes.']
            path.write_text(file_text(header, callees, merge_slots(keep)), encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
