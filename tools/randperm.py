"""Random-mutation permuter (in the style of decomp-permuter) for lifted
near-misses: start from the lifted source, apply 1-3 random mutations to the
current best form of each function, compile, score by an instruction-level
distance to the original and keep the candidate when it is no worse (equal
scores are taken with some probability, so the search drifts). Stops a
function at an exact match and writes it to src/perm/ the way
tools/permute.py does, so the normal pipeline (lift_all.sh, check.py) picks
it up.

    python tools/randperm.py [build/check_unpruned.log]

The log must list near-misses of unpruned lifter output, the one
tools/permute_all.sh writes (build/check_unpruned.log, the default).

Environment:
    WKC2_JOBS        worker processes and compiler processes (default: all cores)
    WKC2_RAND_HOURS  time budget in hours (default 8); the run saves and stops then
    WKC2_RAND_SEED   random seed (default: taken from the clock, printed)
    WKC2_RAND_MIN    lowest fuzzy percent taken from the log (default 60)
    WKC2_RAND_LIMIT  at most this many functions, the closest first (default: all)
    WKC2_RAND_ADDRS  only these functions: a file of hex addresses or a comma list
    WKC2_RAND_BATCH  candidates per function per round (default: enough to fill the cores)
    WKC2_RAND_FRESH  1: ignore the saved state and start again
    WKC2_RAND_STALL  rounds without a better score before a function starts
                     again from its lifted form (default 150; 0: never)

State is kept in build/randperm/state.pkl (every two minutes and on exit): run the same
command again to resume (the seed and the functions' current forms carry
over). Score progress goes to build/randperm/log.txt; matches are also
listed in build/randperm/matches.txt.
"""
import hashlib
import math
import multiprocessing
import os
import pickle
import random
import re
import struct
import sys
import time
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import permute as P
from check import NOP, TOC_RESTORE, _compiler_digest, _headers_digest, compare, compile_texts, reloc_masks
from common import BUILD, CFLAGS, JOBS, Object, Original, load_functions
from lift import file_text, lift

OUT = BUILD / 'randperm'
STATE = OUT / 'state.pkl'
HOURS = float(os.environ.get('WKC2_RAND_HOURS') or 8)
MIN_FUZZY = float(os.environ.get('WKC2_RAND_MIN') or 60)
LIMIT = int(os.environ.get('WKC2_RAND_LIMIT') or 0)
BATCH = int(os.environ.get('WKC2_RAND_BATCH') or 0)
EQUAL_ACCEPT = 0.3        # probability of moving to an equally good candidate
MAX_TRIED = 50000         # remembered candidate digests per function
STALL = int(os.environ.get('WKC2_RAND_STALL') or 150)
DECL_RATE = 0.12          # share of candidates that change a member type instead of the code
_W = P._W


# ---------------------------------------------------------------- scoring

def _tokens(words, masks):
    """Instruction words with relocated fields, branch displacements and TOC
    offsets masked, and (shape) the opcodes alone."""
    full, shape = [], []
    for i, w in enumerate(words):
        w &= ~masks.get(4 * i, (0, None))[0]
        op = w >> 26
        if w == TOC_RESTORE:
            w = NOP
        elif op == 18:                                    # b / bl
            w &= 0xfc000003
        elif op == 16:                                    # bc: keep BO, BI
            w &= 0xffff0003
        elif op in (14, 15, 32, 34, 36, 38, 40, 42, 44, 48, 50, 52, 54, 58, 62) and (w >> 16) & 31 == 2:
            w &= 0xffff0000                               # TOC-relative
        full.append(w)
        shape.append(op << 10 | ((w >> 1) & 0x3ff) if op in (19, 30, 31, 59, 63) else op)
    return full, shape


def _distance(a, b):
    m = sum(x.size for x in SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())
    return len(a) + len(b) - 2 * m


def score(ours, orig, masks):
    """(distance, fuzzy percent, exact): 0 only for an exact match."""
    fuzzy, exact = compare(ours, orig, masks)
    if exact:
        return 0, 100.0, True
    a = _tokens(struct.unpack(f'>{len(ours) // 4}I', ours), masks)
    b = _tokens(struct.unpack(f'>{len(orig) // 4}I', orig), {})
    d = 3 * _distance(a[1], b[1]) + _distance(a[0], b[0])
    # Positional differences break ties (a register differing at one place).
    return max(1, 4 * d + round((100.0 - fuzzy) / 10)), fuzzy, False


