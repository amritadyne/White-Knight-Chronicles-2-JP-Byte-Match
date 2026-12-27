#!/usr/bin/env python3
"""Random source mutations of hand-written templates (tpl.py's format) that
come close, scored by instruction: a statement moved or swapped, a comparison
turned round, a temporary added or inlined, an int type exchanged, a test
split or joined, an index written as a sum.

    python3 tools/research/tplrand.py [-m MAX] [-n TRIES] [-t MINUTES] FILE...

Takes the files closer than MAX (0.1; tpl.py's distance), closest first, and
climbs from their best versions. A solved template moves to DIR/done; the
others leave their best source in build/tplrand/ADDR.cpp and a line in
build/tplrand/log.txt, and are skipped there the next time unless changed.
"""
import argparse, hashlib, random, re, struct, sys, time
from pathlib import Path
ROOT_ = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT_ / 'research'), str(ROOT_)]
import tpl
from tpl import *
from randperm import score as fine, MUTATIONS as LIFTED

OUT = Path('build/tplrand')
CHECK = Path('build/check.log')
DONE = {int(l[:8], 16) for l in open(CHECK) if ' MATCH' in l} if CHECK.exists() else set()
INTS = [('int', 'u32', 'long'), ('int', 'u32', 'void*'), ('u8', 'bool', 'char', 'signed char'), ('u16', 's16'),
        ('u64', 's64'), ('int', 's64', 'u64'), ('int', 'bool', 'u8'), ('u32', 'u64'), ('int', 'void'), ('u16', 'int', 'u32'),
        ('s16', 'int')]
TYPE = re.compile(r'(?<![\w*])(int|u32|void\*|u8|bool|char|u16|s16|u64|s64|void)(?= [\w*]+(?:\[\w+\])?(?: :|[;,)(=]| =|\())')
CHAIN = re.compile(r'(?<![\w.>&])(?!return\b|if\b|else\b|sizeof\b|int\b)[a-z]\w*(?:(?:->|\.)\w+(?:\[\w+\])?)+(?!\w|\(|->|\.|\[)')
CALL = re.compile(r'(?<![\w.>])(?:fn_|stub_)\w+\((?:[^()]|\([^()]*\))*\)')
TERM = r'(?:&?[\w.\->]+(?:\[\w+\])?(?:\([^()]*\))?|\([^()]*\))'
CMP = re.compile(r'(?<![\w.>)\]*&]) ?(%s) (==|!=|<=|>=|<|>|\+|\*|&|\|) (%s)(?! ?[.\[(*]|\w|->)' % (TERM, TERM))
FLIP = {'==': '==', '!=': '!=', '<': '>', '>': '<', '<=': '>=', '>=': '<=', '+': '+', '*': '*', '&': '&', '|': '|'}


def close(t, i):
    """Index of the bracket that closes t[i]."""
    o = t[i]; c = {'{': '}', '(': ')'}[o]; d = 0
    for k in range(i, len(t)):
        if t[k] == o: d += 1
        elif t[k] == c:
            d -= 1
            if not d: return k
    return -1


def blocks(t):
    """(start, end) of the insides of the code blocks: a { after ) or else, do, const."""
    out = []
    for m in re.finditer(r'(?:\)|\belse|\bdo|\bconst)\s*\{', t):
        e = close(t, m.end() - 1)
        if e > 0 and e > m.end(): out.append((m.end(), e))
    return out


def stmts(s):
    """The statements of a block's inside; None when it can't be split."""
    out, i, a = [], 0, 0
    while i < len(s):
        c = s[i]
        if c in '({':
            e = close(s, i)
            if e < 0: return None
            i = e
            if c == '{' and not re.match(r'\s*(?:else\b|while\b|;|,|\))', s[e + 1:]):
                out.append(s[a:e + 1]); a = e + 1
        elif c == ';' and not re.match(r'\s*else\b', s[i + 1:]):
            out.append(s[a:i + 1]); a = i + 1
        i += 1
    if s[a:].strip(): return None
    return out


SIMPLE = re.compile(r'\s*(?!return\b|goto\b|break\b|continue\b|//|#)[^{}]*;$', re.S)


def pick(t, r):
    b = blocks(t)
    if not b: return None
    a, e = r.choices(b, [e - a for a, e in b])[0]
    s = stmts(t[a:e])
    return (a, e, s) if s else None


def m_move(t, r):
    p = pick(t, r)
    if not p or len(p[2]) < 2: return
    a, e, s = p
    i = r.randrange(len(s)); j = max(0, min(len(s) - 1, i + r.choice((-1, 1, -1, 1, -2, 2, -3, 3))))
    if i == j or not SIMPLE.match(s[i]): return
    x = s.pop(i); s.insert(j, x)
    return t[:a] + ''.join(s) + t[e:]


