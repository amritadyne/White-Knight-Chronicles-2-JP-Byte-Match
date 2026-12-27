from rf1 import *
import tryd,re,itertools
s=open(S+'/gm/o3_00b2f978.cpp').read(); V=[];N=[]
a=s.index('struct Sb;'); b=s.index('struct Rf {')
for rl in ('g_m.lk(); ck(); fn_00b3227c(this); g_m.ul();','Mx* m = &g_m; m->lk(); ck(); fn_00b3227c(this); m->ul();'):
 for nn in ('fn_0105b108(&rw_); int n = --m_16; fn_0105b068(&rw_); if (n == 0) { RL }','fn_0105b108(&rw_); --m_16; int n = m_16; fn_0105b068(&rw_); if (!n) { RL }','if (dc() == 0) { RL }'):
  for th in ('',' throw()'):
   for ht in ('u32','void*'):
    pre='''struct Sb; extern "C" { void fn_0105b108(void*)TH; void fn_0105b068(void*)TH; void fn_0105af08(void*, u64)TH; void fn_0105af28(void*)TH; int fn_00b31d50(HT)TH; void fn_00b3227c(void*)TH; int fn_00bcdc80(const char*)TH; }
struct Mx { u64 x[3]; void lk() { fn_0105af08(x, 0); } void ul() { fn_0105af28(x); } };
extern u32 rw_; extern Mx g_m;
struct Sb { u32 z[3]; u32 m_12; int m_16; u32 y[6]; HT m_44; u32 w[3]; void ck() { if (fn_00b31d50(m_44) == 0) { fn_00bcdc80("global SharedBuffer object!!! "); __asm__ volatile ("tw 31,1,1"); } } int dc() { fn_0105b108(&rw_); int n = --m_16; fn_0105b068(&rw_); return n; } void rel() { NN } void ad() { fn_0105b108(&rw_); m_16++; fn_0105b068(&rw_); } };
extern Sb g_b[31];
Sb* q0(u32 i) { rw_ = 0; return g_b + i; }
u32 rw_; Sb g_b[31]; Mx g_m;
'''.replace('NN',nn).replace('RL',rl).replace('TH',th).replace('HT',ht)
    x=s[:a]+pre+s[b:].replace('fn_00b2f4a0(p);','p->rel();').replace('00b2f978','00b2fad0')
    V.append(x); N.append((rl,nn,th,ht))
r=tryd.score('00b2fad0',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1800]); open(S+'/keep/qz_00b2fad0.cpp','w').write(V[i])
