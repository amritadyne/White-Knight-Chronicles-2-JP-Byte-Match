"""Beam search over source forms: from a function's lifted code, apply every
single form of tools/permute.py, tools/forms.py and tools/forms_hk.py (and a few basic edits)
to the best few versions so far, compile them all, keep the closest and
repeat. permute.py tries fixed combinations of forms and randperm.py random
ones; this one is steered by an instruction-level distance, so forms that
each fix one part of a function find each other.

    python tools/beam.py ADDRS_FILE|LO-HI [-o OUT]    # hex addresses, or unmatched functions of LO to HI bytes

Env: WKC2_JOBS; WKC2_BEAM_WIDTH (3); WKC2_BEAM_DEPTH (10);
WKC2_BEAM_CAP (12 variants per form and version); WKC2_BEAM_HOURS (no limit);
WKC2_BEAM_FAR (give up on functions whose lifted code is further than this
fraction of their length from the original after the first round, 0.5);
WKC2_BEAM_FRESH=1 (forget what earlier runs finished);
WKC2_BEAM_START (begin only from the versions of forms.relifts whose name
matches this regular expression, such as value_returns).

Matches go to src/perm/ at once, so it counts as a pipeline while it runs
unless WKC2_BEAM_INSTALL=0 (then OUT's pickle keeps them; install with
python tools/beam.py --install OUT.pkl). OUT (default build/beam/log.txt)
gets one line per function: address, size, first and best distance, what
differs, and the forms used; the best versions that did not match are
kept beside it (.near; python tools/beam.py --show OUT ADDR...). A function already finished under the same
forms is skipped.
"""
import faulthandler
import hashlib
import inspect
import json
import multiprocessing
import os
import pickle
import re
import signal
import struct
import sys
import time
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forms as F
try:
    import forms_hk as FH                 # Havok's own forms, if there are any
except ImportError:
    FH = None
import lift as L
import permute as P
import randperm as R
from check import compare, compile_texts, reloc_masks
from common import BUILD, JOBS, ROOT, Object, Original, load_functions
from lift import file_text

WIDTH = int(os.environ.get('WKC2_BEAM_WIDTH') or 3)
DEPTH = int(os.environ.get('WKC2_BEAM_DEPTH') or 10)
CAP = int(os.environ.get('WKC2_BEAM_CAP') or 12)
HOURS = float(os.environ.get('WKC2_BEAM_HOURS') or 1e9)
FORM_SECONDS = 5
# WKC2_BEAM_FAST=1: only the forms most matches needed (a count over 869
# matches: these cover about nine in ten), a third of the compiles.
FAST = os.environ.get('WKC2_BEAM_FAST') == '1'
FAST_FORMS = '''voided pointer_results value_returns piece_copies argument_cursors addr_arrays narrow_params args1 sorted_kinds common_temps typed_vars tail_flips
    field_member_locals member_types store_swaps field_members member_arrays fewer_args null_tests record_walks
    pointer_fields pure_stubs sorted_stores sub_temps uint_params const_members float_zeros same_structs bool_fields
    bool_stores goto_returns bool_tests member_bases global_arrays struct_return default_assigns offset_fields
    file_arrays typed_globals merged_arrays int_params guard_loops wide_consts local_pads member_helpers
    defined_globals direct_copies hoist_args bitfield_inserts merge_branches hoist_args_b merge_ors member_inits
    float_zeros_b member_arrays_at sorted_floats signed_members long_returns null_returns guarded_fors rotated_whiles peeled_lists list_nodes typed_returns equalities truth_nots local_shifts aligned_locals single_copies outer_fors loop_conditions case_values case_splits case_results case_orders switch_guards count_params walk_indexes enum_states bool_reads far_members record_bases virtual_args sc_clobbers post_increments case_switches member_pointers narrow_results command_writes wide_sums param_kinds struct_params struct_args drop_args volatile_counts block_copies fewer_pointer_args typed_cells row_copies tight_locals one_moves unread_args state_returns walked_fields skewed_records shared_addresses peeled_searches stepped_records swap_returns record_params products shared_latches word_params one_class range_tests guard_reads split_unions zero_args param_homes inplace_ifs short_returns pointer_members param_tables pointer_walks element_addresses
    char_params memsets index_loops early_temps indexed_loops member_stores split_locals typed_results
    sum_orders compounds loop_members cursor_types whole_structs operand_orders signed_wides byte_casts wide_results narrow_copies pointer_nulls fall_offs joint_results clamped_calls cleanup_objects new_objects pad_guards base_objects member_objects virtual_dtors member_dtors member_ctors pad_layers vptr_stores handle_objects tagged_values swaps flips'''.split()
