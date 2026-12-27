import itertools
src=open(__import__('os').environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
s=open(S+'/best/00b26e04.cpp').read(); V=[]
C=['case 5: fn_00b26bd0(y, 3, p, x); break;','case 9: case 18: fn_00b26bd0(y, 2, p, x); break;','case 12: case 17: fn_00b26bd0(y, 1, p, x); break;']
i=s.index('case 5: fn'); j=s.index('default:')
for p in itertools.permutations(C): V.append(s[:i]+' '.join(p)+' '+s[j:])
go('00b26e04',V)
h='''#include "wkc2.h"
struct Dv;
extern "C" { void fn_00b78810(Dv*, u32, u32*); struct Os; extern Os g_01552ac0_; Os* fn_00c61740(Os*, const char*); void fn_00c6b7a8(Os*); Os* fn_00c6d290(Os*, u32); }
struct Rn { u32 m_0; Dv* m_4; char z[992]; int m_1000; u32 m_1004[8][32]; };
'''
V=[]
L0='extern const char lbl_0120c1e8[];\n'
for ity in ('u64','s64','int','u32'):
 for ad in ('&t->m_1004[t->m_1000][(u32)i]','&t->m_1004[t->m_1000][i]','t->m_1004[t->m_1000] + i','&(&t->m_1004[0][0])[t->m_1000 * 32 + (u32)i]','(u32*)((char*)t + (t->m_1000 * 32 + (u32)i) * 4 + 1004)','(u32*)((u32)t + (t->m_1000 * 32 + (u32)i) * 4 + 1004)','&((Rn*)((u32*)t + (t->m_1000 * 32 + (u32)i)))->m_1004[0][0]'):
  for inc in ('t->m_1000++; if (t->m_1000 > 16) ','if (++t->m_1000 > 16) '):
   for dd in ('Dv* d = t->m_4; ',''):
    x=h+L0+'void f(Rn* t) { %sfor (%s i = 0; i < 32; i++) fn_00b78810(%s, (u32)i, %s); %sfn_00c6b7a8(fn_00c61740(fn_00c6d290(fn_00c61740(fn_00c61740(fn_00c61740(&g_01552ac0_, "[me] meRenderEngine::PushRenderState error: "), "stack over flow = "), "stack size("), 16), lbl_0120c1e8)); }\n// as ._Z1fP2Rn 00b59db8\n'%(dd,ity,'d' if dd else 't->m_4',ad,inc)
    V.append(x)
go('00b59db8',V)
V=[]
s=open(S+'/keep/hj_00b59ccc.cpp').read()
A0='*(u32*)((char*)t + (t->m_1000 * 32 + (u32)i) * 4 + 1004)'; assert A0 in s
for a in ('((Rn*)((u32*)t + (t->m_1000 * 32 + (u32)i)))->m_1004[0][0]','*(&t->m_1004[t->m_1000][0] + (u32)i)','g3(t->m_1004[0], t->m_1000 * 32 + (u32)i)','g3(t->m_1004[t->m_1000], i)','g4(t, t->m_1000 * 32 + (u32)i)','g5(&t->m_1000, t->m_1000 * 32 + (u32)i)','((Nx*)((u32*)&t->z[0] + (t->m_1000 * 32 + (u32)i)))->v'):
 for gx in ('Dv* v = t->m_4;  for','for'):
  y=s.replace(A0,a).replace('Dv* v = t->m_4;  for',gx).replace('void f(Rn*','static inline u32 g3(const u32* p, u32 i) { return p[i]; }\nstatic inline u32 g4(const Rn* t, u32 i) { return *(&t->m_1004[0][0] + i); }\nstruct Sx { int d; u32 v[256]; }; static inline u32 g5(const int* p, u32 i) { return ((Sx*)p)->v[i]; }\nstruct Nx { char z[996]; u32 v; };\nvoid f(Rn*')
  if gx=='for': y=y.replace('10(v,','10(t->m_4,').replace('v->m_100','t->m_4->m_100')
  V.append(y)
go('00b59ccc',V)
print('-----')
V=[]
i0=0
for ity in ('u64','s64'):
 for ad in ('&t->m_1004[t->m_1000][(u32)i]','t->m_1004[t->m_1000] + i','&(&t->m_1004[0][0])[t->m_1000 * 32 + (u32)i]'):
   for inc in ('if (++t->m_1000 > 16) ',):
    for dd in ('Dv* d = t->m_4; ','Dv* const d = t->m_4; Rn* const q = t; '):
     for lp in ('for (%s i = 0; i < 32; i++) fn_00b78810(d, (u32)i, %s);','%s i = 0; do { fn_00b78810(d, (u32)i, %s); i++; } while (i != 32);'):
      V.append(h+L0+'void f(Rn* t) { %s%s %sfn_00c6b7a8(fn_00c61740(fn_00c6d290(fn_00c61740(fn_00c61740(fn_00c61740(&g_01552ac0_, "[me] meRenderEngine::PushRenderState error: "), "stack over flow = "), "stack size("), 16), lbl_0120c1e8)); }\n// as ._Z1fP2Rn 00b59db8\n'%(dd,lp%(ity,ad),inc))
go('00b59db8',V)
s=open(S+'/best/00b26e04.cpp').read(); V=[]
C=['case 5: g(y, 3, p, x); break;','case 9: case 18: g(y, 2, p, x); break;','case 12: case 17: g(y, 1, p, x); break;']
i=s.index('void f(')
for p in itertools.permutations(C):
 for df in (0,1):
  for g in ('static inline void g(u32 a, u8 k, void* b, void* c) { fn_00b26bd0(a, k, b, c); }\n','#define g fn_00b26bd0\n'):
   d='default: __asm__ volatile ("tw 31,1,1"); break; '
   V.append(s[:i]+g+'void f(T* t, char* a, X* x, u32 y) { char* p = a + t->o; switch (t->k) { '+(d if df else '')+' '.join(p)+' '+('' if df else d)+'} }\n// as ._Z1fP1TPcP1Xj 00b26e04\n')
r,D=bat.score('00b26e04',V,fl=['-O2']); print(r)
bat.show('00b26e04',D[4],500)
