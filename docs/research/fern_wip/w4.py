import w3; from w3 import *
F.clear()
def bld(zf,tc,f,ini,dc,fx,md):
  vx=VQ.replace('struct Vx { Qd q; Vx() {}','struct Vx { union { Qd q; float f[4]; }; Vx() {} Vx(float x, float y, float z) { %s } Vx& operator=(const Vx& o) { q = o.q; return *this; } '%fx)
  cl='struct Bd { Vx a, b; Bd() { %s } void set(const Vx& x, const Vx& y) { a = x; b = y; } Bd(const Vx& x, const Vx& y) : a(x), b(y) {} };\n'%zf
  cl+='struct B0 : stub_C { Bf b; B0() {} virtual ~B0(); };\nstruct Ob : B0 { u32 f16; Ar<int> a20; Bd bd; %s virtual ~Ob(); %s };\n'%('Ob(u32 i) : f16(i) {}' if ini else 'Ob() {}',NW)
  return W+P4+vx+RR+EX+cl+MZ+ext+'void f(void* t, Rd* r, Mz* m, u32 i) { Ob* o = new Ob%s; %s o->b.asg(m->d->v[i]->nm); fn_00b0bad0(m, o); %s float v[6]; %s r->en(); while (r->nx(0)) { switch (r->kd()) { case 5: fn_00b19ab0(t, r, m, o); break; } } r->lv(); }\n// as ._Z1fPvP2RdP2Mzj 00b1b0e4\n'%('(i)' if ini else '','' if ini else 'o->f16 = i;',dc,lpx(f,'switch (k) { case 2: if (fn_00ae5020(r, v, 6, x, b)) { %s } break; %s }'%(tc,df)))
FX={'0':'f[0] = x; f[1] = y; f[2] = z;'}
TC={'a':'o->bd.set(Vx(v[0], v[1], v[2]), Vx(v[3], v[4], v[5]));','b':'Vx p(v[0], v[1], v[2]); Vx q(v[3], v[4], v[5]); o->bd.set(p, q);','c':'Vx p(v[0], v[1], v[2]); Vx q(v[3], v[4], v[5]); o->bd.a = p; o->bd.b = q;','d':'Vx p, q; p = Vx(v[0], v[1], v[2]); q = Vx(v[3], v[4], v[5]); o->bd.a = p; o->bd.b = q;','e':'o->bd = Bd(Vx(v[0], v[1], v[2]), Vx(v[3], v[4], v[5]));'}
import t5
for tk,tc in TC.items():
 for f in 'wf':
  for di,dc in enumerate(('u16 k, b, x;','u16 k, x, b;')):
   for zi,zf in enumerate(('a.z2(); b.z2();','b.z2(); a.z2();')):
     A_('00b1b0e4','%s%s%d%d'%(tk,f,di,zi),bld(zf,tc,f,1,dc,FX['0'],0))
if __name__=='__main__': main()
