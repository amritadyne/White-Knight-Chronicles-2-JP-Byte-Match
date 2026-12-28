from hv1 import *; from cds import cds; import itertools
s=open(S+'/hp/ka2e.cpp').read(); init('00fe5938',s)
b0=s.index('void f_(const In*'); e=s.index('// as'); 
P0=['J* j = *o;','const float f = i->m_64;','const Bd* a = p->m_160;','const Bd* b = p->m_176;','const V4 n = i->m_0;','const V4 nn = vec_sub(ZERO(), n);']
rest='const V4 r0 = rt(a->m_80, n); j->m_0 = r0; const V4 r1 = rt(b->m_80, nn); j->m_16 = r1; V4 s = vec_madd(vec_madd(r0, r0, ZERO()), a->m_48, ZERO()); s = vec_add(s, vec_madd(vec_madd(r1, r1, ZERO()), b->m_48, ZERO())); const float inv = f / (kg.m_24 + hs(s)); ((float*)&j->m_0)[3] = inv; const float g = -p->m_32; const float x = g * i->m_16, y = g * i->m_32, z = g * i->m_48; ((float*)&j->m_16)[3] = z; J* k = *o; *o = k + 1; ((u8*)k)[3] = 13; k->m_32[0] = f * x; k->m_32[1] = f * y; k->m_32[2] = f; }\n'
J=[]
for q in itertools.permutations(range(6)):
  if q.index(4)>q.index(5) : continue
  J.append((s[:b0]+'void f_(const In* i, const Pr* p, J** o) { '+' '.join(P0[k] for k in q)+' '+rest+s[e:],q))
ev(J,out='hp/kb1',top=6); raw(open(S+'/hp/kb1.cpp').read(),n=0,m=70)
