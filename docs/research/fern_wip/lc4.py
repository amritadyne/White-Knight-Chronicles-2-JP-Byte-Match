import lc3; from lc3 import *
F.clear()
for a in ('Ar<int>','Ap<int>','Aq<int>'):
 for q in ('Ar<int>','Ap<int>'):
  for i,y in enumerate(('f24 = 0; f28 = 1;','f28 = 1; f24 = 0;')):
   for j,ini in enumerate((': f8(0) ','@')):
    t=V6(y,a,q,ini='' if ini=='@' else ini)
    if ini=='@': t=t.replace('B0() {}','B0() { f8 = 0; }')
    both('00b6b4b4','00b6b540',a+q+str(i)+str(j),t,'Cv')
for n,h in {'bb':'struct A0 : stub_C, Bf { A0() {} virtual ~A0() {} };\nstruct B0 : A0 { @ B0() : f10(0), f14(0) {} virtual ~B0() {} };\n',
 'mb':'struct Am : stub_C { Bf b; Am() {} };\nstruct A0 : Am { A0() {} virtual ~A0() {} };\nstruct B0 : A0 { @ B0() : f10(0), f14(0) {} virtual ~B0() {} };\n',
 'm2':'struct A0 : stub_C { Bf b; A0() {} virtual ~A0() {} };\nstruct B0 : A0 { @ B0() { f10 = 0; f14 = 0; } virtual ~B0() {} };\n',
 'm3':'struct A0 : stub_C { Bf b; A0() {} virtual ~A0() {} };\nstruct B0 : A0 { P3 f10; Ar<int> a18; B0() {} virtual ~B0() {} };\n',
 'm4':'struct A0 : stub_C { Bf b; A0() {} virtual ~A0() {} };\nstruct B0 : A0 { @ B0() : f10(0), f14(0) {} virtual ~B0() {} };\n',
 'm5':'struct A0 : stub_C { Bf b; A0() {} virtual ~A0() {} };\nstruct B0 : A0 { B0() {} virtual ~B0() {} };\nstruct B1 : B0 { @ B1() : f10(0), f14(0) {} };\n',
}.items():
 for p in ('Ar<int>','Ap<int>','Aq<int>','Au<int>','Ar<Op>'):
  h2=h.replace('@','int f10, f14; %s a18;'%p).replace('Ar<int> a18','%s a18'%p)
  bs='B1' if n=='m5' else 'B0'
  for i,y in enumerate(('f24 = 0; f2c = 0; f28 = 0;','f24 = 0; f28 = 0; f2c = 0;')):
    for z in (0,1):
      t=B8+AR3+h2+'struct Cv : %s { int f24, f28, f2c; Cv(); virtual ~Cv(); };\nCv::Cv() { %s }\n'%(bs,y)
      if z: t=t.replace(', virtual ~B0() {}',' virtual ~B0();').replace('virtual ~B0() {}','virtual ~B0();')
      both('00b23bcc','00b23c64',n+p+str(i)+str(z),t,'Cv')
if __name__=='__main__': main()
