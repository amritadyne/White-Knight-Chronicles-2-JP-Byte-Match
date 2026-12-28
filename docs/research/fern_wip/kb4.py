from hv1 import *; import itertools
s=open(S+'/hp/kb3.cpp').read(); init('00fe5938',s); J=[]; f='const float f = i->m_64;'; s0=s.replace(' '+f,'')
for a in ['J* j = *o;','const Bd* b = p->m_176;','const V4 n = i->m_0;','const V4 nn = vec_sub(ZERO(), n);','const V4 r0 = rt(a->m_80, n);','j->m_0 = r0;','const V4 r1 = rt(b->m_80, nn);','void f_(const In* i, const Pr* p, J** o) {']:
  assert a in s0,a
  t=s0.replace(a,a+' '+f); J.append((t,a)); g='k->m_32[2] = f;'
  J.append((t.replace(' '+g,'').replace('k->m_32[1] =',g+' k->m_32[1] ='),a+'1')); J.append((t.replace(' '+g,'').replace('((u8*)k)[3] = 13;',g+' ((u8*)k)[3] = 13;'),a+'2')); J.append((t.replace(' '+g,'').replace('((u8*)k)[3] = 13;','((u8*)k)[3] = 13; '+g),a+'3'))
ev(J,out='hp/kb4',top=6); raw(open(S+'/hp/kb4.cpp').read(),n=0,m=70)
