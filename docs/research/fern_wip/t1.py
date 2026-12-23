import s4; from s4 import *
F.clear()
VQ='typedef __attribute__((altivec(vector__))) float Qd;\nstruct Vx { Qd q; Vx() {} void z() { q = (Qd)__builtin_altivec_vxor((__attribute__((altivec(vector__))) int)q, (__attribute__((altivec(vector__))) int)q); } void z2() { Qd k = {0, 0, 0, 0}; q = k; } };\n'
RI16=RD.replace('virtual int v16();','virtual int v16(void*, int);')
def mk(lv,zf,dt,sw,ex):
  arr=['Ar<Op> a16;','Ar<Op> a28;','Ar<Op> a40;','Ar<Op> a52;','Ar<Op> a64;','Ar<Op> a76;']
  cl='struct B0 : stub_C { Bf b; B0() {} virtual ~B0(); };\n'
  base='B0'
  for i in range(lv): cl+='struct Bx%d : %s { Bx%d() {} virtual ~Bx%d(); };\n'%(i,base,i,i); base='Bx%d'%i
  cl+='struct Bd { Vx v[2]; Bd() { %s } };\n'%zf
  cl+='struct Ob : %s { %s Bd bd; Ob() {} %s NW };\n'.replace('NW',NW)%(base,' '.join(arr),'virtual ~Ob();' if dt else '')
  ext=nt('Rx*','fn_00b172ac','void*, Rd*')+nt('void','fn_00b1793c','void*, Rd*, void*')+nt('void','fn_00b197f0','void*, Rd*, void*')+nt('void','fn_00b17b78','void*, Rd*, void*')+'extern "C" { void fn_00c6eb6c(void*, const Op&); void fn_00c6ed08(void*, const Op&); void fn_00b0b86c(void*); void fn_00b0b198(void*); }\nstruct Mm { char x[20]; int a; };\n'
  cs='case 12: { Op w(fn_00b172ac(t, r)); if (w.p) fn_00c6ed08(&o->a40, w); break; } case 15: fn_00b17b78(t, r, o); break; case 30: fn_00b197f0(t, r, o); break; case 50: fn_00b1793c(t, r, o); break;'
  if sw: cs='case 12: { Rx* w = fn_00b172ac(t, r); if (w) fn_00c6ed08(&o->a40, Op(w)); break; } case 15: fn_00b17b78(t, r, o); break; case 30: fn_00b197f0(t, r, o); break; case 50: fn_00b1793c(t, r, o); break;'
  return W+P4+VQ+RI16+cl+ext+'void f(void* t, Rd* r, int, Mm* m) { Ob* o = new Ob; %s %s fn_00b0b86c(o); r->lv(); fn_00b0b198(o); }\n// as ._Z1fPvP2RdiP2Mm 00b19ab0\n'%('fn_00c6eb6c(&m->a, Op((Rx*)o));' if ex==0 else '{ Op w((Rx*)o); fn_00c6eb6c(&m->a, w); }',lp(cs).replace(' r->lv();',''))
for lv in (0,1):
 for zi,zf in enumerate(('v[0].z(); v[1].z();','v[1].z(); v[0].z();','v[0].z2(); v[1].z2();','v[1].z2(); v[0].z2();')):
  for dt in (0,1):
   for sw in (0,1): F.setdefault('00b19ab0',[]).append(('%d%d%d%d'%(lv,zi,dt,sw),mk(lv,zf,dt,sw,0)))
if __name__=='__main__': main()
