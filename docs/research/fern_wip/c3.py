import z9; from z9 import *
D3=['u16 %s, %s, %s;'%p for p in itertools.permutations('kxb')]
F.clear()
vx=VQ
G='extern "C" { int fn_00b2e154(); int fn_00b558c0(void*); void fn_00b15e24(const char*); void fn_00b0b6d4(void*, void*); void fn_00b0b608(void*, void*); void fn_00b0b7a0(void*, void*); extern void* gp_01550c04; }\n'
G+=nt('void*','fn_00b1909c','void*, Rd*')+nt('void*','fn_00b1bb3c','void*, Rd*')+nt('void','fn_00b1ee08','void*, Rd*, void*, u32, u32')+EE
def cls(lv,mid,z,xl):
  s='struct stub_M { stub_M(); u8 b; };\n' if mid=='m' else 'struct stub_M { stub_M(); u8 b; int n, c; void* d; };\n'
  s+='struct B0 : stub_C { B0() {} virtual ~B0(); };\n'
  b='B0' if lv else 'stub_C'
  bb='B0' if xl else 'stub_C'
  s+='struct Xb : %s { Bf b; Ar<Op> a; Xb() {} virtual ~Xb(); %s };\n'%(bb,NW)
  arr='stub_M m; Ar<Op> a20, a32, a44;' if mid=='m' else 'stub_M m; Ar<Op> a32, a44;'
  s+='struct Ob : %s { Bf b; %s int pad[2]; Vx v64, v80; int f96, f100; int q[2]; Ob() %s virtual ~Ob(); %s };\n'%(b,arr,z,NW)
  return s
ZS={'0':'{ v64.z2(); v80.z2(); }','1':'{ m.n = 0; m.c = 0; m.d = 0; v64.z2(); v80.z2(); }','2':'{ v64.z2(); v80.z2(); m.n = 0; m.c = 0; m.d = 0; }'}
for lv in (0,1):
 for xl in (0,1):
  for zk,z in ZS.items():
   for d in (0,):
    mid='m' if zk=='0' else 'n'
    lpp=lpx('w','switch (k) { case 1: { int v; if (fn_00ae3b08(r, &v, x, b)) o->m.b = v != 0; break; } default: fn_00ae4e2c(r, b); break; }')
    A_('00b20814','%d%d%s%d'%(lv,xl,zk,d),W+P4+vx+RR+EX+G+cls(lv,mid,z,xl)+'''void* f(void* t, Rd* r) { int t0 = fn_00b2e154(); int t1 = fn_00b558c0(gp_01550c04); Ob* o = new Ob; o->b.asg(r->st()); fn_00b0b6d4(o, new Xb); r->en(); while (r->nx(0)) { switch (r->kd()) { case 1: case 32: break; case 2: fn_00b0b608(o, fn_00b1909c(t, r)); break; case 4: fn_00b1ee08(t, r, o, (u32)-1, 0); break; case 42: { %s %s break; } case 46: fn_00b0b7a0(o, fn_00b1bb3c(t, r)); break; default: fn_00b15e24("unknown block in MDS block"); break; } } r->lv(); o->f96 = fn_00b2e154() - t0; o->f100 = fn_00b558c0(gp_01550c04) - t1; return o; }
// as ._Z1fPvP2Rd 00b20814
'''%(D3[0],lpp))
if __name__=='__main__': main()
