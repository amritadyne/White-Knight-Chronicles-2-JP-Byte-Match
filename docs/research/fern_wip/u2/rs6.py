from rr3 import *
M='4d418 49240 4924c 4d6a4 4d52c 4c21c 4c158 4c090 4bf84 4bf1c 4bd8c 4bd1c 4ba44 4b9d4 4b704 4b624 4b480 4b3a0 4b1fc 4b104 4b058 4af84 4ae24 4ad40 4c628 4ac80 4ab9c 4a724 4a958 4a7c4 4aa48 4a61c 4a478'.split()
V=[]
D='#include "wkc2.h"\ntypedef void (*Fp)();\nextern "C" { '+' '.join('void fn_00a%s();'%m for m in M)+' }\n'
for st in ('struct Tb { Fp p[36]; }; extern Tb g_015348e4_; extern Tb* g_01531654_;','struct Tb { %s }; extern Tb g_015348e4_; extern Tb* g_01531654_;'%' '.join('Fp f%d;'%i for i in range(33)),'extern Fp g_015348e4_[]; extern Fp* g_01531654_;'):
 arr='p[36]' in st; ext='Fp g_' in st
 for b in ('G','L','E'):
  for last,OR in [(l,o) for l in (0,1,2) for o in ([(i,m) for i,m in enumerate(M) if i not in(24,25)]+[(24,M[24]),(25,M[25])],[(i,m) for i,m in enumerate(M) if i not in(24,25)]+[(25,M[25]),(24,M[24])])]:
   n=lambda i: ('p[%d]'%i if arr else 'f%d'%i)
   if ext: A=' '.join('g_015348e4_[%d] = fn_00a%s;'%(i,m) for i,m in OR); P='g_01531654_ = g_015348e4_;'
   elif b=='L': A='Tb* t = &g_015348e4_; '+' '.join('t->%s = fn_00a%s;'%(n(i),m) for i,m in OR); P='g_01531654_ = t;'
   else: A=' '.join('g_015348e4_.%s = fn_00a%s;'%(n(i),m) for i,m in OR); P='g_01531654_ = &g_015348e4_;'
   V.append(D+st+'\nvoid f() { %s %s }\n// as ._Z1fv 00a49094\n'%((A,P) if last==1 else (P,A) if last==0 else (';'.join(A.split(';')[:-3])+';'+P,';'.join(A.split(';')[-3:]))))
go2('00a49094',V,['-O2'],'u2',1200)
