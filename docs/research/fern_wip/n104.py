import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
s=open(S+'/x6.cpp').read()
A=[l for l in s.split('\n') if 'void insert_index' in l][0]
Ts=[('u16* t = indices(); u32 ta = (u32)t;','ta'),('u16* t = indices();','(u32)t'),('u32 ta = (u32)block->base + table; u16* t = (u16*)ta;','ta'),('u32 ta = ind(); u16* t = (u16*)ta;','ta'),('u16* t = indices(); u16* const t0 = t;','(u32)t0'),('u16* t = (u16*)((u32)block->base + table); u32 ta = (u32)t;','ta')]
Ms=['u32 m = n();','const u32 m = n();','u16 m = n();','const u16 m = n();','u32 m = used.count;','u16 m = used.count;','int m = n();','u16 c = n(); u32 m = c;']
Ps=['t = (u16*)(pos * 2 + TA);','t = (u16*)(TA + pos * 2);','t = (u16*)(TA + pos * sizeof(u16));','t += pos;','t = &t[pos];','t = pos + t;']
Cs=['i <= m','m >= i','!(i > m)','!(m < i)','(u32)i <= (u32)m','i < m + 1']
J=[]
for (t,ta) in Ts:
  for m in Ms:
    for p in Ps:
      for c in Cs:
        for sz in ('(m - pos) * sizeof(u16)',):
          b='void insert_index(cache_entry* e) { %s u32 key = e->key; %s u32 pos = 0; if (m != 0) { pos = upper(block->base, t, m, key); if (n() > pos && key >= entry(t[pos])->key) pos++; } if (m >= pos) { %s fn_00bc2ef0(t + 1, t, %s); *t = index(e); for (u16 i = pos; %s; i++, t++) { cache_entry* x = entry(*t); if (x != 0) x->at = i; } } }'%(t,m,p.replace('TA',ta),sz,c)
          J.append((s.replace(A,'u32 ind() { return (u32)block->base + table; }\n'+b),(t[:30],m,p,c)))
random.seed(3); random.shuffle(J); J=J[:1100]
run('00c0463c','fn_00c0463c',J,['-O2'],6)
