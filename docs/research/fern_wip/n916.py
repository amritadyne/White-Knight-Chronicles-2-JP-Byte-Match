import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n915 import *
def b3(*x,**k): return b2(E2['eb'],C8['d'],*x,**k)
def tr(*f,**k):
  try: return b3(*f,**k)
  except AssertionError: return None
if __name__=='__main__':
  J=[(tr(d[k]),n+k) for n,d in (('N',NN),('Z',SZ),('F',FL),('V',{k:v for k,v in VV.items() if k in('opa',)}),('E',EE),('R',RT),('T',TH),('C',CT)) for k in d]
  J=[j for j in J if j[0]]
  for d in ('XS_DTIN','XS_LENT','XS_FILLT','XS_AI __attribute__((always_inline))','XS_SYS','XS_AIG __attribute__((always_inline))','XS_WMT','XS_CCI'): J.append((b3(opt='#define '+d+'\n'+O2),'o'+d[:8]))
  J.append((b3(opt=OPN),'oMY2'))
  for i in range(1,9):
    for v in range(1,4):
      c=list(B); 
      if i<8 and v!=c[i] and v<len(list(C.values())[i]): c[i]=v; J.append((tr(c=tuple(c)),'c%d=%d'%(i,v)))
  J=[j for j in J if j[0]]
  grp(ev(J,top=2,out='w_16'))
