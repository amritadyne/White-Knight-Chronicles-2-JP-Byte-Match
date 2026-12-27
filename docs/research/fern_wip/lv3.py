from lv import *
a=0xdfea98; ev=events(a); T={}
real=H.object_class
for l1 in range(4):
  for l2 in range(4):
    for fl in ('',H.FLAG0):
      L=[l1,l2]
      H.object_class=lambda C,size,loc,ct,lv,op,L=L: real(C,size,loc,ct,L.pop(0),op)
      T['00dfea98',l1,l2,fl[:3]]=H.source(o,ev,0,dict(flag=fl))
for x in score(T)[:5]: print(x)
