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
   src/perm/, src/lift/ or src/game/: copies that file's declarations and the
   sibling's function, renames the address, and swaps each differing
   immediate's literal for the new value (in the function body, then in
   the whole text, then not at all);
4. compiles all candidates at once, keeps those that match exactly, and
   writes each to src/perm/<unit>_c_<address>.cpp (where lift.py, permute.py
   and randperm.py see it as done).

    python tools/clone.py            # then lift_all.sh and check.py
                                     # (permute_all.sh runs it at its end)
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
from lift import arity_finder, file_text, lift, short_name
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


def loose(words):
    """A looser shape key: memory offsets, shift and mask fields masked too."""
    key = []
    for w in words:
        op = w >> 26
        if op == 18:
            key.append(w & 0xfc000003)
        elif op in IMM_SIGNED or op in IMM_UNSIGNED or op in IMM_HIGH or 32 <= op <= 55 or op in (58, 62):
            key.append(w & 0xffff0000)
        elif op in (21, 30):
            key.append(w & 0xffe00000)
        else:
            key.append(w)
    return tuple(key)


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
    for d in ('perm', 'lift', 'game'):
        for f in sorted((ROOT / 'src' / d).glob('*.cpp')):
            text = f.read_text(encoding='utf-8', errors='replace')
            for m in re.finditer(r'^\S.*?\bfn_([0-9a-f]{8})\([^\n]*[^;\n]$', text, re.M):
                a = int(m.group(1), 16)
                if a in matched and a not in source:
                    source[a] = f
    groups, loose_groups = defaultdict(list), defaultdict(list)
    info = {}
    for a, size in functions.items():
        if size < 8 or size // 4 > P.MAX_WORDS:
            continue
        words = struct.unpack(f'>{size // 4}I', orig.read(a, size))
        key, imms = shape(words)
        info[a] = imms
        groups[key].append(a)
        loose_groups[loose(words)].append(a)
    units = load_units()
    starts = [u[1] for u in units]

    def unit_of(a):
        i = bisect.bisect_right(starts, a) - 1
        return units[i][0] if i >= 0 and a < units[i][2] else 'unknown'

    parsed = {}

    def template_text(a, b):
        """The declarations of a's file and a's function, renamed for b."""
        f = source[a]
        if f not in parsed:
            parsed[f] = items(f.read_text(encoding='utf-8', errors='replace'))
        if not parsed[f]:
            return None
        head, its = parsed[f]
        ha, hb = f'{a:08x}', f'{b:08x}'
        fn = [t for t in its if DEF.match(t) and DEF.match(t).group(1) == ha and not t.rstrip().endswith(');')]
        if len(fn) != 1:
            return None
        decl = [t for t in its if not (DEF.match(t) and not t.rstrip().endswith(');')) and f'fn_{hb}(' not in t]
        return (head.replace('tools/permute.py', 'tools/clone.py') + 'extern "C" {\n\n'
                + '\n\n'.join(decl + [fn[0]]) + '\n\n}\n').replace(ha, hb)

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
    # Second pass: siblings whose shapes differ in memory offsets and shift
    # or mask fields too (other struct fields, other element sizes). Both
    # are lifted; when the two lifts have the same tokens apart from some
    # (f_a4 for f_a8, pad_0[164] for pad_0[168], 10 for 11), each such
    # token of the sibling's matched source is swapped for the target's.
    arity = arity_finder(orig, functions)
    lifted = {}

    def lifted_text(a):
        if a not in lifted:
            size = functions[a]
            try:
                r = lift(a, struct.unpack(f'>{size // 4}I', orig.read(a, size)), arity)
            except Exception:
                r = None
            lifted[a] = file_text([], r[2], [(a, r[0], r[1])]) if r else None
        return lifted[a]

    def frame(a):
        """The stack frame size of a's first stdu r1,-N(r1), else 0."""
        size = functions[a]
        for w in struct.unpack(f'>{min(size, 64) // 4}I', orig.read(a, min(size, 64))):
            if w & 0xffff0003 == 0xf8210001:
                return -((w & 0xfffc) - (0x10000 if w & 0x8000 else 0))
        return 0

    TOK = re.compile(r'\w+|[^\w\s]')
    tried = {b for b, _, _ in cands.values()}
    n_loose = 0
    for key, members in loose_groups.items():
        temps = [a for a in members if a in source]
        targets = [a for a in members if a not in matched and a not in defined and a not in tried]
        if not temps or not targets:
            continue
        for b in targets:
            temps.sort(key=lambda a: abs(a - b))
            tb_text = lifted_text(b)
            if not tb_text:
                continue
            n_loose += 1
            for a in temps[:MAX_PER_TARGET]:
                ta_text = lifted_text(a)
                if not ta_text:
                    continue
                ha, hb = f'{a:08x}', f'{b:08x}'
                ta, tb = TOK.findall(ta_text.replace(ha, hb)), TOK.findall(tb_text)
                if len(ta) != len(tb):
                    continue
                tmap, ok = {}, True
                for x, y in zip(ta, tb):          # each token one way everywhere
                    if tmap.get(x, y) != y or x != y and not re.fullmatch(r'\w+', x):
                        ok = False
                        break
                    tmap[x] = y
                tmap = {x: y for x, y in tmap.items() if x != y}
                if not ok or not tmap and frame(a) == frame(b):
                    continue
                piece = template_text(a, b)
                if piece is None:
                    continue
                # Element arrays (lift's marr_ structs): a field further into
                # the element is the same pad and element with d bytes before
                # the field (not a bigger pad: GCC would fold it into the addi).
                for x, y in [(x, y) for x, y in tmap.items() if x.isdigit() and y.isdigit() and int(y) > int(x)]:
                    d = int(y) - int(x)
                    marr = re.compile(r'(struct marr_' + hb + r'_\d+ \{ char pad\[\d+\]; struct \{ )(\w+) v; char rest\[(\d+)\]; (\} arr\[1\]; \};)')
                    if not marr.search(piece):
                        continue
                    alt = marr.sub(lambda m: (f'{m.group(1)}char x_[{d}]; {m.group(2)} v; char rest[{int(m.group(3)) - d}]; {m.group(4)}'
                                              if int(m.group(3)) >= d else m.group(0)), piece)
                    sub_map = {k: v for k, v in tmap.items() if k != x}
                    text = re.sub(r'\w+', lambda m: sub_map.get(m.group(0), m.group(0)), alt)
                    path = WORK / f't_{hb}_{ha}_m{d}.cpp'
                    path.write_text(text)
                    texts[path] = text
                    flags_of[path] = P.flags_at(b)
                    cands[path] = (b, a, source[a])
                text = re.sub(r'\w+', lambda m: tmap.get(m.group(0), m.group(0)), piece)
                path = WORK / f't_{hb}_{ha}.cpp'
                path.write_text(text)
                texts[path] = text
                flags_of[path] = P.flags_at(b)
                cands[path] = (b, a, source[a])
                # A bigger stack frame (stdu) with the same code: the local
                # struct l is bigger (unused room at its end).
                d = frame(b) - frame(a)
                lre = re.compile(r'(struct unk_' + hb + r'_l \{\n(?:    [^\n]*\n)*?)(\};)')
                are = re.compile(r'(\n    char l\[)(\d+)(\])')
                alts = []
                if d > 0 and d % 4 == 0 and lre.search(text):
                    alts.append((d, lre.sub(lambda m: f'{m.group(1)}    u32 pad_frame[{d // 4}];\n{m.group(2)}', text, count=1)))
                elif d and are.search(text):
                    # A char array local (its size from the target's own
                    # lift, which may be short of the original's frame):
                    # a few sizes longer.
                    alts += [(k, are.sub(lambda m: f'{m.group(1)}{int(m.group(2)) + k}{m.group(3)}', text, count=1))
                             for k in (8, 16, 24, 32)]
                for k, alt in alts:
                    path = WORK / f't_{hb}_{ha}_f{k}.cpp'
                    path.write_text(alt)
                    texts[path] = alt
                    flags_of[path] = P.flags_at(b)
                    cands[path] = (b, a, source[a])
    print(f"{n_loose} more with a sibling of a looser shape, {len(cands)} candidates in all")
    if not cands:
        print('0 written')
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
    print(f'{0 if dry else len(won)} written')


if __name__ == '__main__':
    main()
