import w9; from w9 import *
z=dict(F['00b1b0e4'])['d']; F.clear()
AR='Ar() : cap(0), n(0), d(0) {}'; 
print(AR in z)
I2='Ob(u32 i) { f16 = i; }'; assert I2 in z
for tn,ty in (('i','int'),('o','Op'),('k','Kt<12>'),('b','Bf')):
  t=z.replace('Ar<int> a20;','Ar<%s> a20;'%ty)
  A_('00b1b0e4',tn,t)
  A_('00b1b0e4',tn+'B',t.replace(AR,'Ar() { cap = 0; n = 0; d = 0; }'))
  A_('00b1b0e4',tn+'C',t.replace('struct B0 : stub_C { Bf b; B0() {} virtual ~B0(); };\nstruct Ob : B0 { ','struct B0 : stub_C { B0() {} virtual ~B0(); };\nstruct Ob : B0 { Bf b; '))
  A_('00b1b0e4',tn+'D',t.replace('u32 f16; Ar','int f16; Ar'))
  A_('00b1b0e4',tn+'E',t.replace('struct Ob : B0 { u32 f16; Ar<%s> a20; Bd bd; Ob(u32 i) { f16 = i; }'%ty,'struct Ob : B0 { u32 f16; Ar<%s> a20; Bd bd; Ob(u32 i, const char* s) { f16 = i; b.asg(s); }'%ty).replace('new Ob(i); ','new Ob(i, m->d->v[i]->nm); ').replace('o->b.asg(m->d->v[i]->nm);',''))
  A_('00b1b0e4',tn+'F',t.replace('u32 i) { Ob* o = new Ob(i); ','u32 i) { Ob* o = new Ob(i); ').replace(I2,'Ob() {} void si(u32 i) { f16 = i; }').replace('new Ob(i);','new Ob; o->si(i);'))
if __name__=='__main__': main()
