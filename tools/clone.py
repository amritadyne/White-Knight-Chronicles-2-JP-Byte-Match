"""Match functions by copying the source of a matched sibling.

Template code (and code written by macro) leaves many functions whose
instructions are the same as another's apart from call targets, TOC
offsets and a few immediates (`li r4,10` in one, `li r4,11` in the next).
When one of them matches (lifted, permuted or found by randperm.py), its
source is the source of the others too, with the address in its names and
those constants changed. This tool:

1. reads build/check.log for what matches, and the original's words;
2. groups functions by shape: every word, with `bl` targets, TOC-relative
   offsets and the immediates of li/addi/cmpwi/cmplwi/mulli/subfic/ori/andi
   masked;
3. for each unmatched function with a matched sibling whose source is in
   src/perm/ or src/lift/: copies that file's declarations and the
   sibling's function, renames the address, and swaps each differing
   immediate's literal for the new value (in the function body, then in
   the whole text, then not at all);
4. compiles all candidates at once, keeps those that match exactly, and
   writes each to src/perm/<unit>_c_<address>.cpp (where lift.py, permute.py
   and randperm.py see it as done).

    python tools/clone.py            # then lift_all.sh and check.py
    python tools/clone.py -n         # report only, write nothing

It is a pipeline (it writes src/perm/): not alongside another one.
"""
import bisect
import re
import shutil
import struct
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import compare, compile_all, reloc_masks
from common import ROOT, Object, Original, load_functions, load_units
from lift import short_name
import permute as P

WORK = ROOT / 'build' / 'clone'
PERM = ROOT / 'src' / 'perm'
IMM_SIGNED = {14, 7, 8, 11}         # addi/li, mulli, subfic, cmpwi
IMM_UNSIGNED = {10, 24, 26, 28}     # cmplwi, ori, xori, andi.
IMM_HIGH = {15, 25, 27, 29}         # addis/lis, oris, xoris, andis.: high halves of 32-bit constants
MAX_PER_TARGET = 3                  # templates tried per unmatched function


def shape(words):
    """The key of a function's shape, and its immediates by position."""
    key, imms = [], {}
    for i, w in enumerate(words):
        op = w >> 26
        ra = (w >> 16) & 31
        if op == 18:                                    # b/bl: target is a relocation
            key.append(w & 0xfc000003)
        elif op in IMM_SIGNED or op in IMM_UNSIGNED:
            key.append(w & 0xffff0000)
            v = w & 0xffff
            if op in IMM_SIGNED and v & 0x8000:
                v -= 0x10000
            imms[i] = (op, ra, v)
        elif op in (32, 33, 34, 35, 40, 41, 42, 43, 48, 49, 50, 51, 58, 15) and ra == 2:
            key.append(w & 0xffff0000)                  # TOC-relative: a relocation
        elif op in IMM_HIGH:
            key.append(w & 0xffff0000)
            imms[i] = (op, ra, w & 0xffff)
        else:
            key.append(w)
    return tuple(key), imms


INT = re.compile(r'(?<![\w.])(-?)(0x[0-9a-fA-F]+|\d+)(?![\w.])')


def swap(text, pairs):
    """text with each integer literal equal to an old value replaced by the new one."""
    def sub(m):
        v = int(m.group(2), 0) * (-1 if m.group(1) else 1)
        if v in pairs:
            n = pairs[v]
            return hex(n) if m.group(2).startswith('0x') and n >= 0 else str(n)
        return m.group(0)
    return INT.sub(sub, text)


def items(text):
    """(header, [top-level items inside extern "C"], footer) of a generated file."""
    head, sep, body = text.partition('extern "C" {\n')
    if not sep:
        return None
    body = body.rstrip()
    if body.endswith('}'):
        body = body[:-1]
    out, cur, depth = [], [], 0
    for line in body.split('\n'):
        if not cur and not line.strip():
            continue
        cur.append(line)
        depth += line.count('{') - line.count('}')
        if depth <= 0 and (line.rstrip().endswith((';', '}')) or not line.strip()):
            out.append('\n'.join(cur))
            cur, depth = [], 0
    if cur:
        out.append('\n'.join(cur))
    return head, out


DEF = re.compile(r'^\S.*?\bfn_([0-9a-f]{8})\(')


