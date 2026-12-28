from hv1 import *; from oclimb import *; import gmk
s=open(S+'/hp/jo1.cpp').read(); init('00e7281c',s)
i=s.index('int CK::f(u8 id, float w) {'); e=s.index('// as')
st=['t.r[0] = w;','t.r[3] = 0.0f;','t.r[1] = 0.0f;','const int ix = m_s->m_16.n;','t.r[2] = 0.0f;']
r=climb(lambda q:s[:i]+'int CK::f(u8 id, float w) { o(21); o(id); union { V4 v; float r[4]; } t; '+' '.join(q)+' m_s->m_16.pb(Hv(t.v)); st(64, 1, 2); return ix; }\n'+s[e:],st,60,int(sys.argv[1]),'hp/jo3_'+sys.argv[1]); raw(r,n=0,m=40)
