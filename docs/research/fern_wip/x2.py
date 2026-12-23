import w2; from w2 import *
F.clear()
R3=RR.replace('virtual int v17(); };','virtual int v17(); virtual const void* v18(u32); virtual const char* v19(u32); };'); assert R3!=RR
H='struct Oo { char x[8]; Bf b; float f16[4], f32[4], f48[4]; float f64; int y[3]; Ar<Op> a80, a92; };\nextern "C" void fn_00b147d4(void*, Rd*, Ar<Op>*);\n'
L={'p':'float* p = o->%s; for (u32 i = 0; i < b; i++) { float f; r->v16(&f, 4); *p++ = f; }','i':'for (u32 i = 0; i < b; i++) { float f; r->v16(&f, 4); o->%s[i] = f; }','q':'for (int i = 0; i < b; i++) { float f; r->v16(&f, 4); o->%s[i] = f; }'}
Z={'a':'if (o->b.p == 0) { char* q = (char*)fn_00b2e4dc(1, 8); if (q) { q[0] = 0; o->b.set(q, 1); } }','b':'if (!o->b.p) o->b.emp();'}
P6=P4.replace('u32 n; char* p; Bf()','void emp() { char* q = (char*)fn_00b2e4dc(1, 8); if (q) { q[0] = 0; char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); p = q; n = 1; } } u32 n; char* p; Bf()',1); assert P6!=P4
for l in L:
 for z in Z:
  for f in 'w':
   for q in (0,1):
    c='switch (k) { case 1: { %s break; } case 2: { %s break; } case 3: { %s break; } case 25: o->b.asg(r->v19(b)); break; case 27: { float v; if (fn_00ae5020(r, &v, 1, x, b)) o->f64 = v; break; } %s }'%(L[l]%'f16',L[l]%'f48',L[l]%'f32',df)
    A_('00b18790',l+z+f+str(q),W+P6+R3+EX+H+'void f(void* t, Rd* r, Oo* o) { u16 k, x, b; %s %s r->en(); while (r->nx(0)) { switch (r->kd()) { case 40: fn_00b147d4(t, r, &o->a80); break; case 41: fn_00b147d4(t, r, &o->a92); break; } } r->lv(); }\n// as ._Z1fPvP2RdP2Oo 00b18790\n'%(lpx(f,c),Z[z]) if not q else W+P6+R3+EX+H+'void f(void* t, Rd* r, Oo& o_) { Oo* o = &o_; u16 k, x, b; %s %s r->en(); while (r->nx(0)) { switch (r->kd()) { case 40: fn_00b147d4(t, r, &o->a80); break; case 41: fn_00b147d4(t, r, &o->a92); break; } } r->lv(); }\n// as ._Z1fPvP2RdR2Oo 00b18790\n'%(lpx(f,c),Z[z]))
if __name__=='__main__': main()
