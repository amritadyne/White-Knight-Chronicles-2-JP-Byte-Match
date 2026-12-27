import itertools
src=open(__import__('os').environ['S']+'/u2/qz9.py').read(); exec(src[:src.index("V=[]\nfor a in")])
h=h.replace('u16 m_50;','u16 m_50;')
A='(const int*)f3(t, t->m_64, t->m_16)'; A4='(const int*)f4(t, t->m_16, t->m_64)'
FF='static inline int g1(const Tm* t, int id) { %s }\nstatic inline u16 g2(const Tm* t, int id) { %s }\nstatic inline int g3(const Tm* t, const int* p, int id) { %s }\nstatic inline u16 g4(const Tm* t, const int* p, int id) { %s }\n'
V=[]
B=['int n = t->m_50; const int* p = %s; for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n;','u16 n = t->m_50; const int* p = %s; int r = n; for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return r;','u16 n = t->m_50; const int* p = %s; int r = n; for (u16 i = 0; i != n; i++) if (p[i] == id) { r = i; break; } return r;','u16 n = t->m_50; const int* p = %s; int r = n; u16 i = 0; for (; i != n; i++) if (p[i] == id) { r = i; break; } return r;']
import re
gb=open(S+'/gm/u2_00b60a50.cpp').read(); gb=gb[gb.index('int f('):]; gb=gb[gb.index('{')+1:gb.rindex('}')]
B.insert(0,gb.replace(A,'%s').replace(A4,'%s'))
for b in B:
 if '%s' not in b: continue
 for a in (A,'(const int*)((char*)t->m_64 + (u32)t + t->m_16)','(const int*)(t->m_64 + (u32)t + t->m_16)'):
  b0=b.replace('%s',a); bp=re.sub(r'const int\* p = %s; ?','',b)
  hh=h+FF%(b0,b0,bp,bp)
  for lp in ('for (u32 i = 0; i != c; i++) o[i] = G(ids[i]);','for (u32 i = 0; i != c; i++, ids++, o++) *o = G(*ids);','for (u32 i = 0; i < c; i++) o[i] = G(ids[i]);','for (u32 i = 0; i < c; i++, ids++, o++) *o = G(*ids);','for (u32 i = 0; i < c; i++) { int id = ids[i]; o[i] = G(id); }'):
   for g in ('g1(t, ','g2(t, ','g3(t, p, ','g4(t, p, '):
    pre='if (c) { const int* p = %s; '%a if 'p,' in g else ''
    V.append(hh+'void f(const Tm* t, const int* ids, u16* o, u32 c) { '+pre+lp.replace('G(',g)+(' }' if pre else '')+' }\n// as ._Z1fPK2TmPKiPtj 00b60d44\n')
go('00b60d44',V)
h2='''#include "wkc2.h"
extern "C" u32 fn_00b63da8(const char*);
struct Hd { char z[16]; u32 m_16; char y[32]; u32 m_52; }; struct Ls { char z[10]; u16 m_10; u32 y; u32 m_16; };
static inline char* f3(const void* t, u32 i, u32 b) { return (char*)t + i + b; }
static inline char* f4(const void* t, u32 b, u32 i) { return (char*)t + i + b; }
static inline char* f5(u32 i, const void* t, u32 b) { return (char*)(i + (u32)t + b); }
'''
V=[]
FB=['for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n;','for (u32 i = 0; i < n; i++) if (p[i] == id) return (u16)i; return n;','for (u32 i = 0; i != n; i++) if (p[i] == id) return i; return n;','for (int i = 0; i < n; i++) if (p[i] == id) return i; return n;']
for ls in ('Ls* l = t->m_52 ? (Ls*)f3(t, t->m_52, t->m_16) : 0; if (!l) return 0; ','if (!t->m_52) return 0; Ls* l = (Ls*)f3(t, t->m_52, t->m_16); if (!l) return 0; ','if (!t->m_52) return 0; Ls* l = (Ls*)f3(t, t->m_52, t->m_16); if (l == 0) return 0; '):
 for ps in ('f3(t, l->m_16, t->m_16)','f5(l->m_16, t, t->m_16)'):
  for fb in FB:
   for rt in ('int','u16'):
    for nt in ('u16','int','u32'):
     for idt in ('int',):
      hh=h2+'static inline %s fd(const int* p, %s n, int id) { %s }\n'%(rt,nt,fb)
      V.append(hh+'int f(const Hd* t, const char* s) { int id = fn_00b63da8(s); '+ls+'return fd((const int*)%s, l->m_10, id); }\n// as ._Z1fPK2HdPKc 00b63c9c\n'%ps)
      V.append(hh+'int f(const Hd* t, const char* s) { int id = fn_00b63da8(s); '+ls+'u16 n = l->m_10; const int* p = (const int*)%s; '%ps+fb+' }\n// as ._Z1fPK2HdPKc 00b63c9c\n')
go('00b63c9c',V)
