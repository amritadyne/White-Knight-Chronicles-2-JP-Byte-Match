import x6; from x6 import *
F.clear()
z=z.replace('void asg0(','void chk0() { if (!p) asg0(""); } bool ok() const { return p != 0; } void asg0(')
K={'1':'o->b.chk0();','2':'Bf* w = &o->b; if (!w->p) w->asg0("");','3':'char** w = &o->b.p; if (!*w) o->b.asg0("");','4':'if (!*(char**)((char*)o + 12)) o->b.asg0("");','5':'if (!((char**)o)[3]) o->b.asg0("");','6':'if (!*(char**)((u32)o + 12)) o->b.asg0("");','7':'if (!o->b.ok()) o->b.asg0("");','8':'const Bf& w = o->b; if (!w.p) o->b.asg0("");','9':'Bf* w = &o->b; if (w->p == 0) o->chk("");','a':'Bf* w = (Bf*)((char*)o + 8); if (!w->p) w->asg0("");','b':'Bf* w = (Bf*)&o->b.n; if (!w->p) w->asg0("");','c':'{ Bf* w = &o->b; for (; !w->p;) { w->asg0(""); break; } }'}
B0=z.replace(C,'@@')
for k,v in K.items(): A_('00b18790',k,B0.replace('@@',v))
t=B0.replace('float f64;','struct Bz { float v; void s(float x) { v = x; } } f64_;').replace('o->f64 = v','o->f64_.s(v)')
A_('00b18790','t',t.replace('@@',C))
t=B0.replace('o->b.asg(r->v19(b))','w->asg(r->v19(b))').replace('u16 k, x, b;','u16 k, x, b; Bf* w = &o->b;')
A_('00b18790','u',t.replace('@@','if (!w->p) w->asg0("");'))
A_('00b18790','v',B0.replace('void f(','static inline void ld(Oo* o) { %s }\nvoid f('%C).replace('@@','ld(o);'))
A_('00b18790','w',B0.replace('extern "C" void','extern "C" void').replace('void f(void* t, Rd* r, Oo* o) {','void f(void* t, Rd* r, Oo* const& oo) { Oo* o = oo;').replace('@@',C).replace('P2Oo','RKP2Oo'))
if __name__=='__main__': main()
