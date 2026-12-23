import q4; from q4 import *
o={k:dict(v) for k,v in F.items()}; F.clear()
OC=CL
C={'0':CL,
'1':'''struct B0 : stub_C { B0() {} virtual ~B0(); };
struct B1 : B0 { Bf b; B1() {} virtual ~B1(); };
struct Ob : B1 { Ar<Op> a; Ob() {} virtual ~Ob(); };
''','2':'''struct B0 : stub_C { Bf b; B0() {} virtual ~B0(); };
struct B1 : B0 { B1() {} virtual ~B1(); };
struct Ob : B1 { Ar<Op> a; Ob() {} virtual ~Ob(); };
''','3':'''struct B0 : stub_C { Bf b; B0() {} ~B0(); };
struct B1 : B0 { B1() {} virtual ~B1(); };
struct Ob : B1 { Ar<Op> a; Ob() {} virtual ~Ob(); };
''','4':'''struct B0 : stub_C { B0() {} ~B0(); };
struct B1 : B0 { Bf b; B1() {} virtual ~B1(); };
struct Bz : B1 { Bz() {} virtual ~Bz(); };
struct Ob : Bz { Ar<Op> a; Ob() {} virtual ~Ob(); };
''','5':'''struct B1 : stub_C { Bf b; B1() {} virtual ~B1(); };
struct Ob : B1 { Ar<Op> a; Ob() {} virtual ~Ob(); int zz() { return 0; } };
struct Oc : Ob { Oc() {} };
'''}
for x in o:
  for i in '013':
   for j in '01':
    s=o[x][i+j]
    for c in C:
     for bi in (0,1):
      t=s.replace(OC,C[c])
      if bi: t=t.replace('Bf() : n(0), p(0) {}','Bf() { n = 0; p = 0; }')
      F.setdefault(x,[]).append((i+j+c+str(bi),t))
if __name__=='__main__': main()
