import itertools,re,os; S=os.environ['S']; import fl
W='#include "wkc2.h"\n'
V=[]
H=W+'struct Pm { u32 z[3]; int m_12; u32 y[9]; u32 m_52; }; struct Mt { u32 z[5]; int m_20; Pm** m_24; };\n'
for o in ('u32 z[7]; u32 m_28; Mt** m_32; u32 y; u32 m_40[8];',):
 for cn,ck in (('int','k <= 4'),('u32','k < 5'),('int','(u32)k <= 4')):
  for T in ('int','u32'):
   for acc in ('p->m_40[k]++;','{ u32* q = &p->m_40[k]; *q = *q + 1; }','(*(p->m_40 + k))++;'):
    for l in ('for (u32 i = 0; i < p->m_28; i++) { Mt* m = p->m_32[i]; for (int j = 0; j < m->m_20; j++) { Pm* a = m->m_24[j]; if (a->m_12 == 8) { K k = a->m_52; if (C) A } } }',
      'u32 n = p->m_28; for (u32 i = 0; i < n; i++) { Mt* m = p->m_32[i]; int c = m->m_20; for (int j = 0; j < c; j++) { Pm* a = m->m_24[j]; if (a->m_12 == 8) { K k = a->m_52; if (C) A } } }',
      'u32 n = p->m_28; for (u32 i = 0; i < n; i++) { Mt* m = p->m_32[i]; int c = m->m_20; Pm** v = m->m_24; for (int j = 0; j < c; j++) { Pm* a = v[j]; if (a->m_12 != 8) continue; K k = a->m_52; if (C) A } }',
      'u32 n = p->m_28; Mt** w = p->m_32; for (u32 i = 0; i < n; i++) { Mt* m = w[i]; int c = m->m_20; Pm** v = m->m_24; for (int j = 0; j < c; j++) { Pm* a = v[j]; if (a->m_12 == 8) { K k = a->m_52; if (C) A } } }'):
     V.append(H+'struct Ob { %s };\nvoid f(Ob* p) { %s }\n// as ._Z1fP2Ob 00b23834\n'%(o,l.replace('K k',cn+' k').replace('(C)','(%s)'%ck).replace(' A ',' '+acc+' ').replace('int j','%s j'%T).replace('int c','%s c'%T)))
fl.fl('00b23834',V)
V=[]
for a in ('(n + 15) & ~15','(n + 15) & 0xfffffff0','((n + 15) / 16) * 16'):
 for t in ('u32 r = p->b & 15; if (r) { u32 q = p->b + (16 - r); if (q > p->c) TR else p->b = q; } u32 q = p->b; u32 e = q + (A); if (e > p->c) { TR return 0; } p->b = e; return (void*)q;',
  'if (!al(p, 16)) TR u32 q = p->b; u32 e = q + (A); if (e > p->c) { TR return 0; } p->b = e; return (void*)q;',
  'al2(p, 16); u32 q = p->b; u32 e = q + (A); if (e > p->c) { TR return 0; } p->b = e; return (void*)q;',
  'al2(p, 16); return g(p, A);','al2(p, 16); n = A; return g(p, n);'):
  for pt in ('Hp* p','volatile Hp* p_c'):
   V.append(W+'#define TR __asm__ volatile ("tw 31,1,1");\nstruct Hp { u32 a, b, c; };\nstatic inline bool al(Hp* p, u32 k) { u32 r = p->b %% k; if (r) { u32 q = p->b + (k - r); if (q > p->c) return false; p->b = q; } return true; }\nstatic inline void al2(Hp* p, u32 k) { u32 r = p->b %% k; if (r) { u32 q = p->b + (k - r); if (q > p->c) { TR } else p->b = q; } }\nstatic inline void* g(Hp* p, u32 n) { u32 q = p->b; u32 e = q + n; if (e > p->c) { TR return 0; } p->b = e; return (void*)q; }\nvoid* f(%s, u32 n) { %s%s }\n// as ._Z1fP2Hpj 00b2f1e4\n'%(pt,'Hp* p = (Hp*)p_c; ' if '_c' in pt else '',t.replace('A;',a+';').replace('(A)','(%s)'%a).replace('A)',a+')')))
fl.fl('00b2f1e4',V)
V=[]
for t in ('u32 r = 0; if (h <= 127) r = (u32)&p->e[h]; Nd* q = (Nd*)r;','Nd* q = 0; if (h <= 127) q = &p->e[h];','Nd* q = p->at(id);','Nd* q = p->at2(h);'):
 for id_ in ('u16 h = id >> 16; ','u32 h = id >> 16; '):
  for c in ('if (q->m_2 != (u16)id) TR','if (q->m_2 == (id & 0xffff)) ; else TR','if ((u16)id != q->m_2) TR'):
   for e in ('if (q->m_1 == 0) { fn_00b2ac1c(&p->x, q->m_24); q->m_1 = 1; }','if (!q->m_1) { p->x.ps(q->m_24); q->m_1 = true; }'):
    V.append(W+'#define TR __asm__ volatile ("tw 31,1,1");\nstruct Pm; extern "C" void fn_00b2ac1c(void*, u32);\nstruct Xx { u32 a[192]; void ps(u32 k) { fn_00b2ac1c(this, k); } }; struct Nd { u8 z; u8 m_1; u16 m_2; u32 y[5]; u32 m_24; u32 w[3]; }; struct Pl { u32 a, b; Xx x; Nd e[128]; Nd* at2(u16 i) { Nd* r = 0; if (i <= 127) r = &e[i]; return r; } Nd* at(u32 k) { Nd* r = 0; u16 i = k >> 16; if (i <= 127) r = &e[i]; return r; } };\nvoid f(Pl** pp, u32 id) { Pl* p = *pp; %s%s %s %s }\n// as ._Z1fPP2Plj 00b26b44\n'%(id_,t,c,e))
fl.fl('00b26b44',V)
