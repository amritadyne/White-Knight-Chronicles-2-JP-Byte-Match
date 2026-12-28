from jb1 import *
s=open(S+'/hp/jb1.cpp').read(); init('00e7281c',s)
a='Hv r; r.set(w, 0.0f, 0.0f, 0.0f); const int ix = v2(r);'
st=['r.x = w;','r.w = 0.0f;','r.y = 0.0f;','r.z = 0.0f;']
O=[]
for yz in (st,['r.x = w;','r.y = 0.0f;','r.z = 0.0f;','r.w = 0.0f;'],['r.w = 0.0f;','r.x = w;','r.y = 0.0f;','r.z = 0.0f;']):
  for k in range(5):
    for ixs in ('const int ix = m_s->m_16.n;','Sc* const s = m_s; const int ix = s->m_16.n;','Ar<Hv>& a = m_s->m_16; const int ix = a.n;','Ar<Hv>& a = m_s->m_16; const int ix = m_s->m_16.n;'):
      for T in ('m_s->m_16.pb(Hv(r));','m_s->m_16.pb(r);','v2(r);','a.pb(Hv(r));'):
        if T[0]=='a' and '& a' not in ixs: continue
        O.append('Hv r; '+' '.join(yz[:k])+' '+ixs+' '+' '.join(yz[k:])+' '+T)
J=[(s.replace(a,x),x[6:]) for x in O]
ev(J,out='hp/jb4',top=5); raw(open(S+'/hp/jb4.cpp').read(),n=0,m=40)
