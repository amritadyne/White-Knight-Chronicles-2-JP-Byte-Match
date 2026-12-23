import q5; from q5 import *
S0=SE[3]; A0=AS[0]
P3=P2.replace(SE[0],S0).replace('struct stub_C { stub_C();','struct stub_C { int rc; stub_C();',1)
F.clear()
NW='void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); }'
# 00b18088: o = new M(96); o->16 = i; o->8 = tab[i]->name; add; loop
H=RD+'''struct Ps { char x[12]; const char* nm; }; struct Tb { char x[24]; Ps** d; }; struct Pk { char x[28]; Tb* t; };
struct stub_M { char x[8]; Bf b; int ix; char y[76]; stub_M(); ~stub_M(); NW };
'''.replace('NW',NW)
K={'0':'case 35: fn_00b14c38(t, r, o); break; case 37: fn_00b17db0(t, r, o); break;','1':'case 37: fn_00b17db0(t, r, o); break; case 35: fn_00b14c38(t, r, o); break;'}
EX=nt('void','fn_00b17db0','void*, Rd*, void*')+nt('void','fn_00b14c38','void*, Rd*, void*')+'extern "C" void fn_00b0ba3c(Pk*, stub_M*);\n'
for k in K:
  for v,b in enumerate(('stub_M* o = new stub_M; o->ix = i; o->b.asg(p->t->d[i]->nm); fn_00b0ba3c(p, o);','stub_M* o = new stub_M(); Tb* q = p->t; o->ix = i; const char* s = q->d[i]->nm; o->b.asg(s); fn_00b0ba3c(p, o);')):
    F.setdefault('00b18088',[]).append((k+str(v),W+P3+H.replace('stub_M();','stub_M();',1)+EX+'void f(void* t, Rd* r, Pk* p, int i) { %s r->en(); while (r->nx(0)) { switch (r->kd()) { %s } } r->lv(); }\n// as ._Z1fPvP2RdP2Pki 00b18088\n'%(b,K[k])))
    F['00b18088'].append((k+str(v)+'r',F['00b18088'][-1][1].replace('Rd* r, Pk* p, int i) {','Rd& r_, Pk& p_, int i) { Rd* r = &r_; Pk* p = &p_;').replace('P2RdP2Pki','R2RdR2Pki')))
# 00b17db0
H=RD+'struct Vb { virtual ~Vb(); };\nstruct stub_N { stub_N(); virtual ~stub_N(); int rc; Bf b; char y[20]; NW };\n'.replace('NW',NW)
EX='extern "C" void fn_00b0b914(void*, stub_N*);\n'
for a,e2 in (('e','extern "C" bool fn_00b142d4(void*, Rd*, stub_N*);\n'),('i','extern "C" u8 fn_00b142d4(void*, Rd*, stub_N*);\n')):
  for v,tl in enumerate(('if (k) fn_00b0b914(m, o); else delete o;','if (!k) { delete o; return; } fn_00b0b914(m, o);')):
    for w in range(2):
      bd='stub_N* o = new stub_N; o->b.asg(r->st()); bool k = false; r->en(); while (r->nx(0)) { switch (r->kd()) { case 38: k = fn_00b142d4(t, r, o); break; } } r->lv(); '+tl
      if w: bd=bd.replace('bool k = false; r->en();','r->en(); bool k = false;')
      F.setdefault('00b17db0',[]).append((a+str(v)+str(w),W+P3+H+EX+e2+'void f(void* t, Rd* r, void* m) { %s }\n// as ._Z1fPvP2RdS_ 00b17db0\n'%bd))
if __name__=='__main__': main()
