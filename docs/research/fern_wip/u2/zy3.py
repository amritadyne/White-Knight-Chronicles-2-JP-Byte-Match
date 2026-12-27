exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
IN='static inline void pop(Bf* b) { b->m_68--; b->m_64 -= b->m_0[b->m_68].b; }\n'
for rt in ('s64','u32'):
 h='struct Bf { struct E { u32 a, b; } m_0[8]; u32 m_64; int m_68; }; struct Lk { int z; int m_4, m_8; void* m_12; void* m_16; }; struct Dv { int m_0; int z[2]; Lk* m_12; };\n'+stub(rt,'stub_00a3d7b4','void*, u64, void*, Bf*, u32*')+stub(rt,'stub_00a3d91c','void*, Bf*, u32*')+IN
 for lim in ('u32 l = b->m_64; if (l > 1603) l = 1603;','u32 l = b->m_64 > 1603 ? 1603 : b->m_64;'):
  for wh in ('while (b->m_64 > l) { pop(b); if (!b->m_68) return 0; }','while (b->m_64 > l) { b->m_68--; b->m_64 -= b->m_0[b->m_68].b; if (b->m_68 == 0) return 0; }'):
   for ee in ('Bf::E* e = b->m_0 + b->m_68; e--;','Bf::E* e = &(&b->m_0[b->m_68])[-1];','Bf::E* e = (Bf::E*)((char*)b + b->m_68 * 8 - 8);'):
    for ord_ in (0,1):
     w2='while (b->m_64 > 4096) { %s if (e->b %s d) { e->b -= d; b->m_64 -= d; break; } pop(b); }'%((ee+' u32 d = b->m_64 - 4096;') if ord_ else 'u32 d = b->m_64 - 4096; '+ee,'>')
     a='{ %s r = stub_00a3d91c(c->m_12->m_16, b, o); }'%w2
     z='{ %s %s Lk* k = c->m_12; r = stub_00a3d7b4(k->m_16, ((u64)k->m_4 << 32) | (u32)k->m_8, k->m_12, b, o); }'%(lim,wh)
     O.append((h,'if (!b->m_68 || !b->m_64) return 0; *o = 0; u32 r; if (c->m_0 == 0) %s else if (c->m_0 == 1) %s else r = 4; return r;'%(a,z)))
A('00a4db34','Dv* c, Bf* b, u32* o','P2DvP2BfPj',O,'u32',1500)