FAR = float(os.environ.get('WKC2_BEAM_FAR') or 0.5)
POLISH = int(os.environ.get('WKC2_BEAM_POLISH') or 45)   # a best score this low gets the wider search
GROUP = int(os.environ.get("WKC2_BEAM_GROUP") or 48)                      # functions searched side by side
OWN_FORMS = F.FORMS + (FH.FORMS if FH else [])
ONLY = [n for n in os.environ.get('WKC2_BEAM_FORMS', '').split(',') if n]
START = os.environ.get('WKC2_BEAM_START')                # only starting versions whose form matches (value_returns)
_W = {}

# permute.py's single forms; how each is called is read from its parameter
# names, and what it returns from the types (see _apply).
PERMUTE_FORMS = '''flips tail_flips shared_returns goto_returns float_returns fma_swaps abs_selects magic_divides
element_addresses member_arrays member_bases member_addrs int_index_loops index_loops end_loops pointer_walks uint_params
int_params merge_ors swaps pointer_tests pointer_compares voided struct_return inline_helpers inline_copies ctor_copies ctor_bases
ctor_nested ctor_chain sorted_kinds byte_orders ctor_tails store_swaps sorted_stores held_stores memsets word_memsets
hoist_loads default_params hoist_receivers stack_swaps ptr_hoists hoist_args hoist_args_b float_zeros float_zeros_b
bool_bytes bool_fields wide_consts shift_mults bool_params offset_fields modulos wide_virtual_params member_inits
wide_mixed_params wide_ptr_args join_tails field_indexes member_stores defined_globals defined_objects min_arity
chain_switches tree_switches elem_ptrs field_members field_member_locals counted_loops field_globals field_nested
counted_loops_swapped counted_loops_unsigned counted_loops_records counted_loops_below member_arrays_at all_typed_results
valued_voids narrow_nonzero_tests narrow_zero_tests abs_tests wide_narrow_args byval_returns unsigned_args minus_consts
null_stores null_tests bool_tests bool_stores pure_stubs local_pads vec_temps switch_types store_flags return_types
branch_returns wide_ops xor_compares nested_calls global_arrays param_arrays indexed_loops static_arrays pointer_loops
indexed_offsets record_indexes unsigned_counts wide_signs multiplied_offsets record_pointers counted_records bf_narrow
char_params narrowed_returns split_locals varargs pointer_fields member_helpers hk_pushes member_ctors bitfield_clears
local_vtables bitfield_inserts bit_clears ctor_bitfields ctor_floats param_homes'''.split()
STRUCTURAL = set('''addr_arrays merged_arrays pointer_records member_arrays typed_globals char_globals sorted_floats
float_zeros_b field_members field_globals const_members direct_copies same_structs copy_structs'''.split())
LIFT_FORMS = '''fewer_args int_args wide_params wide_returns wide_tests builtin_calls wide_passes short_args
pointer_params typed_results u32_objects u32_voids'''.split()


def _install(found):
    """P.install, with each function's helpers (wkc2_count_up, gcm_ctx ...)
    under names of its own: two in one file would clash."""
    def own(a, x):
        return re.sub(r'\b(gcm_\w+|wkc2_(?!ppu\b)\w+)\b(?!\.h)', lambda m: f'{m.group(1)}_{a:08x}', x)
    P.install({a: (None, [own(a, d) for d in decls], own(a, code), calls)
               for a, (decls, code, calls) in sorted(found.items())})


def _worker_init():
    P._worker_init()
    _W.update(P._W)


_KIND = {}


