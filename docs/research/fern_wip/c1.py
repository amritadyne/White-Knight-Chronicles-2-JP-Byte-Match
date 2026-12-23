import w2; from w2 import *
import itertools
F.clear()
G='struct Gx { Gx(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } int rc; Bf b; int f16, f20; char c24[104]; char c128[32]; char a160[12]; };\n'
G=G.replace('struct Gx { Gx();','struct stub_G { stub_G(); ~stub_G();').replace('int rc;','int vt, rc;')
E2=nt('void','fn_00b18790','void*, Rd*, void*')+nt('void*','fn_00b18304','void*, Rd*')+nt('void','fn_00b15308','void*, Rd*, void*')+'extern "C" void fn_00c6e9d0(void*, const Op&);\n'
D3=['u16 %s, %s, %s;'%p for p in itertools.permutations('kxb')]
for i,p in enumerate(D3):
  for f in 'wf':
    for pk,pu in (('h','Op h((Rx*)fn_00b18304(t, r)); if (h.p) fn_00c6e9d0(o->a160, h);'),('n','fn_00c6e9d0(o->a160, Op((Rx*)fn_00b18304(t, r)));')):
      A_('00b18cac',str(i)+f+pk,W+P4+RR+EX+G+E2+'void* f(void* t, Rd* r) { stub_G* o = new stub_G; o->b.asg(r->st()); %s %s r->en(); while (r->nx(0)) { switch (r->kd()) { case 6: fn_00b18790(t, r, o->c24); break; case 7: { %s break; } case 19: fn_00b15308(t, r, o->c128); break; } } r->lv(); return o; }\n// as ._Z1fPvP2Rd 00b18cac\n'%(p,lpx(f,'switch (k) { case 28: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) o->f16 = v; break; } case 30: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) o->f20 = v; break; } %s }'%df),pu))
if __name__=='__main__': main()
