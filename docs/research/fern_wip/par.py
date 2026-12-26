import os,sweep
from concurrent.futures import ThreadPoolExecutor
def par(a,L,n=100,w=4):
  sweep.flags(os.environ.get('FL','-O3').split())
  with ThreadPoolExecutor(w) as p: r=sorted(p.map(sweep.one,[(a,900+i,l,s) for i,(l,s) in enumerate(L)]),key=lambda x:x[0])
  print(a,[x[0] for x in r[:10]],r[0][2],len(r))
  pad=int(a,16)%16//4
  if pad and 0<r[0][0]<999:
    P='// the function starts at %d mod 16 in the original file\n__asm__(".text\\n'%(pad*4)+'\\tnop\\n'*pad+'");\n'
    d={x[1]:0 for x in r[:3]}
    r2=[sweep.one((a,880+i,l,P+s)) for i,(l,s) in enumerate([q for q in L if q[0] in d])]
    r=sorted(r2+r,key=lambda x:x[0])
  if r[0][0]==0: sweep.keep(r[0][2],a); print('KEPT')
  elif r[0][0]<900: sweep.show(a,r[0][2],n)
  else: print(r[0][3][:300])
  return r
