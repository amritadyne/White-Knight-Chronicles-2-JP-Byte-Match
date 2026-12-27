import bat,os,itertools
S=os.environ['S']
h='''#include "wkc2.h"
struct Dv { char z[92]; char* m_92; char* m_96; char* m_100; };
extern "C" { void fn_00b79c10(Dv*, u32, u32); void fn_00b82fa0(char*); struct Os; extern Os g_01552ac0_; Os* fn_00c61740(Os*, const char*); void fn_00c6b7a8(Os*); }
struct Rn { u32 m_0; Dv* m_4; char z[992]; int m_1000; u32 m_1004[8][32]; void f(); };
'''
E='fn_00c6b7a8(fn_00c61740(fn_00c61740(&g_01552ac0_, "[me] meRenderEngine::PopRenderState error : "), "stack under flow"));'
O=[]
for sg in ('void Rn::f() { XX }\n// as ._ZN2Rn1fEv 00b59ccc\n','void f(Rn& t) { XX }\n// as ._Z1fR2Rn 00b59ccc\n','void f(Rn* const t) { XX }\n// as ._Z1fP2Rn 00b59ccc\n'):
 T={'v':'','f(':''}
 t_='' if 'Rn::f' in sg else 't.' if 'Rn&' in sg else 't->'
 for d in ('if (--@m_1000 < 0) %s'%E,'@m_1000--; if (@m_1000 < 0) %s'%E):
  for ity in ('u64','long','int','u32'):
   for lp in ('Dv* v = @m_4; for (T i = 0; i < 32; i++) fn_00b79c10(v, i, IX); fn_00b82fa0(v->m_100 + 24);','for (T i = 0; i < 32; i++) fn_00b79c10(@m_4, i, IX); fn_00b82fa0(@m_4->m_100 + 24);','Dv* v = @m_4; u32* w = @m_1004[0]; for (T i = 0; i < 32; i++) fn_00b79c10(v, i, w[@m_1000 * 32 + (int)i]); fn_00b82fa0(v->m_100 + 24);','Dv* v = @m_4; for (T i = 0; i < 32; i++) fn_00b79c10(v, i, @m_1004[0][@m_1000 * 32 + i]); fn_00b82fa0(v->m_100 + 24);'):
    for x in ('@m_1004[@m_1000][i]','@m_1004[@m_1000][(u32)i]'):
     O.append(h+sg.replace('XX',(d+' '+lp).replace('IX',x).replace('T i',ity+' i').replace('@',t_)))
r,D=bat.score('00b59ccc',O,fl=['-O2']); k=r.index(min(r)); print(sorted(r)[:8]); bat.show('00b59ccc',D[k],900) if r[k] else 0; open(S+('/keep/hj_%s.cpp' if r[k] else '/gm/u2_%s.cpp')%'00b59ccc','w').write(O[k]); print(O[k][-450:])
