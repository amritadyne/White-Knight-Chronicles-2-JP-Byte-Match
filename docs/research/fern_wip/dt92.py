from dt75 import *
from dt86 import rd
if __name__=='__main__':
  a='002aac04'; s=rd(S+'/k6.cpp'); it=[]
  for d in ('fn_010566a4','fn_00bc3620','fn_010566b4'):
    it.append((d,s.replace('struct T;','extern "C" void '+d+'(void*, u32);\nstruct T;',1).replace('T* t; W()','T* t; void operator delete(void* p, __SIZE_TYPE__ n) { '+d+'(p, n); } W()')))
  r=sweep(a,it,3); show(a,r[0][2],10)
