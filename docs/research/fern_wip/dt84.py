from dt75 import *
from dt78 import vc,PH,HK
from dt69 import MF
if __name__=='__main__':
  a='001697e4'; src=open('build/try/sw/001697e4_2.cpp').read().replace('extern "C" void stub_any();\n','',1); it=[]
  for i,(d,u) in enumerate((('struct Qh { Q* p; Q* get() const { return p; } };\n','q->get()'),('struct Qh { Q* p; Q* operator->() const { return p; } Q& operator*() const { return *p; } operator Q*() const { return p; } };\n','(Q*)*q'),('struct Qh { Q* p; }; static inline Q* gt(Qh* q) { return q->p; }\n','gt(q)'),('struct Qh { Q* p; bool ok() const { return p != 0; } Q* get() const { return p; } };\n','q->ok() ? q->get() : 0'))):
   for w in (0,1):
    s=src.replace('extern "C" int fn_001697e4(void* s, Q** q',d+'extern "C" int fn_001697e4(void* s, Qh* q').replace('= *q;','= '+u+';')
    if w: s=s.replace('extern "C" int fn_001697e4','static inline int go(void* s, Qh* q) { return stub_001693b8(s, q); }\nextern "C" int fn_001697e4').replace('if (!stub_001693b8(s, q))','if (!go(s, q))')
    it.append((f'{i}{w}',s))
  r=sweep(a,it,2); show(a,r[0][2],30)
  a='00563b0c'; it=[]
  XX='struct X { void* a; void* b; u16 k; X() __asm__("fn_00556538"); ~X() __asm__("fn_00556554"); };\nextern "C" { u8 fn_0055b318(X*); u16 fn_00570738(void*, u32); }\n'
  LL='extern "C" T __attribute__((noinline)) stub_0055e9bc(u16 h) { stub_any(); return 0; }\n'
  Z=['*o = X(); return 0;','X x; *o = x; return 0;']
  E2=['X x; x.a = a; x.b = b; x.k = t; *o = x; return fn_0055b318(o);','X x; x.a = a; x.b = b; x.k = t; *o = x; r = fn_0055b318(o); return r;']
  for T in ('u16','u32','void*'):
   for z in Z:
    for e in (0,1):
     for i,b in enumerate(('int r = 0; if ((u16)h == 0) { @ } T t = stub_0055e9bc(h); if ((u16)h != fn_00570738(b, (u32)t)) { @ } %','int r = 0; if ((u16)h == 0) { @ } T t = stub_0055e9bc(h); if ((u16)h == fn_00570738(b, (u32)t)) { % } @','int r = 0; if ((u16)h == 0) { @ } else { T t = stub_0055e9bc(h); if ((u16)h == fn_00570738(b, (u32)t)) { % } } @')):
      for rr in (0,1):
       zz=z.replace('return 0;','return r;') if rr else z
       it.append((f'{T}{i}{e}{z[:4]}{rr}',R+XX+LL.replace('T ',T+' ',1)+'extern "C" int fn_00563b0c(void* a, void* b, X* o, u16 h) { '+b.replace('@',zz).replace('%',E2[e]).replace('T t',T+' t').replace('x.k = t','x.k = (u32)t')+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],60)
  a='0034c47c'; it=[]
  OO='struct OB { virtual ~OB() {} };\nstruct O : OB { O(int) __asm__("fn_002cec28"); virtual ~O() {} char p[12]; };\nextern "C" { void* fn_002aeebc(void*); float fn_0003fa18(void*); void fn_002c1edc(void*, void*, O*); u8 fn_002cec88(O*); int fn_002cec80(O*); void fn_002c0298(void*, u16, int); }\nstruct Gt { char p[8]; void* q; };\nextern Gt* G_t;\nstruct A8 { int a, b; };\n'
  for V in ('struct V3 { float x, y, z; V3(float a, float b, float c) { x = a; y = b; z = c; } };\n','struct V3 { float x, y, z; V3(float a, float b, float c) : x(a), y(b), z(c) {} } __attribute__((aligned(16)));\n','union V3 { float f[4]; vec_float4 v; V3(float a, float b, float c) { f[0] = a; f[1] = b; f[2] = c; } };\n'):
   for i,b in enumerate(('void* t = fn_002aeebc(G_t->q); float x = fn_0003fa18(p); float y = fn_0003fa18(p + 1); float z = fn_0003fa18(p + 2); @','void* t = fn_002aeebc(G_t->q); float x = fn_0003fa18(p++); float y = fn_0003fa18(p++); float z = fn_0003fa18(p); @')):
    for j,c in enumerate(('O o(0); V3 v(x, y, z); fn_002c1edc(t, &v, &o); if (fn_002cec88(&o)) { fn_002c0298(t, fn_002cec80(&o), 0); } return 1;','O o(0); V3 v(x, y, z); fn_002c1edc(t, &v, &o); if (!fn_002cec88(&o)) return 1; fn_002c0298(t, fn_002cec80(&o), 0); return 1;','V3 v(x, y, z); O o(0); fn_002c1edc(t, &v, &o); if (!fn_002cec88(&o)) return 1; fn_002c0298(t, fn_002cec80(&o), 0); return 1;','O o(0); fn_002c1edc(t, &V3(x, y, z), &o); if (!fn_002cec88(&o)) return 1; fn_002c0298(t, fn_002cec80(&o), 0); return 1;')):
     it.append((f'{V[:9]}{i}{j}',R+OO+V+'extern "C" int fn_0034c47c(A8* p) { '+b.replace('@',c)+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],60)
  a='005bcc04'; it=[]
  h=R+X+B3+vc('V',{16:'virtual void* f(int);',114:'virtual void g(int, int, int, int);'})+'struct Ga { int a; void* b; };\nstruct G1a { char p[272]; Ga* v; };\nstruct G1b { char p[8]; G1a* a; };\nstruct G1t { char p[108]; G1b* q; };\nextern G1t* G1;\nextern void* G3;\nstruct T { char p[8]; void* a; u16 b; };\nextern "C" { X fn_00563dcc(void*, u16); u8 fn_005598f0(X*); V* fn_003fc9f8(Ga*, u32); void fn_003fb2e0(void*, void*, int); void fn_0055e700(void*, void*); }\nextern "C" void fn_005bcc04(T* t) { X x = fn_00563dcc(t->a, t->b); '
  for i,b in enumerate(('Ga* g = G1->q->a->v; V* r = fn_003fc9f8(g, 0x5EBA8952); void* c = g->b; if (r) { @ }','Ga* g = G1->q->a->v; V* r = fn_003fc9f8(g, 0x5EBA8952); char* c = (char*)g->b; if (r) { @ }')):
   for j,c in enumerate(('fn_003fb2e0((char*)c + 264, r->f(3), 1); r->g(1, 3, 0, 0);','void* w = r->f(3); fn_003fb2e0((char*)c + 264, w, 1); r->g(1, 3, 0, 0);')):
    for l,bb in nest([('?','fn_0055b318(&x)'),('?','fn_005598f0(&x)'),b.replace('@',c)+' fn_0055e700(t->a, G3);']):
     it.append((f'{i}{j}{l}',h+bb+' }\n'+A%(a,a)))
     it.append((f'{i}{j}{l}X',(h+bb+' }\n'+A%(a,a)).replace('extern void* G3','extern char G3[]')))
  r=sweep(a,it,3); show(a,r[0][2],60)
