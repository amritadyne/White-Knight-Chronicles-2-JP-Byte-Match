import lc1; from lc1 import *
F.clear()
A0='struct A0 : stub_C { Bf b; A0() {} virtual ~A0() {} };\n'
import itertools
for v in ('{}',';'):
 for p in ('Ar<int>','Aq<int>','Ap<int>','Au<int>'):
  for l in (0,1):
   mid='struct B0 : %s { %sint f10, f14; %s a18; B0() : f10(0), f14(0) {} virtual ~B0() %s };\n'%(('A0',''),('stub_C','Bf b; '))[l]+(p,v) if 0 else None
   base,bf=(('A0',''),('stub_C','Bf b; '))[l]
   mid='struct B0 : %s { %sint f10, f14; %s a18; B0() : f10(0), f14(0) {} virtual ~B0() %s };\n'%(base,bf,p,v)
   pre=B8+AR3+A0+mid
   for i,y in enumerate(('f24 = 0; f2c = 0; f28 = 0;','f24 = 0; f28 = 0; f2c = 0;','f28 = 0; f24 = 0; f2c = 0;','f28 = 0; f2c = 0; f24 = 0;','f2c = 0; f28 = 0; f24 = 0;','f2c = 0; f24 = 0; f28 = 0;')):
    both('00b23bcc','00b23c64',v[0]+p+str(l)+str(i),pre+'struct Cv : B0 { int f24, f28, f2c; Cv(); virtual ~Cv(); };\nCv::Cv() { %s }\n'%y,'Cv')
   ks=['f24','f28','f2c','f30','f34','f38']
   for i in range(6):
    for r in (0,1):
     o=ks[i:]+ks[:i]; o=o[::-1] if r else o
     both('00b23d9c','00b23e40',v[0]+p+str(l)+str(i)+str(r),pre+'struct Cv : B0 { int f24, f28, f2c, f30, f34, f38; Cv(); virtual ~Cv(); };\nCv::Cv() { %s }\n'%' '.join(x+' = 0;' for x in o),'Cv')
for p in ('Ar<int>','Ap<int>'):
 for q in ('Ar<int>','Ap<Op>'):
  for r in ('u8','bool'):
   for v in ('{}',';'):
    for x,y in (('',''),('f8(0)','')):
     for z in ('f8 = 0; f24 = 0; f28 = 1;','f24 = 0; f28 = 1; f8 = 0;','f24 = 0; f8 = 0; f28 = 1;'):
      for w in ('B','C'):
       fs='int f24; %s f28; P3 a2c;'%r
       both('00b6b4b4','00b6b540',p+q+r+v+x+z[:3]+z[8:12]+w,B8+AR3+'struct B0 : stub_C { int f8; %s ac; %s a18; B0() %s{} virtual ~B0() %s };\nstruct Cv : B0 { %s Cv(); virtual ~Cv(); };\nCv::Cv() { %s }\n'%(p,q,': f8(0) ' if x else '',v,fs,z),'Cv')
if __name__=='__main__': main()
