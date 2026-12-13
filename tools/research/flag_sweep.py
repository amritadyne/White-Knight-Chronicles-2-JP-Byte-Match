# Lift every near-miss of a check log and compile it with other flag sets
# than -O2; list the functions that match only with other flags (candidates
# for config/flags.txt). Safe beside a pipeline: compiles from memory.
#   python tools/research/flag_sweep.py build/nearmiss_check.log OUTDIR
import sys, re, struct, multiprocessing, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from collections import Counter
from pathlib import Path
import lift
from lift import arity_finder, file_text
from check import compile_texts, compare, reloc_masks
from common import Object, Original, load_functions, JOBS

FLAGSETS = [
    '-O0', '-O1', '-Os', '-O3',
    '-O2 -fno-schedule-insns2', '-O2 -fno-schedule-insns',
    '-O2 -fno-ivopts', '-O2 -fno-gcse', '-O2 -fno-strict-aliasing',
]
if os.environ.get('FLAGSETS'):   # ';'-separated flag sets instead
    FLAGSETS = os.environ['FLAGSETS'].split(';')
W = {}


def init():
    W['o'] = Original(); W['F'] = load_functions(); W['ar'] = arity_finder(W['o'], W['F'])


def one(a):
    F = W['F']; lift.WHY = Counter()
    try:
        r = lift.lift(a, struct.unpack(f'>{F[a]//4}I', W['o'].read(a, F[a])), W['ar'])
    except Exception:
        return a, None
    if not r:
        return a, None
    d, c, calls = r
    return a, file_text([], calls, [(a, d, c)])


def score(args):
    a, data = args
    o, F = W['o'], W['F']
    ob = Object(data)
    for name, sec, st, sz in ob.functions():
        if name == f'.fn_{a:08x}':
            fz, _ = compare(ob.section_bytes(sec)[st:st + sz], o.read(a, F[a]), reloc_masks(ob, sec, st, sz))
            return a, fz
    return a, None


if __name__ == '__main__':
    log, out = Path(sys.argv[1]).read_text(errors='replace'), Path(sys.argv[2]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    misses = {int(m.group(1), 16): float(m.group(2))
              for m in re.finditer(r'^([0-9a-f]{8}) +([\d.]+)% (?!MATCH)', log, re.M)}
    if os.environ.get('SKIP'):   # a check log: leave out what matches there
        done = set(re.findall(r'^([0-9a-f]{8}) +100.00% MATCH', Path(os.environ['SKIP']).read_text(errors='replace'), re.M))
        misses = {a: f for a, f in misses.items() if f'{a:08x}' not in done}
    with multiprocessing.Pool(JOBS, initializer=init) as pool:
        texts = {}
        for a, t in pool.imap(one, sorted(misses), chunksize=16):
            if t:
                texts[f'f_{a:08x}.cpp'] = (a, t)
        print(len(misses), 'misses,', len(texts), 'lifted', flush=True)
        best = {}
        for flags in FLAGSETS:
            names = list(texts)
            res = {}
            for c in range(0, len(names), 2000):
                part = names[c:c + 2000]
                res.update(compile_texts({n: texts[n][1] for n in part}, flags.split()))
            tasks = [(texts[n][0], d) for n, d in res.items() if not isinstance(d, str)]
            hit = 0
            for a, fz in pool.imap(score, tasks, chunksize=32):
                if fz is None:
                    continue
                if fz > best.get(a, (misses[a], ''))[0]:
                    best[a] = (fz, flags)
                if fz == 100.0:
                    hit += 1
            print(f'{flags}: {len(tasks)} compiled, {hit} match', flush=True)
            (out / 'best.json').write_text(json.dumps({f'{a:08x}': v for a, v in best.items()}, indent=0))
    m = sorted(a for a, (fz, _) in best.items() if fz == 100.0)
    print(len(m), 'match with other flags:', Counter(best[a][1] for a in m).most_common())
