import fam; from fam import *
import j2,itertools
from q2 import RD
F.clear()
P2=PF.replace('struct Bf { ','struct Bf { '+j2.SET%j2.A1,1)
CL='''struct B1 : stub_C { Bf b; B1() {} virtual ~B1(); };
struct Ob : B1 { Ar<Op> a; Ob() {} virtual ~Ob(); };
'''
LP={'s':'r->en(); while (r->nx(0)) { switch (r->kd()) { case %s: BODY break; } } r->lv();','S':'r->en(); while (r->nx(0)) { switch (r->kd()) { case %s: { BODY break; } default: break; } } r->lv();'}
AI=['cap(0), n(0), d(0)','d(0), cap(0), n(0)']
for x,k,c1,c2 in (('00b1909c','3','fn_00b18cac','fn_00b0bbf8'),('00b1bb3c','47','fn_00b19314','fn_00b0bb64')):
  for l in LP:
    for loc in (0,1):
      ex='extern "C" void %s(Ob*, Rx*);\n'%c2+('extern "C" Rx* %s(void*, Rd*);\n'%c1 if not loc else nt('Rx*',c1,'void*, Rd*'))
      for dc in ('Ob','Ob*'):
        F.setdefault(x,[]).append((l+str(loc)+dc[2:],W+P2+RD+CL+ex+'Ob* f(void* t, Rd* r) { Ob* o = new Ob; o->b.asg(r->st()); %s return o; }\n// as ._Z1fPvP2Rd %s\n'%((LP[l]%k).replace('BODY','%s(o, %s(t, r));'%(c2,c1)),x)))
      F[x].append((l+str(loc)+'d',F[x][-1][1].replace('Ar() : cap(0), n(0), d(0) {}','Ar() { d = 0; cap = 0; n = 0; }')))
if __name__=='__main__': main()
