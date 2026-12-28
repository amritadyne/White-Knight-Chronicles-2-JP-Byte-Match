from hv12 import *
c=rp(*VT[2][1],(ad,perms()[0][1][1]))(b)
c1=rp((', m_24(0.05f)','')) if 0 else None
V2=[]
for a,ar in perms():
  for k,x in enumerate(['{ CB(int t, float r) : Cv(t, r) {} };','{ CB(int t, float r) : Cv(t, r) {} float m_24; };','{ float m_24; CB(int t, float r) : Cv(t, r) { m_24 = 0.05f; } };','{ float m_24; CB(int t, float r) : Cv(t, r), m_24(0.05f) { } };']):
    ps=[(perms()[0][1][1],ar[1]),('{ CB(int t, float r) : Cv(t, r) {} };',x)]
    if k: ps+=[('struct CL : CB { float m_24;','struct CL : CB {')]
    if k>1: ps+=[('{ m_24 = 0.05f;','{')]
    V2.append((a+str(k),*ps))
go('00de6108',c,V2,m=60)
