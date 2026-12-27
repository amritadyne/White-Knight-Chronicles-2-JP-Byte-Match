exec(open(__import__('os').environ['S']+'/u2/qd5.py').read().split("for a in ('00b5ce1c'")[0])
B={'00b5c6a8':'u16 t = e->t; u16 k = t - 13; if (k <= 10) r |= 1 << (t - 13);','00b5c5f8':'switch (e->t) { case 5: r |= 1; continue; case 7: r |= 2; continue; case 9: r |= 4; continue; case 11: r |= 8; continue; }'}
for a in B:
  V=[]
  HT=['u16 m_20, m_22;','u32 m_20 : 16, m_22 : 16;','u32 m_20 : 16; u16 m_22;','int m_20 : 16; u16 m_22;','volatile u16 m_20; u16 m_22;']
  for ht in HT:
   for x in ('u32 n = h->m_20; for (; n; n--, e++) {','int n = h->m_20; for (; n; n--, e++) {','for (u32 i = 0; i < h->m_20; i++, e++) {','for (int i = 0; i < h->m_20; i++, e++) {','u32 n = h->m_20; for (u32 i = 0; i < n; i++, e++) {'):
    for pr in ('char* w = (char*)(h + 1); w += h->m_22 * 16; En* e = (En*)w; ','u32 m2 = h->m_22; char* w = (char*)(h + 1); w += m2 * 16; En* e = (En*)w; '):
     V.append('#include "wkc2.h"\nstruct Hh { char z[20]; %s int y[2]; }; struct En { u16 t, v; }; struct Rs { char z[16]; u32 m_16; char y[36]; u32 m_56; };\nu32 f(Rs* p) { u32 r = 0; char* a = (char*)p + p->m_16; Hh* h = (Hh*)(a + p->m_56); %s%s %s } return r; }\n// as ._Z1fP2Rs %s\n'%(ht,pr,x,B[a],a))
  r,D=bat.score(a,V,fl=['-O2']); print(r); tr(a,V,600)
