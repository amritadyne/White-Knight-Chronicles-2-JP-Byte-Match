from hv1 import *
s=open(S+'/hp/jv6.cpp').read(); init('00d93b88',s); O='o.q = vec_madd(a.q, vec_splat(m.q, 0), o.q);'; assert O in s
V=[s.replace(O,x) for x in ('const V4 s = vec_splat(m.q, 0); o.q = vec_madd(a.q, s, o.q);','const V4 s = m.q; o.q = vec_madd(a.q, vec_splat(s, 0), o.q);','const V4 b = o.q; const V4 s = vec_splat(m.q, 0); o.q = vec_madd(a.q, s, b);','V4 s = m.q; s = vec_splat(s, 0); const V4 c = a.q; o.q = vec_madd(c, s, o.q);','o.q = vec_madd(vec_splat(m.q, 0), a.q, o.q);','const V4 c = vec_madd(vec_splat(m.q, 0), a.q, o.q); o.q = c;')]
V+=[s.replace('hkV m_32, m_48, m_64, m_80;','hkV m_32, m_48, m_64, m_80; const hkV& ax() const { return (&m_32)[3]; }').replace('m_80, ftb','ax(), ftb'),s.replace('am(*o, m_80, ftb[ix[0]])','{ const float f = ftb[ix[0]]; am(*o, m_80, f); }')]
ev([(v,i) for i,v in enumerate(V)],out='hp/jv7'); raw(open(S+'/hp/jv7.cpp').read(),n=0,m=60)
