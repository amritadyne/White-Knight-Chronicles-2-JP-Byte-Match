"""Hill climb over the choices of tpl.py templates, many files at once.
  python3 tools/research/climb.py build/try/g/NAME.cpp... [-r ROUNDS] [-w WIDTH] [-s SEEDS] [-t SECONDS] [-d] [-i]
A template's `@{a@|b@}` alternatives and the order of the lines in a
`//PERM{` ... `//}` block are coordinates; each round compiles every version one
change away from the WIDTH best (SEEDS random versions join the first; another alternative, a line moved or two
swapped, up to 4 places, further after a round without progress) and keeps the closest to the first address. A solved template is
written back with its choices fixed; then tpl.py's -d and -i. Exhaustive grids
(tpl.py) pay up to a few hundred versions, this from there on. It starts no
round after -t SECONDS (80); run it again to go on from FILE.state. A template
with no progress for three rounds is left."""
import pickle, random, re, sys, time
sys.path[:0] = ['tools', 'tools/research']
from multiprocessing import Pool
from pathlib import Path
import tpl
from check import compile_texts
from common import Object, JOBS

SPLIT = re.compile(r'(@\{.*?@\}|//PERM\{\n.*?//\}\n)', re.S)


class Tpl:
    def __init__(self, path):
        self.path, self.src = path, Path(path).read_text()
        m = re.search(r'^// flags: (.*)$', self.src, re.M)
        self.flags = (m.group(1) if m else '-O2' if tpl.GAME(self.src) else tpl.HK).split()
        self.members = [int(x, 16) for l in re.findall(r'^// for: (.*)$', self.src, re.M) for x in l.split()]
        t = re.sub(r'^// for: .*\n', '', self.src, flags=re.M)
        t = re.sub(r'^(@\{|)(?!extern)([a-zA-Z].*?\bfn_@A\(.*[^;])$', r'\1extern "C" \2', t, flags=re.M)
        self.inner = []                          # alternatives inside a PERM block move with their line
        def keep(m):
            self.inner.append(m.group(0)[2:-2].split('@|')); return '\1%d\2' % (len(self.inner) - 1)
        t = re.sub(r'//PERM\{\n.*?//\}\n', lambda m: re.sub(r'@\{.*?@\}', keep, m.group(0), flags=re.S), t, flags=re.S)
        self.parts, self.opts, start = SPLIT.split(t), [], []
        for p in self.parts:
            if p.startswith('@{'): self.opts.append(p[2:-2].split('@|')); start.append(0)
            elif p.startswith('//PERM{'):
                self.opts.append(None); start.append(tuple(p.split('\n')[1:-2]))
        self.opts += self.inner; start += [0] * len(self.inner)
        self.start, self.seen, self.best = tuple(start), set(), []

    def text(self, state):
        it, out = iter(zip(self.opts, state)), []
        for p in self.parts:
            if p.startswith('@{') or p.startswith('//PERM{'):
                o, s = next(it)
                out.append('\n'.join(s) + '\n' if o is None else o[s])
            else: out.append(p)
        own = state[len(state) - len(self.inner):]
        return re.sub('\1(\\d+)\2', lambda m: self.inner[int(m.group(1))][own[int(m.group(1))]], ''.join(out))

    def random(self, n):
        return [tuple(random.randrange(len(o)) if o is not None else tuple(random.sample(s, len(s))) if random.random() < .5 else s
                      for o, s in zip(self.opts, self.start)) for _ in range(n)] if any(self.opts) else []

    def near(self, state, cap=500, far=4):
        out = []
        for i, (o, s) in enumerate(zip(self.opts, state)):
            if o is not None: alt = [k for k in range(len(o)) if k != s]
            else:
                alt = []
                for a in range(len(s)):
                    for b in range(len(s)):
                        if 0 < abs(a - b) <= far:
                            l = list(s); l.insert(b, l.pop(a)); alt.append(tuple(l))
                            l = list(s); l[a], l[b] = l[b], l[a]; alt.append(tuple(l))
            out += [state[:i] + (x,) + state[i + 1:] for x in dict.fromkeys(alt)]
        out = [x for x in out if x not in self.seen]
        random.shuffle(out)
        return out[:cap]


