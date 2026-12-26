import nm8; from nm8 import *
Z=[body(s) for l,s in F['00b7578c'][:12]]
F.clear(); A=[];B=[];D=[]
for z in Z:
 for o in ('a | b','b | a'):
  for lk in ('if (!e)','if (__builtin_expect(!e, 1))','if (__builtin_expect(e == 0, 1))'):
   y=z.replace('a | b',o).replace('if (!e)',lk)
   A.append(y)
   B.append(y.replace('PE e)','E* e)').replace('typedef E* PE __attribute__((mode(DI)));',''))
C('00b7578c','P1QjP1E',*A+B)
if __name__=='__main__': main()