def _call(fn, decls, code, calls, address):
    names = _KIND.get(fn)
    if names is None:
        names = _KIND[fn] = [p.name for p in inspect.signature(fn).parameters.values() if p.default is p.empty]
    table = {'decls': decls, 'code': code, 'calls': calls, 'callees': calls, 'address': address, 'text': code}
    return fn(*(table[n] for n in names))


def _names(decls):
    return {m.group(1) for d in decls for m in [re.search(r'\b((?:unk|g|aa|ma|mr|l)_\w+)', d)] if m}


def _too_long(*_):
    raise TimeoutError


def _devnull():
    if 'null' not in _W:
        _W['null'] = open(os.devnull, 'w')
    return _W['null']


def _gather(pool, tasks):
    """pool.imap(_moves, tasks), but a task whose worker died (Windows, see
    _apply) gives [] once nothing has finished for half a minute."""
    if hasattr(signal, 'SIGALRM'):
        yield from pool.imap(_moves, tasks, chunksize=1)
        return
    jobs = [pool.apply_async(_moves, (t,)) for t in tasks]
    ready, last = -1, time.time()
    while ready < len(jobs) and time.time() - last < 30:
        n = sum(j.ready() for j in jobs)
        if n != ready:
            ready, last = n, time.time()
        time.sleep(0.05)
    lost = [t[0] for j, t in zip(jobs, tasks) if not j.ready()]
    if lost:
        print('gave up on a runaway form for', ' '.join(f'{a:08x}' for a in lost), flush=True)
    for j in jobs:
        yield j.get() if j.ready() else []


def _apply(fn, decls, code, calls, address):
    """[(decls, code, calls)] of one form, whatever shape it returns."""
    # A form that runs away (a regular expression on an odd function) would
    # stop the whole round: it gets FORM_SECONDS.
    # Windows has no alarm signal: there the worker is ended, the pool starts
    # another, and _gather drops the lost task.
    alarm = hasattr(signal, 'SIGALRM')
    if alarm:
        old = signal.signal(signal.SIGALRM, _too_long)
        signal.setitimer(signal.ITIMER_REAL, FORM_SECONDS)
    else:
        faulthandler.dump_traceback_later(2 * FORM_SECONDS, exit=True, file=_devnull())
    try:
        res = _call(fn, decls, code, calls, address)
    except Exception:
        return []
    finally:
        if alarm:
            signal.setitimer(signal.ITIMER_REAL, 0)
            signal.signal(signal.SIGALRM, old)
        else:
            faulthandler.cancel_dump_traceback_later()
    if res is None:
        return []
    if isinstance(res, str) or isinstance(res, tuple):
        res = [res]
    elif isinstance(res, list) and res and all(isinstance(x, str) for x in res) and not any('\n' in x and ') {' in x for x in res):
        res = [res]                              # one list of declarations
    out = []
    for x in res:
        d, c, k = decls, code, calls
        if x is None:
            continue
        if isinstance(x, str):
            c = x
        elif isinstance(x, dict):
            k = x
        elif isinstance(x, list):
            d = x
        else:
            for part in x:
                if isinstance(part, str):
                    c = part
                elif isinstance(part, dict):
                    k = part
                elif isinstance(part, (list, tuple)):
                    d = list(part)
        if d is not decls and decls and not _names(d) & _names(decls):
            d = list(decls) + [y for y in d if y not in decls]
        if (d, c, k) != (decls, code, calls):
            out.append((d, c, k))
    return out


def moves(decls, code, calls, address, polish=False):
    """[(form name, decls, code, calls)]: every version one step away."""
    out = []
    for name in ONLY or (FAST_FORMS if FAST and not polish else PERMUTE_FORMS + LIFT_FORMS + OWN_FORMS):
        fn = getattr(F, name, None) or getattr(FH, name, None) or getattr(P, name, None) or getattr(L, name, None)
        if fn is None:
            continue
        cap = CAP * 2 if name in OWN_FORMS else CAP
        if name in ('far_moves', 'all_orders'):
            if not polish:
                continue
            cap = 150
        got = _apply(fn, decls, code, calls, address)[:cap]
        out += [(name, *v) for v in got]
        if name in STRUCTURAL and (polish or not FAST):                   # these rarely pay before the statements are in order
            out += [(f'{name}+reorders', d, x, k) for d, c, k in got[:8] for x in P.reorders(c)[:6]]
    if not ONLY:
        out += [('reorders', decls, c, calls) for c in P.reorders(code)[:200 if polish else 30]]
        out += [('adjacent', decls, c, calls) for c in F.statement_moves(code)[:60]]
    return out


