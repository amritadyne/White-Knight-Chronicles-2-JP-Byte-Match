import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n883 import *
A1=c2('a','my1')
ZN=R(('(u32)io.width() <= z ?','({ const u32& a_ = (u32)io.width(); a_ <= z; }) ?'))
DP={'0':R(),'l':R(('    d = rep(d, pf.dp(), 1);','    const E dp = pf.dp();\n    d = rep(d, dp, 1);')),'c':R(('    d = rep(d, pf.dp(), 1);','    d = rep(d, (E)pf.dp(), 1);')),'i':R(('    d = rep(d, pf.dp(), 1);','    { int dp = pf.dp(); d = rep(d, dp, 1); }')),'k':R(('    d = rep(d, pf.dp(), 1);','    { const E& dp = pf.dp(); d = rep(d, dp, 1); }'))}
nos=lambda t:t
if __name__=='__main__':
  J=[]
  for z in (0,1):
   for qi,sp in enumerate((spl(1),spl(3),nos,spl(0))):
    for dp in DP:
     for n in (1,31): J.append((hsrc(A1,lambda t:sp((ZN if z else nos)(DP[dp](V['psg'](t)))),n),'%d/%d/%s/%d'%(z,qi,dp,n)))
  r=run(AP,YP,J,['-O2']); print([x for x in r[:24]]); s=J[r[0][2]][0]; open(S+'/ng_%s.cpp'%AP,'w').write(s)
