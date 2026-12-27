import itertools
src=open(__import__('os').environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
h='''#include "wkc2.h"
struct Tm { char z[16]; u32 m_16; char y[30]; u16 m_50; char x[12]; u32 m_64; u32 m_68; u32 m_72; };
static inline char* f3(const void* t, u32 i, u32 b) { return (char*)t + i + b; }
static inline char* f4(const void* t, u32 b, u32 i) { return (char*)t + i + b; }
static inline u16 fd(const int* p, u16 n, int id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int fe(const int* p, u16 n, int id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline u32 ff(const int* p, u32 n, int id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int fg(const int* p, int n, int id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int fh(const int* p, int n, int id) { u16 i; for (i = 0; i != n; i++) if (p[i] == id) break; return i; }
static inline u16 fi(const int* p, int n, int id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int fj(const Tm* t, const int* p, int id) { u16 n = t->m_50; for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
static inline int fk(const int* p, const u16& n, int id) { for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n; }
'''
V=[]
for a in ('f3(t, t->m_64, t->m_16)','f4(t, t->m_16, t->m_64)'):
 for w in ('fd','fe','ff','fg','fh','fi','fj','fk'):
  for pr in ('return %s(P, t->m_50, id);','const int* p = P; return %s(p, t->m_50, id);','u16 n = t->m_50; return %s(P, n, id);','int n = t->m_50; return %s(P, n, id);'):
   if w=='fj': pr=pr.replace('(P, t->m_50','(t, P').replace('(p, t->m_50','(t, p').replace('(P, n','(t, P')
   for rt in ('int','s64'):
    V.append(h+'%s f(const Tm* t, int id) { %s }\n// as ._Z1fPK2Tmi 00b60a50\n'%(rt,(pr%w).replace('P','(const int*)'+a)))
 for bd in ('u16 r = n; u16 i = 0; for (; i != n; i++) if (p[i] == id) { r = i; break; } return r;','int r = n; u16 i = 0; for (; i != n; i++) if (p[i] == id) { r = i; break; } return r;','int r = n; for (u16 i = 0; i != r; i++) if (p[i] == id) return i; return r;','u16 i = 0; while (i != n && p[i] != id) i++; return i;','int r = n; for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return r;','u16 r = n; for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return r;'):
  for nt in ('u16','int','u32'):
   V.append(h+'int f(const Tm* t, int id) { %s n = t->m_50; const int* p = (const int*)%s; %s }\n// as ._Z1fPK2Tmi 00b60a50\n'%(nt,a,bd))
   V.append(h+'int f(const Tm* t, int id) { const int* p = (const int*)%s; %s n = t->m_50; %s }\n// as ._Z1fPK2Tmi 00b60a50\n'%(a,nt,bd))
go('00b60a50',V)