def _lifted(address):
    size = _W['functions'][address]
    try:
        r = L.lift(address, struct.unpack(f'>{size // 4}I', _W['orig'].read(address, size)), _W['arity'])
    except Exception:
        r = None
    if not r:
        return address, []
    versions = [('', *r)]
    seen = {r[1]}
    try:
        for name, v in F.relifts(address, _W, r):
            if v[1] not in seen:
                seen.add(v[1])
                versions.append((name, *v))
    except Exception:
        pass
    if START:
        versions = [v for v in versions if re.match(START, v[0])]
    return address, versions


def _moves(task):
    address, d, c, k, polish = task
    return moves(d, c, k, address, polish)


_NAMES = None


def shape_name(w):
    op = w >> 26
    if op in (19, 30, 31, 59, 63):
        return f'{op}.{(w >> 1) & 0x3ff if op in (19, 31, 63) else (w >> 2) & 7 if op == 30 else (w >> 1) & 31}'
    return f'{op}'


def _score(task):
    name, data, address = task
    try:
        obj = Object(data)
        for fname, section, start, size in obj.functions():
            if fname == f'.fn_{address:08x}':
                ours = obj.section_bytes(section)[start:start + size]
                orig = _W['orig'].read(address, _W['functions'][address])
                masks = reloc_masks(obj, section, start, size)
                s = R.score(ours, orig, masks)
                a = R._tokens(struct.unpack(f'>{len(ours) // 4}I', ours), masks)[1]
                b = R._tokens(struct.unpack(f'>{len(orig) // 4}I', orig), {})[1]
                return name, (s[0], s[2], R._distance(a, b), len(b))
    except Exception:
        pass
    return name, None


def evaluate(pool, items):
    """{name: (score, exact, shape distance, words)} of {name: (address, text)}."""
    out = {}
    names = list(items)
    for i in range(0, len(names), 4000):
        part = names[i:i + 4000]
        res = compile_texts({n: items[n][1] for n in part}, {n: P.flags_at(items[n][0]) for n in part})
        tasks = [(n, d, items[n][0]) for n, d in res.items() if not isinstance(d, str)]
        out.update(pool.imap_unordered(_score, tasks, chunksize=32))
    return out


