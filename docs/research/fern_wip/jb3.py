from jb1 import *
s=open(S+'/hp/jb1.cpp').read(); init('00e7281c',s)
a='Hv r; r.set(w, 0.0f, 0.0f, 0.0f); const int ix = v2(r);'
X=['const int ix = m_s->m_16.n; Hv r; r.set(w, 0.0f, 0.0f, 0.0f); m_s->m_16.pb(Hv(r));']
raw(s.replace(a,X[0]),n=0,m=40)
O=[]
for V in ('Hv r; r.set(w, 0.0f, 0.0f, 0.0f);','Hv r; r.x = w; r.w = r.y = r.z = 0.0f;'):
  for T in ('{ Hv q(r); a.pb(q); }','a.pb(r);','{ const Hv q = r; a.pb(q); }','{ V4 l = r.q; a.pb(l); }'):
    for q in ('Sc* const s = m_s; Ar<Hv>& a = s->m_16; V const int ix = s->m_16.n; T','Ar<Hv>& a = m_s->m_16; V const int ix = m_s->m_16.n; T','Sc* const s = m_s; V Ar<Hv>& a = s->m_16; const int ix = s->m_16.n; T','V Sc* const s = m_s; Ar<Hv>& a = s->m_16; const int ix = s->m_16.n; T','V Sc& s = *m_s; const int ix = s.m_16.n; Ar<Hv>& a = s.m_16; T','V const int ix = m_s->m_16.n; Ar<Hv>& a = m_s->m_16; T','V Sc& s = *m_s; Ar<Hv>& a = s.m_16; const int ix = a.n; T','V Ar<Hv>& a = m_s->m_16; T const int ix = a.n - 1;'):
      O.append(q.replace('V ',V+' ').replace('T',T))
J=[(s.replace(a,x),x) for x in O]
ev(J,out='hp/jb3',top=5); raw(open(S+'/hp/jb3.cpp').read(),n=0,m=40)
