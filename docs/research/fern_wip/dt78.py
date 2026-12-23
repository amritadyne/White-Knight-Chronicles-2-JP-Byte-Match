from dt75 import *
from dt38 import HK
PH='extern "C" { void fn_00032e9c(void*); void fn_00032f00(void*); }\nstruct Ph { void** p; Ph(const Ph& o) : p(o.p) { if (p) fn_00032e9c(*p); } Ph(void** q) : p(q) { if (p) fn_00032e9c(*p); } ~Ph() { if (p) { fn_00032f00(*p); p = 0; } } };\n'
VV='struct V%d { '+' '.join('virtual void f%d();'%i for i in range(0))
def vc(name,slots):
  s='struct '+name+' { '; k=0
  for i in range(max(slots)+1): s+=(slots[i] if i in slots else f'virtual void z{i}();')+' '
  return s+'};\n'
if __name__=='__main__':
  it=[]
  for i,b in enumerate(('void* w = *G2->p; void* t = G1->q->a->v; void** q; if (n > 0) q = fn_002e58d4(w, fn_00039e24(*p), 0); else q = fn_002e59c8(w, fn_003a1cb0(t)); if (q) { u16 id = fn_00189f14(*q); if (id) { X x; if (fn_00563c90(fn_0054bb50(), &x, id)) { fn_0003b008(h, fn_00558894(&x)); return; } } } fn_0003b008(h, 0);',
     'void* t = G1->q->a->v; void* w = *G2->p; void** q; if (n > 0) q = fn_002e58d4(w, fn_00039e24(*p), 0); else q = fn_002e59c8(w, fn_003a1cb0(t)); if (q) { int id = fn_00189f14(*q); if ((u16)id) { X x; if (fn_00563c90(fn_0054bb50(), &x, id)) { fn_0003b008(h, fn_00558894(&x)); return; } } } fn_0003b008(h, 0);')):
   for idt in ('u16','int'):
    it.append((f'{i}{idt}',R+X+'struct G1a { char p[268]; void* v; };\nstruct G1b { char p[8]; G1a* a; };\nstruct G1t { char p[108]; G1b* q; };\nextern G1t* G1;\nstruct G2t { void** p; };\nextern G2t* G2;\nextern "C" { void* fn_00039e24(void*); void** fn_002e58d4(void*, void*, int); void** fn_002e59c8(void*, void*); void* fn_003a1cb0(void*); '+idt+' fn_00189f14(void*); void* fn_0054bb50(); u8 fn_00563c90(void*, X*, u16); int fn_00558894(X*); void fn_0003b008(void*, int); }\nextern "C" void fn_003779e8(void* h, int n, void** p) { '+b+' }\n'+A%('003779e8','003779e8')))
  a='003779e8'; r=sweep(a,it,2); show(a,r[0][2],30)
  a='005f388c'; it=[]
  for i,b in enumerate(('x = fn_00552830(o->f(3)); int r = fn_0055b318(&x) && fn_00557194(&x); return r;','x = fn_00552830(o->f(3)); return fn_0055b318(&x) && fn_00557194(&x);','x = fn_00552830(o->f(3)); bool r = false; if (fn_0055b318(&x)) r = fn_00557194(&x); return r;','x = fn_00552830(o->f(3)); u8 r = 0; if (fn_0055b318(&x)) r = fn_00557194(&x); return r;')):
   for g in ('if (!G1->q) return 0; if (!G1->q->a) return 0; void* c = G1->q->a->v; if (!c) return 0; V* o = fn_003fd62c(c, t->k, 0, 0); if (!o) return 0; { X x; @ }','if (G1->q && G1->q->a && G1->q->a->v) { V* o = fn_003fd62c(G1->q->a->v, t->k, 0, 0); if (o) { X x; @ } } return 0;','G1b* q = G1->q; if (q) { G1a* a = q->a; if (a) { void* c = a->v; if (c) { V* o = fn_003fd62c(c, t->k, 0, 0); if (o) { X x; @ } } } } return 0;'):
    it.append((f'{i}{g[:30]}',R+'struct X { void* a; void* b; u16 k; X() __asm__("fn_00556538"); ~X() __asm__("fn_00556554"); X(const X& o); };\n'+vc('V',{7:'virtual void* f(int);'})+'struct G1a { char p[272]; void* v; };\nstruct G1b { char p[8]; G1a* a; };\nstruct G1t { char p[108]; G1b* q; };\nextern G1t* G1;\nstruct T { char p[4456]; u16 k; };\nextern "C" { V* fn_003fd62c(void*, u16, int, int); X fn_00552830(void*); u8 fn_0055b318(X*); u8 fn_00557194(X*); }\nextern "C" int fn_005f388c(T* t) { '+g.replace('@',b)+' }\n'+A%(a,a)))
  r=sweep(a,it,2); show(a,r[0][2],30)
  a='0056b710'; it=[]
  XX='struct X { void* a; void* b; u16 k; X() __asm__("fn_00556538"); X(void* a_, void* b_, u16 k_) __asm__("bad"); ~X() __asm__("fn_00556554"); };\nextern "C" u8 fn_0055b318(X*);\n'
  for i,b in enumerate(('X x; x.a = a; x.b = b; x.k = i; *o = x; fn_0055b318(&x); return 1;','X x; x.b = b; x.k = i; x.a = a; *o = x; fn_0055b318(&x); return 1;','X x; x.a = a; x.b = b; x.k = i; *o = x; return fn_0055b318(&x), 1;')):
   for ty in ('s64','u64'):
    for cn in ('if (n == c) { @ } c++;','if (n != c) { c++; continue; } @'):
     for ar in ('u32','int'):
      it.append((f'{i}{ty}{cn[:12]}{ar}',R+XX+f'extern "C" {{ u8 fn_00570700(void*, {ar}); u16 fn_00570738(void*, {ar}); }}\nextern "C" int fn_0056b710(void* a, void* b, X* o, int n) {{ int c = 0; for ({ty} i = 0; i != 40; i++) {{ if (fn_00570700(b, i) != 2) continue; if (fn_00570738(b, i) == 0) continue; '+cn.replace('@',b)+' } return 0; }\n'+A%(a,a)))
  r=sweep(a,it,2); show(a,r[0][2],30)
  a='00294cf8'; it=[]
  for i,b in enumerate(('void* g = fn_0054bb50(); if (g && t->a) { @ }','void* g = fn_0054bb50(); if (!g) return; if (!t->a) return; @')):
   for q in ('void* r = stub_002918d4(q->a, 0); if (r) { % }','if (void* r = stub_002918d4(q->a, 0)) { % }'):
    for s in ('t->c = 0; t->d |= 1;','t->d |= 1; t->c = 0;'):
     it.append((f'{i}{q[:9]}{s[:9]}',R+X+B3+lx('void*','002918d4','void*, int')+lx('void','00292da4','void*, void*, int, int, X*, int')+'struct Q { void* a; u16 b; };\nstruct T { u16 k; void* a; char w[42]; u8 c; char z[6]; u8 d; };\nstruct G { char p[100]; void* q; };\nextern G* G_t;\nextern "C" { void* fn_0054bb50(); Q* fn_00189e78(u16); u8 fn_00563c90(void*, X*, u16); void fn_00310d80(void*); void fn_00310900(void*); }\nextern "C" void fn_00294cf8(T* t) { '+b.replace('@','Q* q = fn_00189e78(t->k); if (q->a) { '+q.replace('%','X x; fn_00563c90(g, &x, q->b); if (fn_0055b318(&x)) { stub_00292da4(t, r, 0, 0, &x, 1); '+s+' void* y = G_t->q; if (y) { fn_00310d80(y); fn_00310900(y); } }')+' }')+' }\n'+A%(a,a)))
  r=sweep(a,it,2); show(a,r[0][2],30)
  a='00246d04'; it=[]
  for rt in ('bool','u8','int'):
   for ty in ('bool','u8'):
    for i,b in enumerate(('if (!p) return 0; void* g = *G; if (!g) return 0; @','void* g; if (!p || !(g = *G)) return 0; @','if (p) { void* g = *G; if (g) { @ } } return 0;')):
     for e in ('r &= stub_002468d8(g, p, k, &x, a, b);','r = stub_002468d8(g, p, k, &x, a, b) & r;','r = r & stub_002468d8(g, p, k, &x, a, b);'):
      it.append((f'{rt}{ty}{i}{e[:12]}',R+X+lx('u8','0023a980','void*, u32, u32*, X*')+lx(rt,'0023f0b0','void*, void*, u32, X*, void*, float, int')+lx(rt,'002468d8','void*, void*, u32, X*, u8, u8')+'struct P { int a; u32 b; };\nextern void** G;\nextern "C" int fn_00246d04(P* p, u8 a, u8 b, void* c, float f) { '+b.replace('@','u32 k = 0; X x; '+ty+' r = 0; if (stub_0023a980(g, p->b, &k, &x)) { r = stub_0023f0b0(g, p, k, &x, c, f, 1); '+e+' } return r;')+' }\n'+A%(a,a)))
  r=sweep(a,it,2); show(a,r[0][2],30)
