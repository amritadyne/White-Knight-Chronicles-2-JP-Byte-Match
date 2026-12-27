import bat,os,itertools
S=os.environ['S']
h='''#include "wkc2.h"
struct Dv { char z[92]; char* m_92; char* m_96; char* m_100; };
extern "C" { void fn_00b79c10(Dv*, u32, u32); void fn_00b82fa0(char*); struct Os; extern Os g_01552ac0_; Os* fn_00c61740(Os*, const char*); void fn_00c6b7a8(Os*); }
struct Rn { u32 m_0; Dv* m_4; char z[992]; int m_1000; u32 m_1004[8][32]; };
struct Rw { char z[1004]; u32 v; };
'''
E='fn_00c6b7a8(fn_00c61740(fn_00c61740(&g_01552ac0_, "[me] meRenderEngine::PopRenderState error : "), "stack under flow"));'
O=[]
A=['((Rn*)w)->m_1004[t->m_1000][i]','*(u32*)((char*)t + (t->m_1000 * 32 + (u32)i) * 4 + 1004)','((Rw*)((u32*)t + (t->m_1000 * 32 + (u32)i)))->v','*(u32*)((u32)t + (t->m_1000 * 32 + (u32)i) * 4 + 1004)','((u32*)t)[t->m_1000 * 32 + (u32)i + 251]','(&t->m_1004[0][0])[t->m_1000 * 32 + (u32)i]','t->m_1004[0][t->m_1000 * 32 + (u32)i]','(*(u32 (*)[8][32])((char*)t + 1004))[t->m_1000][i]','((Rn*)(u32)t)->m_1004[t->m_1000][i]','gt(t, i)','gd(t, t->m_1000, i)']
h+='static inline u32 gt(const Rn* t, u32 i) { return t->m_1004[t->m_1000][i]; }\nstatic inline u32 gd(const Rn* t, int d, u32 i) { return t->m_1004[d][i]; }\n'
for d in ('if (--t->m_1000 < 0) %s'%E,):
 for ity in ('u64','long'):
  for lp in ('Dv* v = t->m_4; W for (T i = 0; i < 32; i++) fn_00b79c10(v, i, IX); fn_00b82fa0(v->m_100 + 24);','Dv* v = t->m_4; T i = 0; W do { fn_00b79c10(v, i, IX); i++; } while (i < 32); fn_00b82fa0(v->m_100 + 24);'):
   for a in A:
    for w in ('Rn* w = t;','void* w = t;','char* w = (char*)t;') if '(Rn*)w' in a else ('',):
     for sg,mg in (('Rn* t','P2Rn'),('Rn& r','R2Rn')):
      O.append(h+'void f(%s) { %s%s %s }\n// as ._Z1f%s 00b59ccc\n'%(sg,'Rn* t = &r; ' if '&' in sg else '',d,lp.replace('IX',a).replace('W',w).replace('T i',ity+' i'),mg))
r,D=bat.score('00b59ccc',O,fl=['-O2']); k=r.index(min(r)); print(r); bat.show('00b59ccc',D[k],900) if r[k] else 0; open(S+('/keep/hj_%s.cpp' if r[k] else '/gm/u2_%s.cpp')%'00b59ccc','w').write(O[k]); print(O[k][-450:])
