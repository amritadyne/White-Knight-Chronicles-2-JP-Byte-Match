from hv1 import *; import gmk,itertools
s=open(S+'/hp/jo1.cpp').read(); init('00e7281c',s)
i=s.index('int CK::f(u8 id, float w) {'); e=s.index('// as')
J=[]
SX=['t.r[0] = w;','t.r[1] = 0.0f;','t.r[2] = 0.0f;','t.r[3] = 0.0f;']
for p in itertools.permutations(range(4)):
  for k in range(5):
    for ix in ('const int ix = m_s->m_16.n;','Sc* const s = m_s; const int ix = s->m_16.n;','Ar<Hv>& a = m_s->m_16; const int ix = a.n;'):
      for T_ in ('m_s->m_16.pb(Hv(t.v));','{ const Hv z(t.v); m_s->m_16.pb(z); }'):
        q=[SX[x] for x in p]; q.insert(k,ix); J.append((s[:i]+'int CK::f(u8 id, float w) { o(21); o(id); union { V4 v; float r[4]; } t; '+' '.join(q)+' '+T_+' st(64, 1, 2); return ix; }\n'+s[e:],(p,k,ix[:3],T_[:3])))
R=ev(J,out='hp/jo2',top=5)
j=min(range(len(R)),key=lambda k:R[k][1]); print(R[j]); raw(J[j][0],n=0,m=50); open(S+'/hp/jo2r.cpp','w').write(J[j][0])