def main():
    dry = '-n' in sys.argv
    log = (ROOT / 'build' / 'check.log').read_text(encoding='utf-8', errors='replace')
    matched = {int(a, 16) for a in re.findall(r'^([0-9a-f]{8}) +100\.00% MATCH', log, re.M)}
    orig, functions = Original(), load_functions()
    # Defined anywhere (not to be written again).
    defined = set()
    for src in (ROOT / 'src').rglob('*.c*'):
        if 'lift' in src.parts:
            continue
        for line in src.read_text(encoding='utf-8', errors='replace').splitlines():
            m = DEF.match(line)
            if m and not line.rstrip().endswith(');'):
                defined.add(int(m.group(1), 16))
    # Templates: matched functions whose source is a generated file.
    source = {}
    for d in ('perm', 'lift'):
        for f in sorted((ROOT / 'src' / d).glob('*.cpp')):
            text = f.read_text(encoding='utf-8', errors='replace')
            for m in re.finditer(r'^\S.*?\bfn_([0-9a-f]{8})\([^\n]*[^;\n]$', text, re.M):
                a = int(m.group(1), 16)
                if a in matched and a not in source:
                    source[a] = f
    groups = defaultdict(list)
    info = {}
    for a, size in functions.items():
        if size < 8 or size // 4 > P.MAX_WORDS:
            continue
        key, imms = shape(struct.unpack(f'>{size // 4}I', orig.read(a, size)))
        info[a] = imms
        groups[key].append(a)
    units = load_units()
    starts = [u[1] for u in units]

    def unit_of(a):
        i = bisect.bisect_right(starts, a) - 1
        return units[i][0] if i >= 0 and a < units[i][2] else 'unknown'

    parsed = {}
    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)
    cands, flags_of, texts = {}, {}, {}
    n_targets = 0
    for key, members in groups.items():
        temps = [a for a in members if a in source]
        targets = [a for a in members if a not in matched and a not in defined]
        if not temps or not targets:
            continue
        for b in targets:
            # Nearest templates first (same unit, same file, most alike).
            temps.sort(key=lambda a: abs(a - b))
            n_targets += 1
            for a in temps[:MAX_PER_TARGET]:
                pairs = {}
                ok = True
                ia, ib = info[a], info[b]
                for i, (op, ra, va) in ia.items():
                    vb = ib[i][2]
                    if va != vb and op not in IMM_HIGH:
                        if pairs.get(va, vb) != vb:
                            ok = False
                        pairs[va] = vb
                    if op in IMM_HIGH and (va != vb or any(ia[j][2] != ib[j][2] for j in range(i + 1, i + 5) if j in ia)):
                        # A 32-bit constant: this high half with a low half in
                        # the next few instructions (lis+addi/ori, xoris+cmplwi).
                        for j in range(i + 1, i + 5):
                            if j in ia and ia[j][0] not in IMM_HIGH:
                                la, lb = ia[j][2], ib[j][2]
                                if op == 27:            # xoris then cmplwi/xori: x == hi<<16 ^ lo
                                    combos = (((va << 16) ^ (la & 0xffffffff), (vb << 16) ^ (lb & 0xffffffff)),)   # lo sign-extended (cmpwi)
                                elif op == 25:          # oris with ori
                                    combos = (((va << 16) | (la & 0xffff), (vb << 16) | (lb & 0xffff)),)
                                else:                   # lis with addi/ori
                                    combos = (((va << 16) + la, (vb << 16) + lb), ((va << 16) | (la & 0xffff), (vb << 16) | (lb & 0xffff)))
                                for x, y in combos:
                                    x, y = x & 0xffffffff, y & 0xffffffff
                                    if x != y:
                                        pairs.setdefault(x, y)
                                        sx = x - (1 << 32) if x & 0x80000000 else x
                                        pairs.setdefault(sx, y - (1 << 32) if y & 0x80000000 else y)
                        if va != vb:
                            pairs.setdefault(va << 16, vb << 16)
                if not ok:
                    continue
                f = source[a]
                if f not in parsed:
                    parsed[f] = items(f.read_text(encoding='utf-8', errors='replace'))
                if not parsed[f]:
                    continue
                head, its = parsed[f]
                ha, hb = f'{a:08x}', f'{b:08x}'
                fn = [t for t in its if DEF.match(t) and DEF.match(t).group(1) == ha and not t.rstrip().endswith(');')]
                if len(fn) != 1:
                    continue
                decl = [t for t in its if not (DEF.match(t) and not t.rstrip().endswith(');'))]
                decl = [t for t in decl if f'fn_{hb}(' not in t]
                fbody = fn[0]
                forms = [(decl, fbody)]
                if pairs:
                    forms = [(decl, swap(fbody, pairs)), ([swap(t, pairs) for t in decl], swap(fbody, pairs)),
                             (decl, fbody)]
                for j, (dl, body) in enumerate(forms):
                    text = (head.replace('tools/permute.py', 'tools/clone.py') + 'extern "C" {\n\n'
                            + '\n\n'.join(dl + [body]) + '\n\n}\n').replace(ha, hb)
                    path = WORK / f'c_{hb}_{ha}_{j}.cpp'
                    path.write_text(text)
                    texts[path] = text
                    flags_of[path] = P.flags_at(b)
                    cands[path] = (b, a, f)
    print(f'{n_targets} unmatched functions with a matched sibling, {len(cands)} candidates')
    if not cands:
        return
    results = compile_all(list(cands), flags_of=flags_of, texts=texts, remember=False)
    won = {}
    for path, obj_path in results.items():
        if isinstance(obj_path, str) or path not in cands:
            continue
        b, a, f = cands[path]
        if b in won:
            continue
        obj = Object(obj_path)
        for name, section, start, size in obj.functions():
            if name == f'.fn_{b:08x}':
                ours = obj.section_bytes(section)[start:start + size]
                fuzzy, exact = compare(ours, orig.read(b, functions[b]), reloc_masks(obj, section, start, size))
                if exact:
                    won[b] = (path, a, f)
    print(f'{len(won)} match')
    for b, (path, a, f) in sorted(won.items()):
        print(f'  {b:08x} from {a:08x} ({f.relative_to(ROOT)})')
        if not dry:
            text = path.read_text()
            text = re.sub(r'^// Generated by[^\n]*\n(//[^\n]*\n)*',
                          f'// Generated by tools/clone.py from fn_{a:08x} ({f.relative_to(ROOT).as_posix()}):\n'
                          f'// a function of the same shape, with its address and constants changed.\n', text, count=1)
            (PERM / f'{short_name(unit_of(b))}_c_{b:08x}.cpp').write_text(text)


if __name__ == '__main__':
    main()
