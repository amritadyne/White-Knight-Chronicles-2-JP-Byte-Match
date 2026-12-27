exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
for idf in ('struct Pp { int a, b; };','typedef u64 Pp;'):
 h='struct Bf { struct E { u32 a, b; } m_0[8]; u32 m_64; int m_68; }; '+idf+' struct Lk { int z; int m_4, m_8; void* m_12; void* m_16; }; struct Dv { int m_0; int z[2]; Lk* m_12; };\n'+stub('int','stub_00a3d7b4','void*, u64, void*, Bf*, u32*')+stub('int','stub_00a3d91c','void*, Bf*, u32*')
 if 'typedef' in idf: continue
 for lim in ('u32 l = n; if (l > 1603) l = 1603;','u32 l = n > 1603 ? 1603 : n;'):
  for wh in ('while (n > l) { b->m_68--; n -= b->m_0[b->m_68].b; b->m_64 = n; if (!b->m_68) return 0; }','while (b->m_64 > l) { b->m_68--; b->m_64 -= b->m_0[b->m_68].b; if (!b->m_68) return 0; }','while (b->m_64 > l) { b->m_64 -= b->m_0[--b->m_68].b; if (b->m_68 == 0) return 0; }'):
   for w2 in ('while (b->m_64 > 4096) { u32 d = b->m_64 - 4096; Bf::E* e = &b->m_0[b->m_68 - 1]; if (e->b > d) { e->b -= d; b->m_64 -= d; break; } b->m_68--; b->m_64 -= b->m_0[b->m_68].b; }','while (b->m_64 > 4096) { u32 d = b->m_64 - 4096; if (b->m_0[b->m_68 - 1].b > d) { b->m_0[b->m_68 - 1].b -= d; b->m_64 -= d; break; } b->m_68--; b->m_64 -= b->m_0[b->m_68].b; }'):
    for call in ('((u64)k->m_4 << 32) | (u32)k->m_8',):
     a='{ %s Lk* k = c->m_12; return stub_00a3d91c(k->m_16, b, o); }'%w2
     z='{ %s %s Lk* k = c->m_12; return stub_00a3d7b4(k->m_16, %s, k->m_12, b, o); }'%(lim,wh,call)
     for u in ('if (c->m_0 == 0) %s else if (c->m_0 == 1) %s return 4;'%(a,z),'switch (c->m_0) { case 0: %s case 1: %s } return 4;'%(a,z)):
      O.append((h,'if (!b->m_68 || !b->m_64) return 0; *o = 0; u32 n = b->m_64; '+u))
A('00a4db34','Dv* c, Bf* b, u32* o','P2DvP2BfPj',O,'u32',1500)
