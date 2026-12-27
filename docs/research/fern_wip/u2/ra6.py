import os,re,itertools
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
h='''#include "wkc2.h"
struct Tm { char z[16]; u32 m_16; char y[30]; u16 m_50; char x[12]; u32 m_64; u32 m_68; u32 m_72; };
extern "C" RT fn_00bc8580(void*, const void*, u32);
struct M3 { float f[12]; };
static inline char* f3(const void* t, u32 i, u32 b) { return (char*)t + i + b; }
static inline char* f4(const void* t, u32 b, u32 i) { return (char*)t + i + b; }
static inline char* f6(u32 t, u32 i, u32 b) { return (char*)(t + i + b); }
static inline u32 mn(u32 a, u32 b) { return a < b ? a : b; }
static inline u32 mx(u32 a, u32 b) { return a > b ? b : a; }
static inline const u32& mr(const u32& a, const u32& b) { return b < a ? b : a; }
static inline M3* e1(const Tm* t) { return (M3*)f3(t, t->m_72, t->m_16); }
static inline M3* e2(const Tm* t) { const Tm* q = t; return (M3*)f3(q, t->m_72, t->m_16); }
static inline M3* e3(const Tm* t) { u32 b = (u32)t; return (M3*)(b + t->m_72 + t->m_16); }
static inline void c1(M3* o, const M3* s, u32 n) { fn_00bc8580(o, s, n * sizeof(M3)); }
static inline void c2(void* o, const void* s, int n) { fn_00bc8580(o, s, n * 48); }
'''
V=[]
E=['f3(t, t->m_72, t->m_16)','f4(t, t->m_16, t->m_72)','f6((u32)t, t->m_72, t->m_16)','e1(t)','e2(t)','e3(t)','f3(q, t->m_72, t->m_16)','f6((u32)q, t->m_72, t->m_16)']
for rt in ('void','void*'):
 for e in E:
  for n in ('u32 n = t->m_50; if (n > m) n = m;','u32 n = mn(t->m_50, m);','u32 n = mx(t->m_50, m);','u32 n = mr(t->m_50, m);','int k = t->m_50; u32 n = mx(k, m);','u32 k = t->m_50; u32 n = m; if (k <= m) n = k;','u32 n = m; if (t->m_50 <= m) n = t->m_50;','u32 k = t->m_50; u32 n = k > m ? m : k;'):
   for c in ('c1((M3*)o, (const M3*)EE, n);','c2(o, EE, n);','fn_00bc8580(o, EE, n * 48);'):
    for sg,mg in (('void* o','Pv'),('M3* o','P2M3')):
     pre='const Tm* q = t; ' if 'q,' in e or ')q' in e else ''
     V.append(h.replace('RT',rt)+'void f(const Tm* t, %s, u32 m) { %s%s %s }\n// as ._Z1fPK2Tm%sj 00b60c30\n'%(sg,pre,n,c.replace('EE',e),mg))
go('00b60c30',V)
print('----')
V=[]
E+=['f3(u, u->m_72, u->m_16)','f3(t, t->m_72, t->m_16)']
for sv in ('volatile u32 m_64; volatile u32 m_68; volatile u32 m_72','u32 m_64, m_68; volatile u32 m_72'):
 for b in ('volatile u32 m_16','u32 m_16'):
  for e in E:
   for n in ('u32 n = t->m_50; if (n > m) n = m;','u32 n = mn(t->m_50, m);','u32 n = mx(t->m_50, m);','int k = t->m_50; u32 n = mx(k, m);'):
    for c in ('fn_00bc8580(o, EE, (n * 48) & ~15);','c3(o, EE, n);','c4(o, EE, n * 48);','fn_00bc8580(o, EE, n * 48);'):
     hh=h.replace('RT','void').replace('u32 m_16;',b+';').replace('u32 m_64; u32 m_68; u32 m_72',sv)+'static inline void c3(void* o, const void* s, u32 n) { fn_00bc8580(o, s, (n * 48) & ~15); }\nstatic inline void c4(void* o, const void* s, u32 n) { fn_00bc8580(o, s, n & ~15); }\n'
     pre='const Tm* q = t; ' if 'q,' in e or ')q' in e else 'const Tm* const u = t; ' if '(u,' in e else ''
     V.append(hh+'void f(const Tm* t, void* o, u32 m) { %s%s %s }\n// as ._Z1fPK2TmPvj 00b60c30\n'%(pre,n,c.replace('EE',e)))
go('00b60c30',V)
