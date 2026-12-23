import la1; from la1 import *
F.clear()
CH={'0':'struct B0 : stub_C { B0() {} virtual ~B0() {} };\n','1':'struct B0 : stub_C { B0() {} virtual ~B0(); };\n'}
CB={'0':'struct A0 : stub_C { Bf b; A0() {} virtual ~A0() {} };\nstruct B0 : A0 { B0() {} virtual ~B0() {} };\n','1':'struct A0 : stub_C { Bf b; A0() {} virtual ~A0(); };\nstruct B0 : A0 { B0() {} virtual ~B0(); };\n'}
def both(a,b,k,src,cls,args='v'):
    A_(a,k,src+'// as ._ZN%d%sC1E%s %s\n'%(len(cls),cls,args,a)); 
    if b: A_(b,k,src+'// as ._ZN%d%sC2E%s %s\n'%(len(cls),cls,args,b))
AR3='template <class T> struct Aq { T* d; u32 n; u32 cap; Aq() { d = 0; n = 0; cap = 0; } ~Aq(); };\ntemplate <class T> struct Ap { u32 a; u32 n; T* d; Ap() : a(0), n(0), d(0) {} ~Ap(); };\ntemplate <class T> struct Au { u32 a; u32 n; T* d; Au() { d = 0; a = 0; n = 0; } ~Au(); };\nstruct P2 { int a, b; P2() : a(0), b(0) {} ~P2(); }; struct P3 { int a, b; P3() : a(0), b(0) {} };\n'
for c,h in CH.items():
  for p in ('P2','P3','Pn<char>','Bf'):
    both('00b23554','00b235d8',c+p,B8+AR3+h+'struct Cv : B0 { int f8, fc, f10, f14, f18, f1c; %s a20; %s a28; int f30; Cv(); virtual ~Cv(); };\nCv::Cv() : f8(0), fc(0), f10(0), f14(0), f18(0), f1c(0), f30(0) {}\n'%(p,p),'Cv')
    both('00b23554','00b235d8',c+p+'b',B8+AR3+h+'struct Cv : B0 { int f8, fc, f10, f14, f18, f1c; %s a20; %s a28; int f30; Cv(); virtual ~Cv(); };\nCv::Cv() { f8 = 0; fc = 0; f10 = 0; f14 = 0; f18 = 0; f1c = 0; f30 = 0; }\n'%(p,p),'Cv')
for c,h in CB.items():
  for p in ('Ar<int>','Aq<int>','Ap<int>','Au<int>','Ar<Op>'):
   for i,(x,y) in enumerate((('f10(0), f14(0), f24(0), f2c(0), f28(0)',''),('f10(0), f14(0), f24(0)','f2c = 0; f28 = 0;'),('f10(0), f14(0)','f24 = 0; f2c = 0; f28 = 0;'),('f10(0), f14(0)','f24 = 0; f28 = 0; f2c = 0;'),('f10(0), f14(0)','f28 = 0; f24 = 0; f2c = 0;'),('f10(0), f14(0)','f28 = 0; f2c = 0; f24 = 0;'))):
    both('00b23bcc','00b23c64',c+p+str(i),B8+AR3+h+'struct Cv : B0 { int f10, f14; %s a18; int f24, f28, f2c; Cv(); virtual ~Cv(); };\nCv::Cv() : %s { %s }\n'%(p,x,y),'Cv')
   for i,(x,y) in enumerate((('f10(0), f14(0), f24(0)','f38 = 0; f28 = 0; f2c = 0; f30 = 0; f34 = 0;'),('f10(0), f14(0)','f24 = 0; f38 = 0; f28 = 0; f2c = 0; f30 = 0; f34 = 0;'),('f10(0), f14(0), f24(0), f38(0)','f28 = 0; f2c = 0; f30 = 0; f34 = 0;'),('f10(0), f14(0), f24(0), f28(0), f2c(0), f30(0), f34(0), f38(0)',''),('f10(0), f14(0), f24(0)','f28 = 0; f2c = 0; f30 = 0; f34 = 0; f38 = 0;'))):
    both('00b23d9c','00b23e40',c+p+str(i),B8+AR3+h+'struct Cv : B0 { int f10, f14; %s a18; int f24, f28, f2c, f30, f34, f38; Cv(); virtual ~Cv(); };\nCv::Cv() : %s { %s }\n'%(p,x,y),'Cv')
for p in ('Ar<int>','Aq<int>','Ap<int>','Au<int>','Ar<Op>'):
  for q in ('u8','bool','char'):
    both('00aec7e0','00aec83c',p+q,B8+AR3+'struct Cv : stub_C { %s a8; %s f14; Cv(); virtual ~Cv(); };\nCv::Cv() : f14(0) {}\n'%(p,q),'Cv')
  for c,h in CH.items():
   for q in ('Ar<int>','Ap<int>','Aq<Op>','Ap<Op>'):
    for r in ('u8','bool'):
     for i,(x,y) in enumerate((('f8(0), f24(0), f28(1)',''),('f8(0), f24(0)','f28 = 1;'),('f8(0)','f24 = 0; f28 = 1;'))):
      both('00b6b4b4','00b6b540',c+p+q+r+str(i),B8+AR3+h+'struct Cv : B0 { int f8; %s ac; %s a18; int f24; %s f28; P3 a2c; Cv(); virtual ~Cv(); };\nCv::Cv() : %s { %s }\n'%(p,q,r,x,y),'Cv')
for i,h in enumerate(('struct A0 : stub_C { A0() {} virtual ~A0() {} };\nstruct B0 : A0 { B0() {} virtual ~B0() {} };\n','struct A0 : stub_C { A0() {} virtual ~A0(); };\nstruct B0 : A0 { B0() {} virtual ~B0(); };\n')):
    both('00b4acb4','00b4afd4',str(i),B8+h+'struct Cv : B0 { Cv(); virtual ~Cv(); };\nCv::Cv() {}\n','Cv')
if __name__=='__main__': main()
