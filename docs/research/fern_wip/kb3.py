from hv1 import *; import itertools
J=[]
for fn in ('kb2','ka2e','kb1'):
  s=open(S+'/hp/%s.cpp'%fn).read()
  if not J: init('00fe5938',s)
  for n,(o,x) in enumerate([('extern const Mo kg','extern Mo kg'),('extern const Mo kg','extern const Mo* const kgp'),('extern const Mo kg','struct Mg { char p[32]; Mo* m; }; extern Mo kg')]):
    t=s.replace(o,x); 
    if n==1: t=t.replace('kg.m_24','kgp->m_24')
    for m in range(4):
      u=t
      if m&1: u=u.replace('f / (kg.m_24 + hs(s))','f / (hs(s) + kg.m_24)')
      if m&2: u=u.replace('const float inv = f / (','const float& e = kg.m_24; const float inv = f / (').replace('(kg.m_24 +','(e +').replace('+ kg.m_24)','+ e)')
      J.append((u,(fn,n,m)))
ev(J,out='hp/kb3',top=6); raw(open(S+'/hp/kb3.cpp').read(),n=0,m=70)