def unmatched(lo, hi):
    functions = load_functions()
    report = json.loads((ROOT / 'progress' / 'report.json').read_text(encoding='utf-8'))
    done = {int(f['metadata']['virtualAddress']) for u in report['units'] for f in u.get('functions', [])
            if f.get('fuzzyMatchPercent', 0) >= 100}
    return sorted((a for a, s in functions.items() if a not in done and lo < s <= hi and s // 4 <= L.MAX_WORDS),
                  key=lambda a: (functions[a], a))


def show(out, addresses):
    """The best version of each address and its assembly beside the original's."""
    from diff import instructions, objdump
    near = pickle.loads(out.with_suffix('.near').read_bytes())
    functions = load_functions()

    def text(lines):
        return [re.sub(r'<[.]?(?:fn|stub)_.*?>', '', re.sub(r'f{12}(?=[0-9a-f]{4}\b)', '', x[1].split('#')[0])).strip() for x in lines]
    for x in addresses:
        a = int(x, 16)
        score, (trail, d, c, k) = near[a]
        print(f'===== {a:08x} {score} [{trail}]')
        used = set(re.findall(r'\w+', c))
        print('\n'.join(re.sub(r'\s+', ' ', y) for y in d if len(y) < 700 and '{' in y and set(re.findall(r'\b(?:struct|union) (\w+)', y)) & used))
        print(c)
        t = compile_texts({'t': file_text([], k, [(a, d, c)])}, {'t': P.flags_at(a)})['t']
        if isinstance(t, str):
            print(t[-300:])
            continue
        o = BUILD / 'try' / 'beam_show.o'
        o.parent.mkdir(exist_ok=True)
        o.write_bytes(t)
        body = re.search(rf'^[0-9a-f]+ <\.fn_{a:08x}>:\n(.*?)(?:\n\n|\Z)', objdump(['-dr', str(o)]), re.S | re.M)
        ours = text(instructions(body.group(1)))
        theirs = text(instructions(objdump(['-D', f'--start-address={a:#x}', f'--stop-address={a + functions[a]:#x}', 'orig/EBOOT.elf'])))
        def key(x):
            x = re.sub(r'(?<=\(r2\)).*', '', re.sub(r'^(lwz|lfs|lfd|addi)( \w+,)-?\w+\(r2\)', r'\1\2TOC(r2)', x))
            return re.sub(r'(^b\w*[+-]? (?:cr\d,)?)(?:0x)?[0-9a-f]+(?: .*)?$', r'\1', x)
        for op, i1, i2, j1, j2 in SequenceMatcher(None, [key(x) for x in theirs], [key(x) for x in ours],
                                                  autojunk=False).get_opcodes():
            for i in range(max(i2 - i1, j2 - j1)):
                l, r = theirs[i1 + i] if i1 + i < i2 else '', ours[j1 + i] if j1 + i < j2 else ''
                print(f'  {" " if op == "equal" else "*"} {l:32}| {r}')


def main():
    if sys.argv[1:2] == ['--install']:
        found = pickle.loads(Path(sys.argv[2]).read_bytes())
        have = set()
        for f in P.PERM.glob('*.cpp'):
            have |= {int(m, 16) for m in re.findall(r'^\S.*?\bfn_([0-9a-f]{8})\([^\n]*[^;\n]$', f.read_text(), re.M)}
        found = {a: v for a, v in found.items() if a not in have}
        _install(found)
        print(f'{len(found)} functions installed')
        return
    if sys.argv[1:2] == ['--show']:
        show(Path(sys.argv[2]), sys.argv[3:])
        return
    out = Path(sys.argv[sys.argv.index('-o') + 1]) if '-o' in sys.argv else BUILD / 'beam' / 'log.txt'
    out.parent.mkdir(parents=True, exist_ok=True)
    m = re.fullmatch(r'(\d+)-(\d+)', sys.argv[1])
    todo = unmatched(int(m.group(1)), int(m.group(2))) if m else [int(x.split()[0], 16) for x in open(sys.argv[1]) if x.strip()]
    salt = hashlib.sha1(b''.join((ROOT / 'tools' / f).read_bytes() for f in ('forms.py', 'forms_hk.py', 'permute.py', 'lift.py')
                                if (ROOT / 'tools' / f).exists())).hexdigest()[:8]
    done_path = out.with_suffix('.done')
    done = {}
    if done_path.exists() and os.environ.get('WKC2_BEAM_FRESH') != '1':
        done = dict(x.split() for x in done_path.read_text().splitlines())
    todo = [a for a in todo if done.get(f'{a:08x}') != salt]
    found_path = out.with_suffix('.pkl')
    found = pickle.loads(found_path.read_bytes()) if found_path.exists() else {}
    todo = [a for a in todo if a not in found]
    near_path = out.with_suffix('.near')         # the best version of each function that did not match
    near = pickle.loads(near_path.read_bytes()) if near_path.exists() else {}
    functions = load_functions()
    start, matched, compiles = time.time(), 0, 0
    print(f'{len(todo)} functions', flush=True)
    with multiprocessing.Pool(JOBS, initializer=_worker_init) as pool, out.open('a') as log, done_path.open('a') as dl:
        for g in range(0, len(todo), GROUP):
            if time.time() - start > HOURS * 3600:
                break
            group = todo[g:g + GROUP]
            state = {}
            items, info = {}, {}
            for a, versions in pool.imap(_lifted, group, chunksize=2):
                for i, v in enumerate(versions):
                    items[f'{a:08x}_{i}'] = (a, file_text([], v[3], [(a, v[1], v[2])]))
                    info[f'{a:08x}_{i}'] = (a, v)
                if versions:
                    state[a] = {'best': [], 'tried': set(), 'first': None, 'open': True, 'stall': 0, 'polish': 0}
            for depth in range(DEPTH + 1):
                scores = evaluate(pool, items)
                compiles += len(items)
                before = {a: s['best'][0][0] if s['best'] else 1 << 30 for a, s in state.items()}
                for n, s in scores.items():
                    a, v = info[n]
                    st = state[a]
                    if n == f'{a:08x}_0' and depth == 0 and s:
                        st['first'] = s[0]
                    if s:
                        st['best'].append((s[0], len(v[0].split()) * 1000 + len(v[2]) // 100, n + f'.{depth}', s, v, False))
                hits = {}
                for a, st in state.items():
                    if not st['open']:
                        continue
                    old = {b[2] for b in st['best'] if b[5]}
                    best, texts, scoresn = [], set(), Counter()
                    for b in sorted(st['best'], key=lambda b: b[:3]):
                        key = (b[4][2], tuple(b[4][1]))
                        if key in texts or scoresn[b[0]] >= (6 if st['polish'] else 2):
                            continue
                        texts.add(key)
                        scoresn[b[0]] += 1
                        best.append(b)
                        if len(best) >= (8 if st['polish'] else WIDTH):
                            break
                    st['best'] = best
                    if not best:
                        st['open'] = False
                    elif best[0][3][1]:
                        st['open'] = False
                        hits[a] = best[0][4][1:]
                    elif depth and best[0][0] >= before[a]:
                        st['stall'] += 1
                        if st['stall'] > 1:
                            # close already: a wider search, every statement move
                            if best[0][0] <= POLISH and not st['polish']:
                                st['polish'], st['stall'] = 1, 0
                                st['best'] = best = [b[:5] + (False,) for b in best]
                            else:
                                st['open'] = False
                    else:
                        st['stall'] = 0
                    if st['open'] and best[0][3][2] > FAR * best[0][3][3] and depth >= 1:
                        st['open'] = False
                if hits:
                    matched += len(hits)
                    found.update(hits)
                    found_path.write_bytes(pickle.dumps(found))
                    if os.environ.get('WKC2_BEAM_INSTALL', '1') != '0':
                        _install(hits)
                if depth == DEPTH:
                    break
                tasks, owner = [], []
                for a, st in state.items():
                    if st['open']:
                        for i, b in enumerate(st['best']):
                            if not b[5]:
                                st['best'][i] = b[:5] + (True,)
                                tasks.append((a, *b[4][1:], bool(st['polish'])))
                                owner.append((a, b[4][0]))
                items, info = {}, {}
                for (a, trail), res in zip(owner, _gather(pool, tasks)):
                    st = state[a]
                    for name, d, c, k in res:
                        try:
                            text = file_text([], k, [(a, d, c)])
                        except Exception:
                            continue
                        h = hashlib.md5(text.encode()).digest()
                        if h in st['tried']:
                            continue
                        st['tried'].add(h)
                        n = f'{a:08x}_{len(items)}'
                        items[n] = (a, text)
                        info[n] = (a, (f'{trail} {name}'.strip(), d, c, k))
                if not items:
                    break
            for a in group:
                st = state.get(a)
                if st and st['best']:
                    b = st['best'][0]
                    log.write(f'{a:08x} {functions[a]} {st["first"]} -> {0 if b[3][1] else b[0]} shape {b[3][2]} [{b[4][0]}]\n')
                    if not b[3][1]:
                        near[a] = (b[0], b[4])
                dl.write(f'{a:08x} {salt}\n')
            near_path.write_bytes(pickle.dumps(near))
            log.flush()
            dl.flush()
            print(f'{g + len(group)}/{len(todo)}: {matched} match, {compiles} compiles, {(time.time() - start) / 60:.0f} min', flush=True)
    print(f'{matched} functions match')


if __name__ == '__main__':
    main()