def m_flip(t, r):
    h = list(CMP.finditer(t))
    if not h: return
    m = r.choice(h)
    if m.group(1) in ('return', 'case', 'else'): return
    return t[:m.start(1)] + '%s %s %s' % (m.group(3), FLIP[m.group(2)], m.group(1)) + t[m.end():]


def m_type(t, r):
    h = list(TYPE.finditer(t))
    if not h: return
    m = r.choice(h); g = [x for x in INTS if m.group(1) in x]
    if not g: return
    return t[:m.start()] + r.choice([x for x in r.choice(g) if x != m.group(1)]) + t[m.end():]


def m_temp(t, r):
    p = pick(t, r)
    if not p: return
    a, e, s = p
    i = r.randrange(len(s)); st = s[i]
    head = st if SIMPLE.match(st) or st.strip().startswith('return') else st[:close(st, st.index('(')) + 1] if re.match(r'\s*if \(', st) else ''
    h = [m for m in list(CHAIN.finditer(head)) + list(CALL.finditer(head)) if not re.match(r'\s*(?:=(?!=)|\+\+|--|[-+|&]=)', head[m.end():])
         and head[:m.start()].rstrip()[-2:] not in ('++', '--')]
    if not h: return
    m = r.choice(h); n = 0
    while 'x_%d' % n in t: n += 1
    s[i] = ' %s x_%d = %s;' % (r.choice(('__typeof__(%s)' % m.group(0),) * 4 + ('int', 'u32')), n, m.group(0)) + st[:m.start()] + 'x_%d' % n + st[m.end():]
    return t[:a] + ''.join(s) + t[e:]


def m_inline(t, r):
    p = pick(t, r)
    if not p: return
    a, e, s = p
    c = []
    for i, x in enumerate(s):
        m = re.match(r'\s*(?:__typeof__\(.*?\)|[\w ]+?\*?) (\w+) = ([^;]*);$', x)
        if m and len(re.findall(r'\b%s\b' % m.group(1), t[a:e])) in (2, 3): c.append((i, m.group(1), m.group(2)))
    if not c: return
    i, v, x = r.choice(c)
    if re.search(r'\W', x) and not re.fullmatch(r'[\w.\->]+(\([^()]*\))?', x): x = '(%s)' % x
    s[i] = ''
    return t[:a] + re.sub(r'\b%s\b' % v, lambda _: x, ''.join(s)) + t[e:]


def m_split(t, r):
    """T v = e;  <->  T v; .. v = e;"""
    p = pick(t, r)
    if not p: return
    a, e, s = p
    c = [(i, m) for i, x in enumerate(s) if (m := re.match(r'(\s*)([\w ]+?\*?) (\w+) = ([^;]*);$', x)) and m.group(2).strip() not in ('return', 'else')]
    d = [(i, m) for i, x in enumerate(s) if (m := re.match(r'(\s*)([\w]+\*?) (\w+);$', x))]
    if d and r.random() < .5:
        i, m = r.choice(d)
        for k in range(i + 1, len(s)):
            if re.match(r'\s*%s = ' % m.group(3), s[k]): s[k] = ' %s %s' % (m.group(2), s[k].strip()); s[i] = ''; break
        else: return
    elif c:
        i, m = r.choice(c)
        s[i] = ' %s = %s;' % (m.group(3), m.group(4)); s.insert(r.choice((0, i)), ' %s %s;' % (m.group(2), m.group(3)))
    else: return
    return t[:a] + ''.join(s) + t[e:]


def subs(t, r, table):
    h = [(m, new) for old, new in table for m in re.finditer(old, t)]
    if not h: return
    m, new = r.choice(h)
    return t[:m.start()] + m.expand(new) + t[m.end():]


