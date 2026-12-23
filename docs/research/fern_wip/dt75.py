from dt52 import *
from sweep import *
X=X0%12
def lx(ret,a,args): return 'extern "C" '+ret+' __attribute__((noinline)) stub_'+a+'('+args+') { stub_any(); '+('' if ret=='void' else 'return '+(ret+'()' if ret=='X' else '0')+';')+' }\n'
A='// as .fn_%s %s\n'
if __name__=='__main__':
  s=open('build/try/ke/dummy','w') if 0 else None
  src=open(OK+'000f18f4.cpp').read()
  hd=src[:src.index('struct RefI2')]
  a='00be0fa0'
  sweep(a,[(str(k)+x,hd.replace('extern "C" void stub_any();\n','')+'struct RefI2 { int k; char** a; };\nstruct Rk : Ref<2> { Rk(RefBlock<2>* q) { p = q; if (p) '+x+' } };\nstatic inline char* dat(Rk& r) { RefI2* i = (RefI2*)r.p->e; return *i->a + i->k; }\nextern "C" { RefBlock<2>* fn_00be0f50(void*, u32); void fn_00bc4b40(void*, void*, u32); void fn_010566c4(void*, u32); }\nextern "C" Rk fn_00be0fa0(void* a, void* b, u32 n) { '+f+' fn_00bc4b40(d, b, (n + 15) & ~15); fn_010566c4(d, n); return r; }\n'+A%(a,a)) for k,f in enumerate(('Rk r(fn_00be0f50(a, n)); char* d = dat(r);',)) for x in ('{ vai* n = (vai*)&p->n; ++*n; *n; }','p->addref();')],2)
  H='struct H { void* p; H(void* q) : p(q) { if (p) fn_00bc37a0(p); } ~H() { rel(); } void rel() { if (p) { fn_00bc3740(p); p = 0; } } H& operator=(const H& o) { if (this != &o) { rel(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };\n'
  EX2='extern "C" { void fn_00bc37a0(void*); void fn_00bc3740(void*); int fn_00035700(u32); void fn_00035734(u32, int*, int*); void* fn_00bc7820(void*, u32, u32, const char*, int); void fn_00035ad4(u32); void fn_00035cc0(u32); }\nextern const char g_s[];\n'
  for a,D1x,fs in (('004cb478','struct D { char q[72]; H h; int a, b; };\n',('if (fn_00035700(d->a) == 6) { @ fn_00035ad4(d->a); d->a = -1; fn_00035cc0(d->b); d->b = -1; }','if (fn_00035700(d->a) != 6) return; @ fn_00035ad4(d->a); d->a = -1; fn_00035cc0(d->b); d->b = -1;')),
   ('004d5e20','struct D { char q[8]; H h; char z[548]; int a; };\n',('if (d->a != -1) { int r = fn_00035700(d->a); if (r == 6) { @ } else if (r >= 0) return; fn_00035ad4(d->a); d->a = -1; }','if (d->a == -1) return; int r = fn_00035700(d->a); if (r == 6) { @ } else if (r >= 0) return; fn_00035ad4(d->a); d->a = -1;'))):
   it=[]
   for K in (32,40,48):
    for bd in ('int x, y; fn_00035734(d->a, &x, &y); K k; d->h = H(fn_00bc7820(&k, x, y, g_s, 0));','int x, y; K k; fn_00035734(d->a, &x, &y); d->h = H(fn_00bc7820(&k, x, y, g_s, 0));','int x, y; fn_00035734(d->a, &x, &y); d->h = H(fn_00bc7820(&K(), x, y, g_s, 0));'):
     for f in fs:
      it.append((f'{K}{bd[-60:]}{f[:20]}',R+EX2+H+'struct K { K() __asm__("fn_00bc39e0"); char c[%d]; };\n'%K+D1x+'extern "C" void fn_'+a+'(D* d) { '+f.replace('@',bd)+' }\n'+A%(a,a)))
   r=sweep(a,it,2); show(a,r[0][2])
  a='0056bf58'; it=[]
  for f in ('u32 k = fn_005a5e48(&x, 0); if (k) @1','if (u32 k = fn_005a5e48(&x, 0)) @1'):
   it.append((f,R+X+B3+lx('X','00563dcc','u32, u32')+lx('u32','0055f2a8','u32*, u32')+lx('void','0056bd80','u32*, u32, u32, u32')+lx('u8','00562e2c','u32')+'extern "C" { u32 fn_005a5e48(X*, int); void fn_0056ebbc(u32, u32); u8 fn_00559300(X*); s8 fn_00559430(X*); void fn_005a635c(X*); u8 fn_005a6220(X*); void fn_005a615c(X*); void fn_005a74f8(X*); }\nextern "C" void fn_0056bf58(u32* t, u32 id) { X x = stub_00563dcc(t[0], id); '+f.replace('@1','stub_0056bd80(t, stub_0055f2a8(t, id), k, id);')+' if (stub_00562e2c(t[0]) && fn_00559430(&x) == 2) { fn_005a635c(&x); if (fn_005a6220(&x)) fn_005a615c(&x); } fn_0056ebbc(t[3], id); if (fn_00559300(&x) && fn_00559430(&x) == 0) fn_005a74f8(&x); }\n'+A%(a,a)))
  r=sweep(a,it,2); show(a,r[0][2])
  a='00568c14'; it=[]
  for f in ('if (!fn_0055b318(&x)) continue; @','if (fn_0055b318(&x)) { @ }'):
   for h in ('u32 q = stub_0055eb2c(d->w, (u16)fn_00559934(&x)); if (q) stub_00563354(q, d->v, (u16)fn_00559934(&x));',):
    for l in ('for (int i = 0; i != n; i++)','for (int i = 0; i < n; i++)'):
     for z in (40,41,42,43):
      it.append((f+l+str(z),R+X+B3+lx('void','005609a8','void*, void*')+lx('int','005648c8','void*, u32*')+lx('u32','0055eb2c','void*, int')+lx('void','00563354','u32, void*, int')+lx('u8','00560e48','void*, X*, u32')+'extern "C" int fn_00559934(X*);\nstruct D { char q[24]; void* v; char z[127664]; void* w; };\nextern "C" void fn_00568c14(D* d) { stub_005609a8(d->w, d->v); u32 a[%d]; int n = stub_005648c8(d, a); '%z+l+' { X x; stub_00560e48(d, &x, a[i]); '+f.replace('@',h)+' } }\n'+A%(a,a)))
  r=sweep(a,it,2); show(a,r[0][2],40)
