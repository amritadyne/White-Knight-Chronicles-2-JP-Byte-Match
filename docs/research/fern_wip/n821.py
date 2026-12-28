import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from n820 import *
OT=OB+'#define XS_TIDY_CALL\n'
def R(*p):
  def f(t):
    for a,b in p: assert a in t,a; t=t.replace(a,b)
    return t
  return f
AC='char ac[32]; '; T='  int an = -1;\n'
V={'0':lambda t:t,'ac':R((AC,''),(T,T+'  char ac[32];\n')),'all':R(('    char ac[32]; char* ep; int er = 0;\n',''),(T,T+'  char ac[32]; char* ep; int er = 0;\n')),
'l2':R((AC,AC+'const Lo l2 = io.getloc(); '),('io.flags(), io.getloc()','io.flags(), l2')),
'l3':R(('uf_A(io.getloc())','uf_A(l1)'),('    const Pf_A& p','    const Lo l1 = io.getloc(); const Pf_A& p'))}
G={'g0':GLF,'g1':GLF.replace('{ const u32& n_ = nf; int k_ = n_ + 1; k_++; }',''),'g2':GLF.replace('{ int k_ = p[0] + p[1]; k_++; }',''),'g3':GLF.replace('const E& f0 = p[0];','').replace('f0 == p[o]','p[o] == p[0]'),'g4':GLF.replace('const E& f0 = p[0];','').replace('f0 == p[o]','p[0] == p[o]').replace('{ const u32& n_ = nf; int k_ = n_ + 1; k_++; }','').replace('{ int k_ = p[0] + p[1]; k_++; }','')}
if __name__=='__main__':
  J=[(wb(OT,gl=G[g],f=V[v]),v+g) for v in V for g in G]
  r=run(AB,YB,J,['-O2']); print([x[:2] for x in r][:10]); open(S+'/ng_%s.cpp'%AB,'w').write(J[r[0][2]][0])