def work(job):
    key, data, address, text = job
    s = tpl.score(Object(data), address, tpl.aliases(text))
    return key, (0 if s[1] else max(s[2], .001), -s[0])


def main():
    args = sys.argv[1:]
    def opt(k, d):
        return int(args[args.index(k) + 1]) if k in args else d
    rounds, width, seeds = opt('-r', 6), opt('-w', 2), opt('-s', 40)
    budget, t0 = opt('-t', 80), time.time()
    T = [Tpl(p) for p in args if p.endswith('.cpp')]
    for t in T:
        t.state = Path(t.path + '.state'); t.stale = 0
        if t.state.exists():
            src, seen, best = pickle.loads(t.state.read_bytes())
            if src == Path(t.path).read_text(): t.seen, t.best = seen, best
    random.seed(1)
    with Pool(JOBS) as pool:
        for rnd in range(rounds + 1):
            texts, flags, meta = {}, {}, {}
            if rnd and time.time() - t0 > budget: break
            for n, t in enumerate(T):
                if t.best and t.best[0][0][0] == 0 or t.stale > 2: continue
                todo = [t.start] + t.random(seeds) if not t.best else [x for b in t.best[:width] for x in t.near(b[1], far=99 if t.stale else 4)]
                for s in dict.fromkeys(todo):
                    t.seen.add(s); key = (n, len(texts))
                    try: x = tpl.subst(t.text(s).replace('//BODY\n', ''), t.members[0])
                    except (ValueError, IndexError) as e: print(t.path, 'placeholder:', e); continue
                    texts[key], flags[key], meta[key] = x, t.flags, s
            if not texts: break
            res = compile_texts(texts, flags)
            bad = {k[0]: v for k, v in res.items() if isinstance(v, str)}
            for n, v in bad.items():
                if rnd == 0: print(T[n].path, 'does not compile:', v[:700])
            jobs = [(k, v, T[k[0]].members[0], texts[k]) for k, v in res.items() if not isinstance(v, str)]
            was = {n: t.best[0][0] if t.best else None for n, t in enumerate(T)}
            for k, sc in pool.imap_unordered(work, jobs, chunksize=16): T[k[0]].best.append((sc, meta[k]))
            for n, t in enumerate(T):
                t.best = sorted(t.best, key=lambda x: x[0])[:8]
                t.stale = t.stale + 1 if t.best and t.best[0][0] == was[n] else 0
                t.state.write_bytes(pickle.dumps((Path(t.path).read_text(), t.seen, t.best)))
            print('round %d: %d versions, %d solved' % (rnd, len(texts), sum(bool(t.best) and t.best[0][0][0] == 0 for t in T)), flush=True)
    for t in T:
        if not t.best: continue
        (sc, st) = t.best[0]
        print('%-32s %s %.3f %.1f%% %s' % (Path(t.path).name, 'SOLVED' if sc[0] == 0 else '      ', sc[0], -sc[1], [s if o else '~' for o, s in zip(t.opts, st)]))
        done = ''.join('// for: ' + ' '.join('%08x' % a for a in t.members) + '\n') + t.text(st)
        if sc[0] == 0: Path(t.path).write_text(done); t.state.unlink(missing_ok=True)
        else: Path(t.path + '.best').write_text(done)
        if sc[0] == 0 or '-d' in args:
            tmp = Path(t.path if sc[0] == 0 else str(Path(t.path).parent / ('best_' + Path(t.path).name)))
            if sc[0]: tmp.write_text(done)
            tpl.one(str(tmp), [x for x in args if x in ('-d', '-i')])
            if sc[0]: tmp.unlink()


if __name__ == '__main__': main()
