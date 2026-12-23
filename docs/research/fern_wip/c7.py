import c6; from c6 import *
b=dict(F['00b20814'])['1']; F.clear()
b=b.replace(' void fn_00b15e24(const char*);','').replace('extern void* gp_01550c04; }\n','extern void* gp_01550c04; }\n'+nt('void','fn_00b15e24','const char*'))
M='int n, c; void* d; Ar<Op> a32, a44;'; assert M in b
C1=': n(0), c(0), d(0) {}'; assert C1 in b
T=['Op','int','Bf','float','u8']
for x in T:
 for y in T:
  A_('00b20814','i'+x+y,b.replace(M,'int n, c; void* d; Ar<%s> a32; Ar<%s> a44;'%(x,y)))
  for w in ('Op','int','Bf'): A_('00b20814',w+x+y,b.replace(M,'Ar<%s> a20; Ar<%s> a32; Ar<%s> a44;'%(w,x,y)).replace(C1,'{}'))
if __name__=='__main__': main()
