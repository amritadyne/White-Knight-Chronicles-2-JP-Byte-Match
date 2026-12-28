from hv1 import *; import itertools
s=open(S+'/hp/kn3.cpp').read(); init('00f03e80',s); J=[]
o='hkV& w = m_48;'
MV=['','hkV& w = m_48;']
U=['w','m_48','(&m_0)[3]','((hkV*)this)[3]','hv()','this->m_48','(*(hkV*)((char*)this + 48))']
T=s[s.index(o)+len(o):s.index('}\n// as')]
parts=T.split(' if (')
for a in U:
  for b in U:
    for d in U:
      t=parts[0].replace('w.q',a+'.q')+' if ('+parts[1].replace('w.q = ',b+'.q = ').replace('w.q)',d+'.q)')
      pre=o if 'w' in (a,b,d) else ''
      for e in range(2):
        J.append((s.replace(o+T,(pre+t) if e==0 else (t.replace('const V4 s2',pre+'const V4 s2',1))).replace('struct Q {','struct Q { hkV& hv();').replace('void Q::f(','inline hkV& Q::hv() { return m_48; }\nvoid Q::f('),(a,b,d,e)))
ev(J,out='hp/kn5',top=6)
