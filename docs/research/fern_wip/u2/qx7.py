exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
h='''struct Li { u32 m_0, m_4, m_8; };
struct Tm { char z[16]; u32 m_16; char y[34]; u16 m_54; char x[4]; u32 m_60; };
struct Sg { u16 id; char z[18]; };
struct Ms { char z[16]; u32 m_16; char y[36]; u32 m_56; };
struct Dc { char z[20]; u16 m_20; u16 m_22; char y[8]; };
struct Ei { u32 o; u32 z; }; struct At { u16 k, v; };
static inline char* el(const Tm* t, u32 i) { return (char*)t + i + t->m_16; }
'''
M1='u32 m = 0; for (u32 j = 0; j < n; j++) { switch (a[j].k) { case 5: m |= 1; break; case 7: m |= 2; break; case 9: m |= 4; break; case 11: m |= 8; break; } } '
M2='u32 m = 0; for (u32 j = 0; j < n; j++) { u16 k = a[j].k - 13; if (k <= 10) m |= 1 << k; } '
M3='u32 m = 0; for (u32 j = 0; j < n; j++) { u16 k = a[j].k; if ((u16)(k - 13) <= 10) m |= 1 << (k - 13); } '
M4='u32 m = 0; for (u32 j = 0; j < n; j++) { switch (a[j].k) { %s } } '%' '.join('case %d: m |= %d; break;'%(i+13,1<<i) for i in range(11))
def mk(M):
 for ms in ('Ms* e = s->id < t->m_54 ? (Ms*)el(t, ((Ei*)el(t, t->m_60))[s->id].o) : 0; ','Ms* e = 0; if (s->id < t->m_54) e = (Ms*)el(t, ((Ei*)el(t, t->m_60))[s->id].o); '):
  for dc in ('Dc* d = (Dc*)((char*)e + e->m_16 + e->m_56); ','char* q = (char*)e + e->m_16; Dc* d = (Dc*)(q + e->m_56); '):
   for an in ('u32 n = d->m_20; At* a = (At*)((char*)(d + 1) + (u8)d->m_22 * 16); ','u32 n = d->m_20; At* a = (At*)((char*)(d + 1) + (d->m_22 & 255) * 16); '):
    for lp in ('Sg* s = (Sg*)el(t, l->m_8); for (u32 i = 0; i < l->m_4; i++, s++) { ','Sg* s = (Sg*)el(t, l->m_8); u32 c = l->m_4; for (u32 i = 0; i != c; i++, s++) { ','u32 c = l->m_4; Sg* s = (Sg*)el(t, l->m_8); for (u32 i = 0; i < c; i++, s++) { '):
     O.append((h,'u32 r = 0; '+lp+ms+dc+an+M+'r |= m; } return r;'))
for M in (M1,): mk(M)
A('00b5dd18','Tm* t, Li* l','P2TmP2Li',O,'u32',900)
O=[]
for M in (M2,M3,M4): mk(M)
A('00b5de60','Tm* t, Li* l','P2TmP2Li',O,'u32',900)
