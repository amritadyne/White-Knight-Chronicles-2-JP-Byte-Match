from hv1 import *; from cds import cds; import itertools
s=open(S+'/hp/ka2e.cpp').read(); init('00fe5938',s)
b0=s.index('void f_(const In*'); e=s.index('// as')
def B(R1,R2,pre,sm,fx): return s[:b0]+'void f_(const In* i, const Pr* p, J** o) { '+pre+' '+R1+' '+R2+' '+sm+' const float inv = f / (kg.m_24 + hs(s)); ((float*)&j->m_0)[3] = inv; const float g = -p->m_32; '+fx+'\n'+s[e:]
Fx=['const float x = g * i->m_16, y = g * i->m_32, z = g * i->m_48; ((float*)&j->m_16)[3] = z; J* k = *o; *o = k + 1; ((u8*)k)[3] = 13; k->m_32[0] = f * x; k->m_32[1] = f * y; k->m_32[2] = f; }','const float x = g * i->m_16 * f, y = g * i->m_32 * f, z = g * i->m_48; ((float*)&j->m_16)[3] = z; J* k = *o; *o = k + 1; ((u8*)k)[3] = 13; k->m_32[0] = x; k->m_32[1] = y; k->m_32[2] = f; }']
Pr=['J* j = *o; const Bd* a = p->m_160; const Bd* b = p->m_176; const float f = i->m_64; const Rt* t; V4 v, r;','const Bd* a = p->m_160; const Bd* b = p->m_176; J* j = *o; const float f = i->m_64; const Rt* t; V4 v, r;','const float f = i->m_64; const Bd* a = p->m_160; const Bd* b = p->m_176; J* j = *o; const Rt* t; V4 v, r;']
R1s=['t = &a->m_80; v = i->m_0; r = rt(*t, v); j->m_0 = r;','v = i->m_0; t = &a->m_80; r = rt(*t, v); j->m_0 = r;','t = &a->m_80; const V4 n = i->m_0; r = rt(*t, n); j->m_0 = r; v = n;']
R1s=[x.replace('r = ','const V4 r0 = ').replace('= r;','= r0;') for x in R1s]
R2s=['t = &b->m_80; v = vec_sub(ZERO(), v); const V4 r1 = rt(*t, v); j->m_16 = r1;','v = vec_sub(ZERO(), v); t = &b->m_80; const V4 r1 = rt(*t, v); j->m_16 = r1;','v = vec_sub(ZERO(), i->m_0); t = &b->m_80; const V4 r1 = rt(*t, v); j->m_16 = r1;']
Sm=['V4 s = vec_madd(vec_madd(r0, r0, ZERO()), a->m_48, ZERO()); s = vec_add(s, vec_madd(vec_madd(r1, r1, ZERO()), b->m_48, ZERO()));','const V4 s = vec_add(vec_madd(vec_madd(r0, r0, ZERO()), a->m_48, ZERO()), vec_madd(vec_madd(r1, r1, ZERO()), b->m_48, ZERO()));']
J=[(B(a,b,p,m,f),(i1,i2,i3,i4,i5)) for (i1,a),(i2,b),(i3,p),(i4,m),(i5,f) in itertools.product(enumerate(R1s),enumerate(R2s),enumerate(Pr),enumerate(Sm),enumerate(Fx))]
ev(J,out='hp/kb2',top=6); raw(open(S+'/hp/kb2.cpp').read(),n=0,m=70)
