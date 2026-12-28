import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n913 import *
OE='It(v.IB + v.size()) - fd'
EN={'0':rp(),'mn':rp((OE,'It(v.my() + v.m_n) - fd')),'e2':rp((OE,'It(v.my() + (int)v.m_n) - (int)fd'))}
def b2(*x,opt=O2,c=B): return base(*x,LI,RR['mp'],opt=opt,c=c)
if __name__=='__main__':
  print([ (m.start(),) for m in re.finditer(re.escape(OE),base())])
  J=[(b2(EN[e],FL[f]),e+f) for e in EN for f in FL if f!='fi']
  J+=[(b2(EN['mn'],x),'x'+k) for k,x in {**VV,**EE,**RT}.items() if k not in('0','a1','a2','np','an')]
  for d in ('XS_DTIN','XS_LENT','XS_FILLT','XS_AI __attribute__((always_inline))','XS_SYS','XS_AIG __attribute__((always_inline))'): J.append((b2(EN['mn'],opt='#define '+d+'\n'+O2),'o'+d[:8]))
  grp(ev(J,top=2))