T1 = [(r'if \(!([\w.\->]+)\)', r'if (\1 == 0)'), (r'if \(([\w.\->]+)\)', r'if (\1 != 0)'), (r'if \(([\w.\->]+) == 0\)', r'if (!\1)'),
      (r'if \(([\w.\->]+) != 0\)', r'if (\1)'), (r'(\w+)\+\+\)', r'++\1)'), (r'\b(\w+)\+\+;', r'\1 += 1;'), (r'\b([\w.\->]+) \+= ([^;]+);', r'\1 = \1 + \2;'),
      (r'\b([\w.\->]+) \+= ([^;]+);', r'\1 = \2 + \1;'), (r'\b([\w.\->]+) -= ([^;]+);', r'\1 = \1 - \2;'), (r'&([\w.\->]+)\[(\w+)\]', r'(\1 + \2)'), (r'&([\w.\->]+)\[(\w+)\]', r'(\2 + \1)'),
      (r'([\w.\->]+)\[(\w+)\]\.(\w+)', r'(\1 + \2)->\3'), (r'; (\w+) < ([\w.\->]+);', r'; \2 > \1;'), (r'; (\w+) < ([\w.\->]+);', r'; \1 != \2;'),
      (r'return ([^;]+) \? 1 : 0;', r'return \1;'), (r'return ([\w.\->]+) == ([\w.\->]+);', r'return \1 == \2 ? 1 : 0;'),
      (r'return ([\w.\->]+ [=<>!]=? [\w.\->]+);', r'if (\1) return 1; return 0;'), (r'\(u32\)', r'(int)'), (r'\(int\)', r'(u32)'), (r'\(u32\)', ''), (r'\(int\)', ''),
      (r'if \((\w[^(){};]*)\) (return[^;]*); if \((\w[^(){};]*)\) \2;', r'if (\1 || \3) \2;'), (r'if \(([^(){};|]*) \|\| ([^(){};|]*)\) (return[^;]*);', r'if (\1) \3; if (\2) \3;'),
      (r'if \(([^(){};&]*) && ([^(){};&]*)\) ', r'if (\1) if (\2) '), (r'> (\d)\b', r'>= \1 + 1'), (r'\bconst ', ''), (r'== 0\b', '<= 0'), (r'static inline', 'inline'),
      (r'/ 2\b', '>> 1'), (r'>> 1\b', '/ 2'), (r'\(([\w.\->]+) \+ 1\)', r'(1 + \1)'), (r'else if', 'else  if'), (r'\bstruct (\w+) \{ (?!virtual)', r'struct \1 { \1() {} ')]


def m_subs(t, r): return subs(t, r, T1)


def m_guard(t, r):
    """if (a) return; rest  <->  if (!a) { rest }, at the end of a void function."""
    p = pick(t, r)
    if not p: return
    a, e, s = p
    i = r.randrange(len(s))
    m = re.match(r'\s*if \((.*)\) return;$', s[i])
    if m and i + 1 < len(s):
        s[i:] = [' if (!(%s)) {%s }' % (m.group(1), ''.join(s[i + 1:]))]
    elif (m := re.match(r'\s*if \((.*?)\) \{(.*)\}$', s[-1], re.S)) and m.group(1).count('(') == m.group(1).count(')'):
        s[-1:] = [' if (!(%s)) return;%s' % (m.group(1), m.group(2))]
    else: return
    return t[:a] + ''.join(s) + t[e:]


def m_else(t, r):
    """if (c) A; else B;  ->  the other way round."""
    h = list(re.finditer(r'if \(([^(){};]*)\) ([^{};]*;) else ([^{};]*;)', t))
    if not h: return
    m = r.choice(h)
    return t[:m.start()] + 'if (!(%s)) %s else %s' % (m.group(1), m.group(3), m.group(2)) + t[m.end():]


IMM = []


def m_num(t, r):
    """A number of the matched function's by the one at its place in this (`// imm:` line)."""
    from port_sib import NUM
    if not IMM: return
    p, q = r.choice(IMM); h = [m for m in NUM.finditer(t) if int(m.group(1), 0) in (p, p & 0xffff)]
    if not h: return
    m = r.choice(h)
    return t[:m.start()] + str(q if q >= 0 or r.random() < .5 else q & 0xffff) + t[m.end():]


def m_lifted(t, r):
    """randperm.py's mutations and permute.py's forms, for sources in the lifter's layout."""
    m = re.search(r'^(?!extern|struct|template|static|typedef)\w[^\n;]*\bfn_[0-9a-f]{8}\([^\n]*\{\n.*?\n\}', t, re.M | re.S)
    if not m: return
    f, w = zip(*LIFTED)
    v = r.choices(f, w)[0](m.group(0), r)
    return v and t[:m.start()] + v + t[m.end():]


MUT = [(m_lifted, 12), (m_num, 5), (m_move, 6), (m_flip, 4), (m_type, 5), (m_temp, 5), (m_inline, 3), (m_split, 2), (m_subs, 5), (m_guard, 1), (m_else, 1)]


def mutate(t, r):
    f, w = zip(*MUT)
    i = t.rfind('\n', 0, t.find('{')) + 1 if '{' in t else 0           # leave the includes alone
    head, t0 = t[:i], t[i:]
    x = t0
    for _ in range(r.choice((1, 1, 1, 2, 2, 3))):
        for _ in range(8):
            v = r.choices(f, w)[0](x, r)
            if v and v != x: x = v; break
    return head + x


