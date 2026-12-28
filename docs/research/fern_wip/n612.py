import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n610 import *; import hv
F='00b98e08'; J=[]
for on,o in OO.items():
  for k in range(6):
    for c in itertools.combinations('tclmk',k):
      h=hv.H
      for x in c: h=hv.OPT[x](h)
      t=mk('0','0','appendi',o,F).replace('...) __asm__','...) throw() __asm__').replace(hv.inc,h)
      J.append((t,on+'_'+''.join(c)))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:14]); print(run(a,sy,[J[x[2]] for x in r[:40]],['-O2'])[:3]); open(S+'/mp0.cpp','w').write(J[r[0][2]][0])
