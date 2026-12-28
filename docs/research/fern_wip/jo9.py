from hv1 import *; from oclimb import *; import gmk
s=open(S+'/hp/jo3_1.cpp').read(); init('00e7281c',s)
i=s.index('int CK::f(u8 id, float w) {'); e=s.index('// as')
st=['t.r[0] = w;','t.r[1] = 0.0f;','t.r[2] = 0.0f;','t.r[3] = 0.0f;','const int ix = m_s->m_16.n;']
pool=['t.r[0] = w;','t.r[1] = w;','t.r[2] = w;','t.r[3] = w;','t.r[1] = 0.0f;','t.r[2] = 0.0f;','t.r[3] = 0.0f;','t.r[0] = 0.0f;','t.i[0] = id;','t.i[1] = id;','t.i[2] = id;','t.i[3] = id;','t.i[1] = 0;','t.i[2] = 0;','t.i[3] = 0;','t.i[1] = 1;','t.i[2] = 21;','t.v = t.v;','t.i[3] = (int)m_s;','t.i[2] = (int)this;','t.i[1] = m_s->m_16.n;','t.i[0] = m_s->m_16.n;','t.i[2] = m_s->a0;','t.i[1] = m_s->m_4;','m_s->m_16.n = m_s->m_16.n;']
r=climb(lambda q:s[:i]+'int CK::f(u8 id, float w) { o(21); o(id); union { V4 v; float r[4]; int i[4]; } t; '+' '.join(q)+' m_s->m_16.pb(Hv(t.v)); st(64, 1, 2); return ix; }\n'+s[e:],st,100,int(sys.argv[1]),'hp/jo9_'+sys.argv[1],pool=pool); raw(r,n=0,m=40)
