from hv1 import *; import gmk,itertools
s=open(S+'/hp/jo3_1.cpp').read(); init('00e7281c',s)
i=s.index('int CK::f(u8 id, float w) {'); e=s.index('// as'); J=[]
z='t.r[0] = w; t.r[1] = 0.0f; t.r[2] = 0.0f; t.r[3] = 0.0f;'
zs=[' '.join(p) for p in itertools.permutations(z.replace('; ',';|').split('|'))]
I='const int ix = m_s->m_16.n;'
F=['%(z)s %(i)s { const V4 l = t.v; t.v = l; m_s->m_16.pb(Hv(l)); }','%(z)s %(i)s { const V4 l = t.v; t.v = l; m_s->m_16.pb(Hv(t.v)); }','%(z)s { const V4 l = t.v; %(i)s t.v = l; m_s->m_16.pb(Hv(l)); }','%(z)s { const V4 l = t.v; %(i)s t.v = l; m_s->m_16.pb(Hv(t.v)); }',
'%(z)s %(i)s { Hv& h = (Hv&)t; h.q = t.v; m_s->m_16.pb(Hv(h)); }','%(z)s %(i)s { Hv& h = (Hv&)t; h.q = t.v; m_s->m_16.pb(h); }','%(z)s %(i)s { Hv h(t.v); t.v = h.q; m_s->m_16.pb(h); }','%(z)s %(i)s { Hv h; h.q = t.v; m_s->m_16.pb(h); }','%(z)s %(i)s { union { V4 v; float r[4]; } u; u.v = t.v; m_s->m_16.pb(Hv(u.v)); }','%(z)s %(i)s { union { V4 v; int r[4]; } u; u.v = t.v; t.v = u.v; m_s->m_16.pb(Hv(u.v)); }',
'%(z)s %(i)s t.r[3] = t.r[3]; m_s->m_16.pb(Hv(t.v));','%(z)s %(i)s t.r[0] = t.r[0]; m_s->m_16.pb(Hv(t.v));','%(z)s %(i)s t.r[0] = w; m_s->m_16.pb(Hv(t.v));','%(z)s %(i)s t.r[1] = 0.0f; m_s->m_16.pb(Hv(t.v));','%(z)s %(i)s t.r[2] = 0.0f; m_s->m_16.pb(Hv(t.v));']
for k,f in enumerate(F):
  for zz in zs: J.append((s[:i]+'int CK::f(u8 id, float w) { o(21); o(id); union { V4 v; float r[4]; } t; '+f%dict(z=zz,i=I)+' st(64, 1, 2); return ix; }\n'+s[e:],(k,zs.index(zz))))
print(len(J)); R=ev(J,out='hp/jo8',top=6); o=sorted(R,key=lambda r:(r[1],r[0])); print(o[:12])
j=[x[1] for x in J].index(o[0][2]); open(S+'/hp/jo8.cpp','w').write(J[j][0]); raw(J[j][0],n=0,m=40)