def rate(o, ad, al):
    if isinstance(o, str): return None
    try:
        ob = Object(o)
        for name, section, start, size in ob.functions():
            if name == '.fn_%08x' % ad or al.get(name) == ad:
                return fine(ob.section_bytes(section)[start:start + size], tpl.o.read(ad, tpl.fs[ad]), reloc_masks(ob, section, start, size))[0]
    except Exception: pass


def load(path):
    t = Path(path).read_text()
    m = re.search(r'^// for: (\S+)[ ]*$', t, re.M)
    if not m or not tpl.GAME(t) and 'wkc2.h' not in t: return
    f = re.search(r'^// flags: (.*)', t, re.M)
    src = re.sub(r'^// (for|flags|imm): .*\n', '', t, flags=re.M).replace('//BODY\n', '')
    return m.group(1), int(m.group(1), 16), f.group(1).split() if f else ['-O2'], src


def run(path, start, flags, a, ad, tries, stall=30):
    r = random.Random(ad); IMM[:] = [tuple(map(int, x.split('>'))) for m in re.findall(r'^// imm: (.*)', Path(path).read_text(), re.M) for x in m.split()]
    pop, seen = sorted(start), set()
    first, still, n = pop[0][0], 0, 0
    while n < tries and still < stall:
        L = []
        for _ in range(200):
            v = mutate(r.choice(pop[:r.choice((1, 3, 6, 12))])[1], r)
            if v not in seen: seen.add(v); L.append(v)
            if len(L) == 64: break
        if not L: break
        n += len(L)
        R = compile_texts(dict(enumerate(L)), flags)
        al = aliases(L[0]); old = pop[0][0]
        for i, o in R.items():
            d = rate(o, ad, al)
            if d is not None: pop.append((d, L[i]))
        r.shuffle(pop); pop = sorted(pop, key=lambda x: x[0])[:14]
        still = 0 if pop[0][0] < old else still + 1
        if pop[0][0] == 0: break
    return first, pop[0], n


def main():
    p = argparse.ArgumentParser(); p.add_argument('files', nargs='+'); p.add_argument('-m', type=float, default=.1)
    p.add_argument('-n', type=int, default=2500); p.add_argument('-t', type=float, default=1e9)
    q = p.parse_args(); t0 = time.time(); OUT.mkdir(parents=True, exist_ok=True)
    log = OUT / 'log.txt'; old = log.read_text() if log.exists() else ''
    todo = []
    for f in q.files:
        x = load(f)
        if not x: continue
        a, ad, fl, src = x
        if ad in DONE: continue
        h = hashlib.sha1((src + str(q.n)).encode()).hexdigest()[:10]
        if h in old or ad not in tpl.fs: continue
        try: V = [subst(v, ad) for v in expand(src)[:60]]
        except Exception: continue
        todo.append((f, a, ad, fl, V, h))
    al = [aliases(x[4][0]) for x in todo]; T, F = {}, {}
    for k, x in enumerate(todo):
        for i, v in enumerate(x[4]): T[k, i] = v; F[k, i] = x[3]
    best = {}
    keys = list(T)
    for b in range(0, len(keys), 512):
        part = keys[b:b + 512]
        for (k, i), o in compile_texts({x: T[x] for x in part}, {x: F[x] for x in part}).items():
            d = rate(o, todo[k][2], al[k])
            if d is None: continue
            s = score(Object(o), todo[k][2], al[k])[2]
            best.setdefault(k, []).append((d, T[k, i], s))
    order = sorted((min(x[2] for x in v), k) for k, v in best.items())
    order = [k for s, k in order if s <= q.m]
    print(len(todo), 'templates,', len(order), 'within', q.m, flush=True); solved = 0
    for k in order:
        if time.time() - t0 > q.t * 60: break
        f, a, ad, fl, V, h = todo[k]
        first, (d, v), n = run(f, [(x[0], x[1]) for x in best[k]], fl, a, ad, q.n)
        solved += d == 0
        text = '// for: %s\n// flags: %s\n//BODY\n%s%s' % (a, ' '.join(fl), '' if tpl.GAME(v) else '// game\n', v)
        with log.open('a') as g: g.write('%s %s %d -> %d (%d tries) %s\n' % (h, a, first, d, n, f))
        print(a, first, '->', d, n, 'SOLVED' if d == 0 else '', flush=True)
        if d == 0:
            q2 = Path(f).parent / 'done'; q2.mkdir(exist_ok=True); (q2 / Path(f).name).write_text(text); Path(f).unlink(missing_ok=True)
        else: (OUT / (a + '.cpp')).write_text(text)
    print(solved, 'solved')


if __name__ == '__main__':
    main()
