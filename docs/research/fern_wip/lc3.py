import lc2; from lc2 import *
F.clear()
def V6(y,a='Ar<int>',q='Ar<int>',b='int f8; ',ini='',e='{}'):
    return B8+AR3+'struct B0 : stub_C { %s%s ac; %s a18; B0() %s{} virtual ~B0() %s };\nstruct Cv : B0 { int f24; bool f28; P3 a2c; Cv(); virtual ~Cv(); };\nCv::Cv() { %s }\n'%(b,a,q,ini,e,y)
for a in ('Ar<int>','Ap<int>'):
 for q in ('Ar<int>','Ap<int>','Ar<Op>'):
  for i,y in enumerate(('f8 = 0; f24 = 0; f28 = 1;','f24 = 0; f8 = 0; f28 = 1;','f28 = 1; f8 = 0; f24 = 0;','f28 = 1; f24 = 0; f8 = 0;')):
   for e in ('{}',';'):
    both('00b6b4b4','00b6b540',a+q+str(i)+e,V6(y,a,q,e=e),'Cv')
if __name__=='__main__': main()