def _score_task(task):
    name, obj_bytes, address = task
    path = OUT / f'obj_{os.getpid()}.o'
    path.write_bytes(obj_bytes)
    obj = Object(path)
    for fname, section, start, size in obj.functions():
        if fname == f'.fn_{address:08x}':
            ours = obj.section_bytes(section)[start:start + size]
            orig = _W['orig'].read(address, _W['functions'][address])
            return name, score(ours, orig, reloc_masks(obj, section, start, size))
    return name, None


# ---------------------------------------------------------------- mutations

SIMPLE = re.compile(r'^( +)(?!return\b|if\b|for\b|while\b|do\b|switch\b|case\b|default\b|goto\b|break\b|continue\b)[^\s}].*;$')
DECL_LINE = re.compile(r'^    ((?:unsigned |signed )?[A-Za-z_]\w*\*?) (\w+);$')
CAST = re.compile(r'\((u32|int|s32|u16|s16|short|u8|s8|char|u64|s64)\)\(')
CAST_GROUPS = {'u32': ('int', 'u16', 's16', 'u8', 's8'), 'int': ('u32', 's16', 'u16', 's8', 'u8'), 's32': ('u32', 'int'),
               'u16': ('s16', 'u32', 'int'), 's16': ('u16', 'int', 'u32'), 'short': ('u16', 'int'),
               'u8': ('s8', 'u32', 'int'), 's8': ('u8', 'int', 'u32'), 'char': ('u8', 's8'),
               'u64': ('s64', 'u32'), 's64': ('u64', 'int')}
DECL_TYPES = ('int', 'u32', 's16', 'u16', 's8', 'u8', 'u64', 's64')
OPERAND = re.compile(r'(?:\(&\w+\)|\b[atv]\d+)->f_[0-9a-f]+|\((?:u32|int|u16|s16|u8|s8|u64|s64|float|double)\)\((?:[^()]|\([^()]*\))*\)')
IDENT = r'(?<![\w.>])%s(?!\w)'


def _block_ok(lines, i, j):
    """Lines i..j lie in one block: no braces in between, same indent."""
    lo, hi = min(i, j), max(i, j)
    ind = len(lines[i]) - len(lines[i].lstrip())
    for k in range(lo, hi + 1):
        s = lines[k]
        if '{' in s or '}' in s or not SIMPLE.match(s) or len(s) - len(s.lstrip()) != ind:
            return False
    return True


def m_swap(code, rng):
    lines = code.split('\n')
    idx = [i for i in range(1, len(lines) - 2) if _block_ok(lines, i, i + 1)]
    if not idx:
        return None
    i = rng.choice(idx)
    lines[i], lines[i + 1] = lines[i + 1], lines[i]
    return '\n'.join(lines)


def m_move(code, rng):
    lines = code.split('\n')
    idx = [i for i in range(1, len(lines) - 1) if SIMPLE.match(lines[i])]
    if not idx:
        return None
    i = rng.choice(idx)
    d = rng.choice((-3, -2, 2, 3, -4, 4))
    j = i + d
    if not 1 <= j < len(lines) - 1 or not _block_ok(lines, i, j):
        return None
    line = lines.pop(i)
    lines.insert(j, line)
    return '\n'.join(lines)


def m_cast(code, rng):
    hits = list(CAST.finditer(code))
    hits = [h for h in hits if code.rfind('\n', 0, h.start()) > 0]     # not in the signature
    if not hits:
        return None
    h = rng.choice(hits)
    new = rng.choice(CAST_GROUPS[h.group(1)])
    return code[:h.start(1)] + new + code[h.end(1):]


def m_decl_type(code, rng):
    lines = code.split('\n')
    idx = [i for i in range(1, len(lines)) if (m := DECL_LINE.match(lines[i])) and m.group(1) in DECL_TYPES]
    if not idx:
        return None
    i = rng.choice(idx)
    m = DECL_LINE.match(lines[i])
    lines[i] = f'    {rng.choice([t for t in DECL_TYPES if t != m.group(1)])} {m.group(2)};'
    return '\n'.join(lines)


