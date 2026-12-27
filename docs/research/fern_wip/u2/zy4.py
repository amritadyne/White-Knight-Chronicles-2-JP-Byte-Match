exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
IN='static inline void pop(Bf* b) { b->m_68--; b->m_64 -= b->m_0[b->m_68].b; }\n'
rt='s64'
h='struct Bf { struct E { u32 a, b; } m_0[8]; u32 m_64; int m_68; }; struct Lk { int z; int m_4, m_8; void* m_12; void* m_16; }; struct Dv { int m_0; int z[2]; Lk* m_12; };\n'+stub(rt,'stub_00a3d7b4','void*, u64, void*, Bf*, u32*')+stub(rt,'stub_00a3d91c','void*, Bf*, u32*')+IN
wh='while (b->m_64 > l) { pop(b); if (!b->m_68) return 0; }'
IN2='static inline void trim(Bf* b, u32 m) { while (b->m_64 > m) { Bf::E* e = b->m_0 + b->m_68; e--; u32 d = b->m_64 - m; if (e->b >= d) { e->b -= d; b->m_64 -= d; break; } pop(b); } }\n'
for ee in ('Bf::E* e = b->m_0 + b->m_68; e--; u32 d = b->m_64 - 4096;','u32 d = b->m_64 - 4096; Bf::E* e = b->m_0 + b->m_68; e--;','IN'):
 for pre in ('*o = 0; ','int k = c->m_0; *o = 0; u32 n = b->m_64; ','*o = 0; u32 n = b->m_64; '):
  for l in (('u32 l = b->m_64; if (l > 1603) l = 1603;','u32 l = n; if (l > 1603) l = 1603;') if 'n =' in pre else ('u32 l = b->m_64; if (l > 1603) l = 1603;',)):
   for idd in ('(u32)k->m_8 | ((u64)k->m_4 << 32)','((u64)(u32)k->m_4 << 32) | (u32)k->m_8'):
    for g in ('d <= e->b','e->b >= d'):
     w2='trim(b, 4096);' if ee=='IN' else 'while (b->m_64 > 4096) { %s if (%s) { e->b -= d; b->m_64 -= d; break; } pop(b); }'%(ee,g)
     if 'n =' in pre: w2=w2.replace('while (b->m_64 >','while (n >',0)
     a='{ %s r = stub_00a3d91c(c->m_12->m_16, b, o); }'%w2
     z='{ %s %s Lk* k = c->m_12; r = stub_00a3d7b4(k->m_16, %s, k->m_12, b, o); }'%(l,wh,idd)
     cc='c->m_0' if 'int k' not in pre else 'k'
     O.append((h+(IN2 if ee=='IN' else ''),'if (!b->m_68 || !b->m_64) return 0; %su32 r; if (%s == 0) %s else if (%s == 1) %s else r = 4; return r;'%(pre,cc,a,cc,z)))
A('00a4db34','Dv* c, Bf* b, u32* o','P2DvP2BfPj',O,'u32',1500)
