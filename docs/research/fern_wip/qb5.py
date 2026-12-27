exec(open('/tmp/claude-0/s/551377546439/scratchpad/qb3.py').read().split('print(len(L))')[0])
b=L[160]; F.clear(); L=[]
i=b.rindex('void f(T* t) {'); j=b.index('while (*pp)'); print(b[i:j]); tl=b[j:]
P0=b[:i]
import itertools
pa={'p':'s8 pri = -128;','t':'s64 tm = t->a512 + t->a496;','b':'Op** best = 0;','c':'u32 cnt = 0;','d':'s64 bd = 0;','n':'Op* can[1] = { 0 };'}
for dc in ('','s64 d; ','Op* w; ','s8 old; ','Op* o; '):
 for o in itertools.permutations('ptbcdn'):
  if o.index('p')>o.index('c') or o.index('p')>o.index('t'): continue
  for tw in (0,1):
    t=tl
    if dc=='s64 d; ': t=t.replace('s64 d = tm','d = tm')
    if dc=='Op* w; ': t=t.replace('Op* w = *pp','w = *pp')
    if dc=='s8 old; ': t=t.replace('s8 old = pri','old = pri')
    if dc=='Op* o; ': t=t.replace('{ Op* o; while','{ while')
    L.append(P0+'void f(T* t) { '+dc+'int n = t->al->n; u8* buf = (u8*)__builtin_alloca(n); fn_00bc8580(buf, t->p, n); '+' '.join(pa[k] for k in o)+(' Op** const hd = &t->q; Op** pp = hd; ' if tw else ' Op** pp = &t->q; Op** const hd = pp; ')+t)
print(len(L)); add(a,L[:1500]); run(1500)