def m_add_temp(code, rng):
    lines = code.split('\n')
    cands = []
    for i in range(1, len(lines) - 1):
        s = lines[i]
        st = s.lstrip()
        if st.startswith(('}', 'for ', 'while ', 'do ', 'case ', 'default', 'else')) or s.endswith(':') or DECL_LINE.match(s):
            continue
        lhs = s.find(' = ') if SIMPLE.match(s) else -1
        for m in OPERAND.finditer(s):
            if m.start() > lhs:
                cands.append((i, m))
    if not cands:
        return None
    i, m = rng.choice(cands)
    names = set(re.findall(r'\br_(\d+)\b', code))
    n = 0
    while str(n) in names:
        n += 1
    s = lines[i]
    ind = s[:len(s) - len(s.lstrip())]
    e = m.group(0)
    lines[i] = s[:m.start()] + f'r_{n}' + s[m.end():]
    lines.insert(i, f'{ind}__typeof__({e}) r_{n} = {e};')
    return '\n'.join(lines)


def m_inline_var(code, rng):
    """A variable assigned once and read once: its value written at the read."""
    lines = code.split('\n')
    cands = []
    for i in range(1, len(lines) - 1):
        m = re.match(r'^( +)(?:__typeof__\(.*\) |(?:u|s)\d+ |int )?(\w+) = (.*);$', lines[i])
        if not m or not re.match(r'^[a-z]_?\d+$', m.group(2)):
            continue
        v = m.group(2)
        uses = [k for k in range(1, len(lines)) if re.search(IDENT % v, lines[k])]
        if len(uses) - (1 if DECL_LINE.match(lines[uses[0]]) else 0) == 2 and uses[-1] > i \
                and len(re.findall(IDENT % v, lines[uses[-1]])) == 1 and v not in m.group(3):
            cands.append((i, v, m.group(3), uses))
    if not cands:
        return None
    i, v, e, uses = rng.choice(cands)
    k = uses[-1]
    lines[k] = re.sub(IDENT % v, lambda _: f'({e})', lines[k])
    drop = {i} | {u for u in uses if DECL_LINE.match(lines[u])}
    return '\n'.join(s for n, s in enumerate(lines) if n not in drop)


def m_init_decl(code, rng):
    """A declaration merged with the variable's first top-level assignment."""
    lines = code.split('\n')
    cands = []
    for i in range(1, len(lines)):
        m = DECL_LINE.match(lines[i])
        if not m:
            continue
        v = m.group(2)
        for k in range(i + 1, len(lines) - 1):
            if re.search(IDENT % v, lines[k]):
                if lines[k].startswith(f'    {v} = ') and lines[k].endswith(';'):
                    cands.append((i, k, m.group(1)))
                break
    if not cands:
        return None
    i, k, ty = rng.choice(cands)
    lines[k] = f'    {ty} {lines[k][4:]}'
    del lines[i]
    return '\n'.join(lines)


def m_merge_decls(code, rng):
    lines = code.split('\n')
    idx = [i for i in range(1, len(lines) - 1) if (a := DECL_LINE.match(lines[i])) and (b := DECL_LINE.match(lines[i + 1]))
           and a.group(1) == b.group(1) and not a.group(1).endswith('*')]
    if idx:
        i = rng.choice(idx)
        a, b = DECL_LINE.match(lines[i]), DECL_LINE.match(lines[i + 1])
        lines[i:i + 2] = [f'    {a.group(1)} {a.group(2)}, {b.group(2)};']
        return '\n'.join(lines)
    # the other way: split "T a, b;"
    idx = [i for i in range(1, len(lines)) if re.match(r'^    \w+ \w+(, \w+)+;$', lines[i])]
    if not idx:
        return None
    i = rng.choice(idx)
    ty, rest = lines[i][4:-1].split(' ', 1)
    lines[i:i + 1] = [f'    {ty} {v};' for v in rest.split(', ')]
    return '\n'.join(lines)


# Whole-function forms of tools/permute.py taking (code), returning [code].
FORMS = ['reorders', 'flips', 'tail_flips', 'swaps', 'merge_ors', 'pointer_tests', 'pointer_compares', 'hoist_args', 'hoist_args_b',
         'hoist_loads', 'sorted_stores', 'store_swaps', 'fma_swaps', 'voided', 'wide_ops', 'xor_compares',
         'switch_types', 'return_types', 'branch_returns', 'shared_returns', 'memsets', 'word_memsets',
         'uint_params', 'int_params', 'nested_calls', 'vec_temps', 'abs_selects', 'magic_divides', 'expect_tests',
         'char_params', 'store_flags', 'bool_bytes', 'member_helpers', 'cheap_variants']
