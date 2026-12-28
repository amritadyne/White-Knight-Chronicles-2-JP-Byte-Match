from hv1 import *; from cds import *; from jb1 import t as t0; import gmk
s=open(S+'/hp/jb1.cpp').read(); init('00e7281c',s)
i=s.index('struct Hv {'); 
# union-of-named / array element forms of the vector, element setters and pushes
T='''struct Hv { V4 q; Hv() {} Hv(const Hv& o) : q(o.q) {} Hv(V4 v) : q(v) {} void operator=(const Hv& o) { q = o.q; } float& operator()(int i) { return ((float*)&q)[i]; } void set(float a, float b, float c, float d) { SET } };
struct Sc { int a0, m_4, m_8, m_12; Ar<Hv> m_16; Ar<int> m_28; int av(PT q) { const int i = m_16.n; m_16.pb(q); return i; } void oi(int k) { m_28.pb(k); } };
struct CK { u32 a; Sc* m_s; int f(u8 id, float w); int o(int k) { const int i = m_s->m_28.n; m_s->m_28.pb(k); return i; } int v(PT q) { VB } void st(int a, int b, int c) { m_s->m_4 += a; m_s->m_8 += b; m_s->m_12 += c; } };
int CK::f(u8 id, float w) { o(21); o(id); Hv r; r.set(w, 0.0f, 0.0f, 0.0f); const int ix = v(r); st(64, 1, 2); return ix; }
// as ._ZN2CK1fEhf 00e7281c
'''
se='(*this)(0) = a; (*this)(1) = b; (*this)(2) = c; (*this)(3) = d;'
vb='const int i = m_s->m_16.n; m_s->m_16.pb(q); return i;'
t=s[:i]+T.replace('SET',se).replace('VB',vb).replace('PT','Hv')
import itertools
SE=[]
for p in itertools.permutations(range(4)): SE.append(' '.join('(*this)(%d) = %s;'%(k,'abcd'[k]) for k in p))
SE+=['union { V4 v; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.v;','float* const p = (float*)&q; p[0] = a; p[1] = b; p[2] = c; p[3] = d;','float* const p = (float*)&q; p[0] = a; p[3] = d; p[1] = b; p[2] = c;']
VB=['return m_s->av(q);','Sc* const s = m_s; const int i = s->m_16.n; s->m_16.pb(q); return i;','Ar<Hv>& a = m_s->m_16; const int i = m_s->m_16.n; a.pb(q); return i;','const Hv z(q); const int i = m_s->m_16.n; m_s->m_16.pb(z); return i;']
pb='void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }'
if pb not in t: pb=re.search(r'void pb\(const T& t\) \{[^}]*\}',t).group(0)
if __name__=='__main__':
  r=cds('00e7281c',t,[('se',se,SE),('vb',vb,VB),('pb',pb,['void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n] = t; n++; }','void pb(T t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }','void pb(const T& t) { if (n == cap()) rm(sizeof(T)); T* const p = d + n; n++; *p = t; }','void pb(const T& t) { if (n == cap()) rm(sizeof(T)); const int k = n++; d[k] = t; }']),
  ('st','m_s->m_4 += a; m_s->m_8 += b; m_s->m_12 += c;',['Sc* const s = m_s; s->m_4 += a; s->m_8 += b; s->m_12 += c;']),('o','void rmZ','' and [])][:4],secs=95,out='hp/jo1'); raw(r,n=0,m=60)
