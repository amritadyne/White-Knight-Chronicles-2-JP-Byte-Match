import c3; from c3 import *
F.clear()
def cls2(lx,ob,ar,zi,vt):
  s='struct stub_M { stub_M(); u8 b; };\nstruct Bd { Vx a, b; Bd() { a.z2(); b.z2(); } };\n'
  s+='struct B0 : stub_C { Bf b; B0() {} virtual ~B0(); };\n'
  s+=('struct Xb : B0 { Ar<Op> a; Xb() {} virtual ~Xb(); %s };\n'%NW)
  s+='struct Ob : B0 { %s int pad[2]; Bd bd; int f96, f100; int q[2]; Ob() %s virtual ~Ob(); %s };\n'%({'0':'stub_M m; Ar<%s> a20, a32, a44;'%vt,'1':'stub_M m; int n, c; void* d; Ar<%s> a32, a44;'%vt}[ar],zi,NW)
  return s
o=None
E0='o->b.asg(r->st()); fn_00b0b6d4(o, new Xb);'
for ar in '01':
 for zk,zi in (('0','{}'),('1',': n(0), c(0), d(0) {}'),('2','{ n = 0; c = 0; d = 0; }')):
  if (ar=='0')!=(zk=='0'): continue
  for vt in ('Op','int','Bf'):
   for ck,c in {'a':E0,'b':'o->b.asg(r->st()); Xb* x = new Xb; fn_00b0b6d4(o, x);'}.items():
    A_('00b20814',ar+zk+vt+ck,W+P4+vx+RR+EX+G+cls2(0,0,ar,zi,vt)+'''void* f(void* t, Rd* r) { int t0 = fn_00b2e154(); int t1 = fn_00b558c0(gp_01550c04); Ob* o = new Ob; %s r->en(); while (r->nx(0)) { switch (r->kd()) { case 1: case 32: break; case 2: fn_00b0b608(o, fn_00b1909c(t, r)); break; case 4: fn_00b1ee08(t, r, o, (u32)-1, 0); break; case 42: { %s %s break; } case 46: fn_00b0b7a0(o, fn_00b1bb3c(t, r)); break; default: fn_00b15e24("unknown block in MDS block"); break; } } r->lv(); o->f96 = fn_00b2e154() - t0; o->f100 = fn_00b558c0(gp_01550c04) - t1; return o; }
// as ._Z1fPvP2Rd 00b20814
'''%(c,D3[0],lpp))
if __name__=='__main__': main()