FORMS = [getattr(P, f) for f in FORMS if callable(getattr(P, f, None))]


def m_form(code, rng):
    f = rng.choice(FORMS)
    try:
        out = f(code)
    except Exception:
        return None
    out = [v for v in (out or ()) if isinstance(v, str) and v != code]
    return rng.choice(out) if out else None


MUTATIONS = [(m_swap, 6), (m_move, 4), (m_form, 6), (m_cast, 4), (m_decl_type, 2), (m_add_temp, 3),
             (m_inline_var, 2), (m_init_decl, 1), (m_merge_decls, 1)]


# Member types of the declared structs, within one size (the layout stays):
# signedness and pointer-ness of a member change the loads and compares
# GCC picks, as the casts in the code do.
MEMBER_TYPES = [('u32', 'int', 'void*'), ('u16', 's16'), ('u8', 's8', 'char'), ('u64', 's64')]
MEMBER_LINE = re.compile(r'^    (u32|int|void\*|u16|s16|u8|s8|char|u64|s64) (f_[0-9a-f]+)(\[\d+\])?;$', re.M)


def m_member_type(decls, rng):
    """decls with one struct member's type changed to another of its size,
    or None."""
    spots = [(k, m) for k, d in enumerate(decls) if d.startswith('struct ') and '{' in d
             for m in MEMBER_LINE.finditer(d)]
    if not spots:
        return None
    k, m = rng.choice(spots)
    group = next(g for g in MEMBER_TYPES if m.group(1) in g)
    new = rng.choice([t for t in group if t != m.group(1)])
    d = decls[k]
    out = list(decls)
    out[k] = d[:m.start(1)] + new + d[m.end(1):]
    return out


def mutate(code, rng):
    fns, weights = zip(*MUTATIONS)
    n = rng.choice((1, 1, 1, 2, 2, 3))
    out = code
    for _ in range(n):
        for _ in range(8):
            v = rng.choices(fns, weights)[0](out, rng)
            if v is not None and v != out:
                out = v
                break
    return out if out != code else None


def _mutate_task(item):
    """[(decls, code)] candidates: mostly code mutations, some member types."""
    address, decls, code, seed, count = item
    rng = random.Random(seed)
    out, seen = [], set()
    for _ in range(count * 4):
        if rng.random() < DECL_RATE:
            d = m_member_type(decls, rng)
            v = (d, code) if d is not None else None
        else:
            c = mutate(code, rng)
            v = (decls, c) if c is not None else None
        if v is not None and str(v) not in seen:
            seen.add(str(v))
            out.append(v)
            if len(out) == count:
                break
    return address, out


def _lift_task(address):
    size = _W['functions'][address]
    return address, lift(address, struct.unpack(f'>{size // 4}I', _W['orig'].read(address, size)), _W['arity'])


# ---------------------------------------------------------------- driver

