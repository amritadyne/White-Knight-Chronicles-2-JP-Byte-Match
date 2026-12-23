import w9; from w9 import *
z=dict(F['00b1b0e4'])['d']; F.clear()
i=z.index('struct B0 : stub_C'); j=z.index('\n',i); old=z[i:j]
print(old[:200])
L={'1':'struct A0 : stub_C { Bf b; A0() {} virtual ~A0() {} };\nstruct B0 : A0 { B0() {} virtual ~B0() {} };','2':'struct A0 : stub_C { Bf b; A0() {} virtual ~A0() {} };\nstruct B0 : A0 { B0() {} virtual ~B0(); };','3':'struct A0 : stub_C { Bf b; A0() {} virtual ~A0() {} };\nstruct B0 : A0 { B0() {} };','4':'struct B0 : stub_C { Bf b; B0() {} virtual ~B0() {} };'}
for k,l in L.items():
  for e in ('int','Op','Rx*'):
    for n,(x,y) in {'':('',''),'c':('Ob(u32 i) { f16 = i; }','Ob(u32 i) : f16(i) {}'),'h':('Ob(u32 i) { f16 = i; }','Ob() {}')}.items():
      t=z.replace(old,l).replace('Ar<int> a20','Ar<%s> a20'%e)
      if x: assert x in t; t=t.replace(x,y)
      if n=='h': t=t.replace('new Ob(i);','new Ob; o->f16 = i;')
      A_('00b1b0e4',k+e+n,t)
if __name__=='__main__': main()
