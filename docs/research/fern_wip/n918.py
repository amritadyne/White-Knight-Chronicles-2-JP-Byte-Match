import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n917 import *
def b4(*x,**k): return b2(E2['eb'],*x,**k)
def show(s):
  O=comp(YR,s,['-O2'])
  for l in list(difflib.unified_diff(TG,O,lineterm='',n=1))[2:]: print(l)
if __name__=='__main__':
  show(b4())
  J=[(b4(NN[k]),k) for k in NN if k not in('k2','k3')]+[(b4(SZ[k]),k) for k in SZ]+[(b4(EE[k]),'E'+k) for k in EE]+[(b4(opt=OPN),'my2')]
  grp(ev(J,top=2,out='w_18'))
