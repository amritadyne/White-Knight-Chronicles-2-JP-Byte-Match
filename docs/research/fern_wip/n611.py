import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n610 import *
F='00b98e08'; J=[]
B2['2']=B2['0'].replace('Bs<E> s;','').replace(' for (int k',' Bs<E> s; for (int k'); B2['3']='char b[40]; int n = spf_A(b, "%.0Lf", v); Bs<E> s; for (int k = 0; k < n; ++k) s.@A(1, b[k]); s.@A(x, \'0\'); return putm(d, i, io, fill, neg, s);'
B2['4']='char b[40]; Bs<E> s; int n = spf_A(b, "%.0Lf", v); int k; for (k = 0; k < n; ++k) s.@A(1, b[k]); s.@A(x, \'0\'); return putm(d, i, io, fill, neg, s);'
import hv
for l in LP:
  for b in B2:
    for th in (0,1):
      for on,o in list(OO.items())[1:]:
        for hn in ('','c','tc','tcl','m','tcm'):
          t=mk(l,b,'appendi',o,F).replace('// as',"// as")
          if th: t=t.replace('...) __asm__','...) throw() __asm__')
          if hn: t=hv.hv(t,hn)
          J.append((t,'_'.join((l,b,on,str(th),hn))))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:14],r[-1]); print(run(a,sy,[J[x[2]] for x in r[:40]],['-O2'])[:3]); open(S+'/mp0.cpp','w').write(J[r[0][2]][0])