def _addresses(log_path, functions):
    only = os.environ.get('WKC2_RAND_ADDRS')
    if only:
        text = Path(only).read_text() if Path(only).is_file() else only.replace(',', ' ')
        return [int(x, 16) for x in text.split()]
    log = Path(log_path).read_text(encoding='utf-8', errors='replace')
    misses = {int(m.group(1), 16): float(m.group(2))
              for m in re.finditer(r'^([0-9a-f]{8}) +([\d.]+)% (?!MATCH)', log, re.M)}
    done = set()
    for f in P.PERM.glob('*.cpp') if P.PERM.exists() else ():
        done |= {int(m, 16) for m in re.findall(r'^\S.*?\bfn_([0-9a-f]{8})\([^\n]*[^;\n]$', f.read_text(), re.M)}
    todo = [a for a, f in misses.items() if f >= MIN_FUZZY and a not in done
            and functions.get(a) and functions[a] // 4 <= P.MAX_WORDS]
    todo.sort(key=lambda a: -misses[a])
    return todo[:LIMIT] if LIMIT else todo


def _text(address, decls, code, calls):
    return file_text([], calls, [(address, decls, code)])


def _evaluate(pool, items):
    """items: {name: (address, text)} -> {name: (distance, fuzzy, exact) or None}"""
    # Each function with the flags its src/perm file gets (permute.flags_at:
    # the Havok units -fno-strict-aliasing), as it is built once installed.
    compiled = compile_texts({n: t for n, (_, t) in items.items()},
                             {n: P.flags_at(a) for n, (a, _) in items.items()})
    tasks = [(n, compiled[n], items[n][0]) for n in items if not isinstance(compiled[n], str)]
    out = {n: None for n in items}
    for n, r in pool.imap_unordered(_score_task, tasks, chunksize=8):
        out[n] = r
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    log_path = sys.argv[1] if len(sys.argv) > 1 else BUILD / 'check_unpruned.log'
    salt = hashlib.sha1((_headers_digest() + _compiler_digest() + ' '.join(CFLAGS)).encode()).hexdigest()
    state = None
    if STATE.exists() and os.environ.get('WKC2_RAND_FRESH') != '1':
        state = pickle.loads(STATE.read_bytes())
        if state.get('salt') != salt:
            print('compiler, headers or flags changed: starting again')
            state = None
    seed = int(os.environ['WKC2_RAND_SEED']) if os.environ.get('WKC2_RAND_SEED') else \
        (state['seed'] if state else int(time.time()))
    rng = random.Random(seed ^ (state['round'] if state else 0))
    functions = load_functions()
    logf = (OUT / 'log.txt').open('a', encoding='utf-8')

    def note(msg):
        line = f'{time.strftime("%Y-%m-%d %H:%M:%S")} {msg}'
        print(line, flush=True)
        logf.write(line + '\n')
        logf.flush()

    with multiprocessing.Pool(JOBS, initializer=P._worker_init) as pool:
        if state is None:
            todo = _addresses(log_path, functions)
            state = {'salt': salt, 'seed': seed, 'round': 0, 'elapsed': 0.0, 'funcs': {}, 'unit_flags': True}
            lifted = {}
            for address, r in pool.imap_unordered(_lift_task, todo, chunksize=4):
                if r is not None:
                    lifted[address] = r
            items = {f'{a:08x}': (a, _text(a, *lifted[a])) for a in lifted}
            scores = _evaluate(pool, items)
            for a, (decls, code, calls) in lifted.items():
                s = scores[f'{a:08x}']
                if s is None:
                    continue
                state['funcs'][a] = {'decls': decls, 'code': code, 'calls': calls, 'score': s[0], 'fuzzy': s[1],
                                     'start': s[0], 'start_fuzzy': s[1], 'matched': s[2], 'tried': set(), 'rounds': 0,
                                     'start_decls': decls, 'start_code': code, 'last_better': 0}
            note(f'start seed={seed}: {len(state["funcs"])} functions of {len(todo)} '
                 f'(min {MIN_FUZZY}%), {sum(f["matched"] for f in state["funcs"].values())} match as lifted')
        else:
            note(f'resume seed={seed} round {state["round"]}: {len(state["funcs"])} functions, '
                 f'{sum(f["matched"] for f in state["funcs"].values())} matched')
        funcs = state['funcs']
        # A state saved before per-unit flags scored every function at
        # CFLAGS: score the current and start forms of the others again.
        if not state.get('unit_flags'):
            redo = [a for a, f in funcs.items() if not f['matched'] and P.flags_at(a) != CFLAGS]
            items = {}
            for a in redo:
                f = funcs[a]
                items[f'{a:08x}'] = (a, _text(a, f['decls'], f['code'], f['calls']))
                if 'start_code' in f:
                    items[f'{a:08x}_s'] = (a, _text(a, f['start_decls'], f['start_code'], f['calls']))
            scores = _evaluate(pool, items) if items else {}
            for a in redo:
                f, s, s0 = funcs[a], scores.get(f'{a:08x}'), scores.get(f'{a:08x}_s')
                if s is not None:
                    f.update(score=s[0], fuzzy=s[1], matched=s[2])
                if s0 is not None:
                    f.update(start=s0[0], start_fuzzy=s0[1])
            state['unit_flags'] = True
            if redo:
                note(f'{len(redo)} functions scored again with their units\' flags')
        # A state saved before restarts existed has no start forms: lift again.
        old = [a for a, f in funcs.items() if 'start_code' not in f and not f['matched']]
        if old and STALL:
            for address, r in pool.imap_unordered(_lift_task, old, chunksize=4):
                f = funcs[address]
                if r is not None:
                    f['start_decls'], f['start_code'] = r[0], r[1]
                f.setdefault('last_better', f['rounds'])
        budget = HOURS * 3600
        start = time.time()
        installed = set()
        saved = time.time()
        try:
            while True:
                active = [a for a, f in funcs.items() if not f['matched']]
                elapsed = state['elapsed'] + time.time() - start
                if not active or elapsed >= budget:
                    break
                per = BATCH or max(4, math.ceil(JOBS * 48 / len(active)))
                # Stalled functions start again from the lifted form (the
                # candidates tried stay remembered, so the walk goes elsewhere).
                for a in active:
                    f = funcs[a]
                    if STALL and 'start_code' in f and f['rounds'] - f.get('last_better', 0) >= STALL \
                            and (f['code'], f['decls']) != (f['start_code'], f['start_decls']):
                        f.update(code=f['start_code'], decls=f['start_decls'], score=f['start'],
                                 fuzzy=f['start_fuzzy'], last_better=f['rounds'])
                        f['restarts'] = f.get('restarts', 0) + 1
                jobs = [(a, funcs[a]['decls'], funcs[a]['code'], rng.getrandbits(63), per) for a in active]
                items, info = {}, {}
                for a, variants in pool.imap_unordered(_mutate_task, jobs, chunksize=2):
                    f = funcs[a]
                    for k, (decls, code) in enumerate(variants):
                        text = _text(a, decls, code, f['calls'])
                        digest = hashlib.sha1(text.encode('utf-8')).hexdigest()[:16]
                        if digest in f['tried']:
                            continue
                        if len(f['tried']) < MAX_TRIED:
                            f['tried'].add(digest)
                        name = f'{a:08x}_{k}'
                        items[name] = (a, text)
                        info[name] = (a, decls, code)
                scores = _evaluate(pool, items) if items else {}
                best = {}
                for name, s in scores.items():
                    if s is None:
                        continue
                    a, decls, code = info[name]
                    if a not in best or s[0] < best[a][0][0] or s[0] == best[a][0][0] and rng.random() < 0.5:
                        best[a] = (s, decls, code)
                for a, (s, decls, code) in best.items():
                    f = funcs[a]
                    f['rounds'] += 1
                    if s[0] < f['score'] or s[0] == f['score'] and rng.random() < EQUAL_ACCEPT:
                        if s[0] < f['score']:
                            note(f'{a:08x} {f["score"]} -> {s[0]} ({s[1]:.2f}%) round {state["round"]}')
                            f['last_better'] = f['rounds']
                        f.update(code=code, decls=decls, score=s[0], fuzzy=s[1], matched=s[2])
                        if s[2]:
                            note(f'{a:08x} MATCH after {f["rounds"]} rounds (started {f["start_fuzzy"]:.2f}%)')
                state['round'] += 1
                new = {a for a, f in funcs.items() if f['matched'] and a not in installed and a not in state.get('installed', set())}
                if new:
                    P.install({a: (None, funcs[a]['decls'], funcs[a]['code'], funcs[a]['calls']) for a in sorted(new)})
                    state.setdefault('installed', set()).update(new)
                    installed |= new
                    with (OUT / 'matches.txt').open('a') as m:
                        m.write(''.join(f'{a:08x}\n' for a in sorted(new)))
                state['elapsed'] = state['elapsed'] + time.time() - start
                start = time.time()
                if new or time.time() - saved > 120:          # every two minutes, and on a match
                    STATE.write_bytes(pickle.dumps(state))
                    saved = time.time()
                if state['round'] % 10 == 0:
                    act = [funcs[a] for a in active]
                    note(f'round {state["round"]}: {len(items)} candidates, '
                         f'{sum(f["matched"] for f in funcs.values())} matched, '
                         f'{sum(f["score"] < f["start"] for f in act)} improved, '
                         f'{sum(f.get("restarts", 0) for f in act)} restarts, '
                         f'{state["elapsed"] / 3600:.2f} h')
        except KeyboardInterrupt:
            note('interrupted')
        state['elapsed'] = state['elapsed'] + time.time() - start
        STATE.write_bytes(pickle.dumps(state))
    matched = [a for a, f in funcs.items() if f['matched']]
    note(f'stop after round {state["round"]}, {state["elapsed"] / 3600:.2f} h: {len(matched)} of {len(funcs)} match'
         + (' (written to src/perm/; run lift_all.sh and check.py)' if matched else ''))


if __name__ == '__main__':
    main()
