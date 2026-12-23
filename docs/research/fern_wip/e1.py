import d1; from d1 import *
z1=dict(F['00b1b0e4'])['1int']; F.clear()
src=open(S+'/hkok/00b19ab0.cpp').read() if 'S' in globals() else open(os.environ['S']+'/hkok/00b19ab0.cpp').read()
open('/dev/null')
i=src.index('struct Bd {'); head=src[:i].replace('struct B0 : stub_C { B0() {} virtual ~B0(); };\n','')
CL='struct Bd { Vx a, b; Bd() { a.z2(); b.z2(); } };\n'
Y0='struct Y0 : stub_C { Y0() {} virtual ~Y0(); };\n'
j=src.index('struct Ob : B0 {'); k=src.index('\n',j)
Y=src[j:k+1].replace('struct Ob : B0','struct Yb : Y0').replace('Ob() {}','Yb() {}')
OB=L['1']+'\nstruct Ob : B0 { u32 f16; Ar<ELT> a20; Bd bd; Ob(u32 i) { f16 = i; } virtual ~Ob(); '+NW+' };\n'
MZ2=MZ+nt('Rx*','fn_00b172ac','void*, Rd*')+nt('void','fn_00b197f0','void*, Rd*, void*')+nt('void','fn_00b17b78','void*, Rd*, void*')+'extern "C" { void fn_00b0bad0(Mz*, void*); void fn_00c6eb6c(void*, const Op&); void fn_00c6ed08(void*, const Op&); void fn_00b0b198(void*); void fn_00c6fc38(void*, const void*); }\n'
C12={'a':'g = Op(fn_00b172ac(t, r));','b':'{ Op z(fn_00b172ac(t, r)); g = z; }','c':'g = fn_00b172ac(t, r);'}
C15={'a':'Yb* y = new Yb; fn_00c6fc38(&y->a16, &cur->a16);','b':'Yb* y = new Yb; y->a16 = cur->a16;'}
P={'a':'if (g.p) fn_00c6ed08(&y->a40, Op(g));','b':'fn_00c6ed08(&y->a40, Op(g));','c':'{ Op z(g); fn_00c6ed08(&y->a40, z); }','d':'fn_00c6ed08(&y->a40, Op(g.p));'}
CU={'a':'Yb* cur = new Yb; Op h((Rx*)cur); Op g;','b':'Op h; Op g; Yb* cur = new Yb; h = Op((Rx*)cur);'}
for a,c12 in C12.items():
 for p,pu in P.items():
  for c,cu in CU.items():
   y=Y
   A_('00b1e78c',a+p+c,head+CL+Y0+y+OB.replace('ELT','Rx*')+MZ2+'void f(void* t, Rd* r, Mz* m, u32 i) { Ob* o = new Ob(i); o->b.asg(m->d->v[i]->nm); fn_00b0bad0(m, o); %s r->en(); while (r->nx(0)) { switch (r->kd()) { case 12: %s break; case 15: { %s %s { Op w((Rx*)y); fn_00c6eb6c(&o->a20, w); } fn_00b0b198(y); o->bd = y->bd; fn_00b197f0(t, r, y); break; } case 30: fn_00b17b78(t, r, cur); break; } } r->lv(); }\n// as ._Z1fPvP2RdP2Mzj 00b1e78c\n'%(cu,c12,C15['a'],pu))
if __name__=='__main__': main()
