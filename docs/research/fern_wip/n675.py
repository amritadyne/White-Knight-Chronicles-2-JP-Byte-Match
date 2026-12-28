import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n671; from n671 import *
DV={}
for w in (0,1,2,3,4,8,12,18,26,40):
  h=cd(HB,w)
  DV['d%d'%w]=h.replace(TD,'  ~Bs() { tidyd(true); }'); DV['D%d'%w]=h.replace(TD,'  '+AI+'~Bs() { tidyd(true); }'); DV['e%d'%w]=h.replace(TD,'  ~Bs() { u32 k_ = m_r; k_++; tidyd(true); }')
a='01037248'; J=[]
for v,h in DV.items():
  t,sy=mk(a,'u16','01034b60','Bs<E>&',BB['0'],h=ai(h,'za'))
  for n in range(690,800,4): J.append((pad(t,n),v+'_%d'%n))
r=go(a,sy,J,14)
