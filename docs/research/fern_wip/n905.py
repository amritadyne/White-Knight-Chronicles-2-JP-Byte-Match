import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n904 import *
BB=ap(VV['a1'],SG['d'])
R1=rp(("*d++ = e0; ","d = rep(d, e0, 1); ")); R2=rp(("*d++ = p->dp();","d = rep(d, p->dp(), 1);")); 
EE={'0':rp(),'l':rp(("  const E e0 = '0';\n",""),("e0","'0'")),'m':rp(("  const E e0 = '0';\n",""),("- v.size() + 1, e0)","- v.size() + 1, '0')"),("e0","(E)'0'"))}
if __name__=='__main__':
  J=[]
  for a,x in (('0',rp()),('1',R1),('2',R2),('12',ap(R1,R2))):
    for c in CO:
      for g_ in (0,1): J.append((mk((1,g_,1,0,0,1,0,0),O2,ap(BB,x,CO[c])),a+'c'+c+str(g_)))
    for e in EE: J.append((mk(B,O2,ap(BB,x,EE[e])),a+'e'+e))
  r=run(NA,YR,J,['-O2']); print([x[:2] for x in r][:40]); open(S+'/w_pm.cpp','w').write(J[r[0][2]][0])
