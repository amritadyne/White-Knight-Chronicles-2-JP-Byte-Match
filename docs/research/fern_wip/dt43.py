from dt38 import *
import os
S=os.environ['S']
MA=F('000bf800','void','void*')+'struct Bs { Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); int x; };\nstruct M : Bs { char p[260]; void* o; M(void* q) { o = q; } virtual ~M() { fn_000bf800(this); } };\n'
XQ='extern "C" { X fn_00563dcc(void*, u16); }\n'
NN='struct N { char p[14]; u16 k; u64 a : 1, f : 17, g : 1, h : 45; };\nextern char* g_p;\n'
OO='struct O { O(void*) __asm__("fn_00561e10"); ~O() __asm__("fn_0056f254"); char p[32]; };\nstruct Y { u32 a, b, c; };\n'+loc('void*','0054bb50','')+'extern "C" { void fn_0056f8ec(Y*, O*, void*); u8 fn_0056eed4(Y*); void* fn_0056efdc(Y*); void* fn_0056f030(Y*); void* fn_00bc2ee0(void*, void*, u32); }\n'
LE='extern "C" { void* fn_00bc3b50(void* mem, int n, int cls); void fn_00bc3c50(void* mem, void* p, int n, int cls); }\nstruct tlsr { void* f_0; };\nextern __thread tlsr tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));\nstruct Hk { int v; u16 sz; };\n'
Q9=HKQ(352,49,'Q(void*, void*, u32) __asm__("fn_00bc3ca0");').replace(HK,LE)
if __name__=='__main__':
  X=X0%12
  D('001f536c',R+'extern "C" void fn_00bfe980(void*, u64, u64, u64, Ref<1>*, void*, int);\nextern int S_g[];\nstruct D { int a; D(u64, u64, u64); };\nextern "C" D* fn_001f536c(D* t, u64 a, u64 b, u64 c) { Ref<1> r; fn_00bfe980(t, a, b, c, &r, S_g, 0); return t; }\n','.fn_001f536c')
  TT='struct T { char p[12]; void* v; char q[352]; void* a[10]; u8 z; u8 y; u16 n; };\n'
  C8='extern "C" { Res fn_00bc49d0(void*, int); void fn_004c8f2c(void*, int, int); void fn_004c937c(void*, int); }\n'+F('004c84a4','void','void*, void*, const Res*')+F('004c6ef4','void','void*')+F('004c751c','void','void*, void*, void*')+TT
  for e in ('if (e == 0) { @ return; } fn_004c751c(t, s, e);','if (e) goto l; @ return; l: fn_004c751c(t, s, e);'):
   for i in ('void* e = t->a[t->n]; t->n++;','void* e = t->a[t->n++];'):
    D('004c87f0',R+C8+'extern "C" void fn_004c87f0(T* t, void* s) { '+i+e.replace('@','if (t->v) fn_004c8f2c(t->v, 0, 1); { Res r(fn_00bc49d0(s, 0)); fn_004c84a4(t, s, &r); } fn_004c6ef4(t); fn_004c937c(t->v, 0);')+' }\n','.fn_004c87f0')
  C='extern "C" { void fn_010565d4(void*); void fn_010591e8(void*); void fn_010593e8(u32); void fn_010593a8(u32); }\n'
  for em in ('Rt','Em'):
   C=C.replace('fn_010593a8(u32)','fn_010593a8(u32)')
   for k,l in (('00bd4a28',D1),('00bd48d4',D0)):
    D(k,R+RT+'struct Em : Rt {};\n'+C+'struct B : '+em+' { char p[10620]; char o[1348]; void* h; u32 q; void* r; char w[8]; u8 f; virtual ~B() { f = 0; if (h) fn_010591e8(o); if (q) { fn_010593e8(q); fn_010593a8(q); q = 0; } } };\nstruct D : B { virtual ~D(); };\nD::~D() { if (r) { fn_010565d4(r); r = 0; } }\n',l)
  CO='struct O { O() __asm__("fn_00034bf4"); ~O() __asm__("fn_00034dc8"); int p[3]; };\nstruct O2 { O2() __asm__("fn_00bc39e0"); int p[7]; };\nextern "C" { u8 fn_0003511c(O*, void*, void*, int); void* fn_00034c08(O*); int fn_00034c10(O*); void* fn_010568a4(void*, void*, u32); }\n'
  for b in ('O o; if (!fn_0003511c(&o, s, 0, 0)) return Res(0); O2 b; return Res(fn_010568a4(&b, fn_00034c08(&o), fn_00034c10(&o)));','O o; if (!fn_0003511c(&o, s, 0, 0)) return Res(); O2 b; return Res(fn_010568a4(&b, fn_00034c08(&o), fn_00034c10(&o)));','O o; if (fn_0003511c(&o, s, 0, 0)) { O2 b; return Res(fn_010568a4(&b, fn_00034c08(&o), fn_00034c10(&o))); } return Res();'):
   D('00c27c60',R+CO+'extern "C" Res fn_00c27c60(void*, void* s) { '+b+' }\n','.fn_00c27c60')
  st=['a = 0; b = 0; c = 0;']
  DP('004ccdc8',R+'struct Eb { Eb() __asm__("fn_000c3844"); virtual ~Eb(); char p[68]; };\nstruct E : Eb { int a, b, c; char w[128]; E() { a = 0; b = 0; c = 0; } virtual ~E(); };\nstruct D { char h[48]; E e[14]; char w1[228]; s16 s1, s2; char w2[16]; u8 b1, b2; int i1, i2; u8 b3; float f1, f2; int j1, j2, j3, j4, j5; D(); };\nD::D() { @P@ }\n',['b2 = 0; j4 = 0; s1 = 0; s2 = 0; i1 = 0; j1 = 0; j2 = 0; j3 = 0;','j5 = -1;','b3 = 1;','f1 = 1.5f;','f2 = 2.5f;','b1 = 1;'],mx=60)
  D('005ccbe4',R+MA+'struct N { N() __asm__("stub_005ca5ec"); ~N() __asm__("stub_005ca4cc"); int x[83]; };\nN::N() { stub_any(); }\nN::~N() { stub_any(); }\nextern "C" void fn_000368d4(void*, int);\n'.replace('N::N','extern "C" void stub_any();\n__attribute__((noinline)) N::N',1).replace('\nN::~N','\n__attribute__((noinline)) N::~N')+'struct Z2 { int a, b; Z2() { b = 0; a = 0; } };\nstruct I { char p[24]; Z2 a, b; char q[56]; };\nstruct Q { int a, b, c, d; u8 e, f, g; int h; Q() { a = -1; g = 1; h = 0; b = 0; c = 0; d = 0; e = 0; f = 0; fn_000368d4(this, 0); } };\nstruct D { M m; char z[32]; I i[8]; char y[96]; N n; Q q; D(); };\nD::D() : m(this) {}\n','._ZN1DC1Ev')
  pre=R+X+'struct N { char p[16]; u64 f : 18, g : 1, h : 45; };\nextern void* g_p;\n'+loc('u8','0023a83c','void*, void*, N**, N**, X*')+loc('u8','0023f0b0','void*, N*, N*, X*, void*, float, int')+loc('u8','002468d8','void*, N*, N*, X*, u8, u8')
  for rr in ('r = a1 && b1;','r = (a1 & b1) != 0;','if (a1 & b1) r = 1;','r = b1 && a1;'):
   for t in ('u8','bool','int'):
    D('00246e90',pre+f'extern "C" int fn_00246e90(void* a, u8 b, u8 c, void* d, float f) {{ int r = 0; void* p = g_p; if (p) {{ N* m = 0; N* n = 0; X x; if (stub_0023a83c(p, a, &m, &n, &x)) {{ {t} a1 = stub_0023f0b0(p, m, n, &x, d, f, 1); {t} b1 = stub_002468d8(p, m, n, &x, b, c); {rr} }} }} return r; }}\n','.fn_00246e90')
  for g in ('t->q || t->f',):
   for ty in ('u32 a; int b; u32 c;',):
    for u in ('u32 k = (t->c << 16) | t->a; o->t = t;','o->t = t; u32 k = (t->c << 16) | t->a;'):
     D('000986dc',R+Q9+'extern int S_g[];\nstruct T; struct O { int a, b; T* t; };\nstruct T { '+ty+' char p[20]; Q* q; char w[68]; u8 e, f; };\nextern "C" void fn_000986dc(T* t, O* o) { if ('+g+') return; '+u+' t->q = new Q(o, S_g, k); t->e = 1; }\n','.fn_000986dc')
     for r in ('int r = -1; if (t->f) return r; int n = t->n; if (n > 15) return r; if (t->q[n]) return r; @ t->q[t->n] = q; t->e = 1; return t->n++;','if (t->f || t->n > 15 || t->q[t->n]) return -1; @ t->e = 1; t->q[t->n] = q; return t->n++;'):
      D('00098de8',R+Q9+'extern int S_g[];\nstruct O { int a, b; u32 t; };\nstruct T { '+ty+' char p[24]; int n; Q* q[16]; u8 e, f; };\nextern "C" int fn_00098de8(T* t, O* o) { '+r.replace('@',u.replace('= t;','= (u32)t | 1;')+' Q* q = new Q(o, S_g, k);')+' }\n','.fn_00098de8')
  RC='struct Rc { virtual ~Rc(); int n; };\nstatic inline int inc(int* p) { ++*p; return *(volatile int*)p; }\nstatic inline int dec(int* p) { --*p; return *(volatile int*)p; }\nstruct Rf { Rc* p; Rf(const Rf& o) : p(o.p) { if (p) inc(&p->n); } ~Rf() { if (p && dec(&p->n) == 0) delete p; } };\n'
  D('001f3f2c',R+RC+'struct Rz { void* p; ~Rz(); };\nextern "C" Rz fn_000f1ee4(Rc*, void*);\nextern "C" Rz fn_001f3f2c(Rf* a, void* b) { Rf r(*a); return fn_000f1ee4(r.p, b); }\n','.fn_001f3f2c')
  s=open(S+'/dtok/00226204.cpp').read().split('// as')[0]
  D('0022644c',s,D0)
  for q in ('int r = 0; X x = stub_00563dcc(t, a1); if (fn_0055b318(&x)) { X y = stub_00563dcc(t, a2); if (fn_0055b318(&y)) r = stub_0056a844(t, a, &x, &y, e, g); } return r;','int r; X x = stub_00563dcc(t, a1); if (fn_0055b318(&x)) { X y = stub_00563dcc(t, a2); r = 0; if (fn_0055b318(&y)) r = stub_0056a844(t, a, &x, &y, e, g); } else r = 0; return r;'):
   D('0056b5c0',R+X+B3+loc('u8','0056a844','void*, void*, X*, X*, void*, void*')+'extern "C" X __attribute__((noinline)) stub_00563dcc(void*, u16) { return X(); }\nextern "C" int fn_0056b5c0(void* t, void* a, u16 a1, u16 a2, void* e, void* g) { '+q+' }\n','.fn_0056b5c0')
  RD='struct RefI2 { int k; char** a; };\nstatic inline char* dat(RefBlock<1>* p) { RefI2* i = (RefI2*)p->e; return *i->a + i->k; }\nstruct Rk : Ref<1> { Rk(RefBlock<1>* q) { p = q; if (p) p->addref(); } };\n'
  D('000f18f4',R+RD+'extern "C" { u32 fn_00bc5000(void*, u32); RefBlock<1>* fn_00be2c84(void*, u32); void fn_00bc5010(void*, u32, void*, u32); }\nextern "C" Rk fn_000f18f4(void* s, u32 n, void* h) { u32 l = fn_00bc5000(s, n); Rk r(fn_00be2c84(h, l)); fn_00bc5010(dat(r.p), l, s, n); return r; }\n','.fn_000f18f4')
  D('00be1670',R+RD+'extern "C" { RefBlock<1>* fn_00be1620(void*, u32); void fn_00bc4b40(void*, void*, u32); void fn_010566e4(void*, u32); }\nextern "C" Rk fn_00be1670(void* a, void* b, u32 n) { Rk r(fn_00be1620(a, n)); char* d = dat(r.p); fn_00bc4b40(d, b, (n + 15) & ~15); fn_010566e4(d, n); return r; }\n','.fn_00be1670')
  D('00be131c',R+RD+'extern "C" { RefBlock<1>* fn_00be12cc(void*, u32); void fn_00bc4b40(void*, void*, u32); void fn_010566d4(void*, u32, int); }\nextern "C" Rk fn_00be131c(void* a, void* b, u32 n) { Rk r(fn_00be12cc(a, n)); char* d = dat(r.p); fn_00bc4b40(d, b, (n + 15) & ~15); fn_010566d4(d, n, 0); return r; }\n','.fn_00be131c')
  s=open(S+'/dtok/00c1b6f4.cpp').read().split('// as')[0]
  D('00c1b834',s.replace('virtual ~D(); };','virtual ~D(); void operator delete(void* p) { fn_000f3500(0, p, 28); } };'),D0)
  D('00c1b834',s.replace('struct D : M','struct Bz { void operator delete(void* p, __SIZE_TYPE__ n) { fn_000f3500(0, p, n); } };\nstruct D : M, Bz').replace('virtual ~D(); };','virtual ~D(); };'),D0)
  for bb in ('struct Em : Rt { virtual ~Em() {} };\n','struct Em : Rt {};\n'):
   D('00c2a19c',R+'extern "C" void fn_01056694(void*);\nstruct Rt { virtual ~Rt() { fn_01056694(this); } };\n'+bb+'struct D : Em { char p[40]; Res a, b, c; virtual ~D(); };\nD::~D() {}\n',D1)
  for nn in ('N* n = (N*)(p + 288); for (int i = 0; i < 40; i++, n++)','N* n = (N*)(p + 288); for (int i = 0; i != 40; i++, n++)'):
   D('00246a48',R+X+NN.replace('h : 45;','h : 45; char w[704];')+'extern "C" { u8 fn_00563c90(void*, X*, u16); void* fn_0054bb50(); }\n'+loc('u8','002468d8','void*, void*, N*, X*, u8, u8')+'extern "C" int fn_00246a48(u8 b) { char* p = g_p; if (p) { '+nn+' { if (n->a) { X x; fn_00563c90(fn_0054bb50(), &x, n->k); stub_002468d8(p, 0, n, &x, b, n->g); } } return 1; } return 0; }\n','.fn_00246a48')
  D('005517a8',R+OO+'extern "C" { u8 fn_0056f4a4(O*, void*, void**); void* fn_005a2954(); void* fn_004695c8(void*, void*, int); void* fn_00034814(void*, int, void*, int); }\nextern int S_n[];\nstruct Q { char p[12]; void* v; };\nextern "C" void* fn_005517a8(void* a) { O o(stub_0054bb50()); Y y; fn_0056f8ec(&y, &o, a); if (fn_0056eed4(&y)) { void* z; if (fn_0056f4a4(&o, a, &z)) { Q* q = (Q*)fn_004695c8(fn_005a2954(), z, 1); if (q) return fn_00034814(q->v, 0, S_n, 0); } } return 0; }\n','.fn_005517a8')
  D('0016f508',R+PF+'extern "C" { P fn_00159954(void*); u8 fn_00be83ec(const P&); }\nstruct N0 { void* v; char p[16]; N0* n; char q[8]; u16 f; };\n'+loc('void','0016d7dc','void*, N0*, const P&')+'struct T { char p[4260]; N0* h; };\nextern "C" void fn_0016f508(T* t) { for (N0* n = t->h; n; n = n->n) { if (n->v) { bool b = fn_00be83ec(fn_00159954(n->v)) && !(n->f & 128); if (b) stub_0016d7dc(t, n, fn_00159954(n->v)); } } }\n','.fn_0016f508')
  D('00126cb0',R+MA+'extern "C" { void fn_00bc2f30(void*, int, u32); void fn_000c005c(void*, void*, int); }\nextern int S_a[], S_b[], S_c[];\nstruct I { ~I() __asm__("fn_0014258c"); int x; };\nstruct O { O() __asm__("fn_000f6964"); char p[72]; I i; };\nstruct Q { int a[10]; Q() { a[0] = 0; a[9] = 0; a[1] = 0; a[2] = 0; a[3] = 0; a[4] = 0; a[5] = 0; a[6] = 0; a[7] = 0; a[8] = 0; } };\nstruct D { M m; void* s; void* s2; char w[20892]; int q[10]; int z; O o; D(); };\nD::D() : m(this) { fn_00bc2f30(this, 0, 43392); int* p = q; p[0] = 0; p[9] = 0; p[1] = 0; p[2] = 0; p[3] = 0; p[4] = 0; p[5] = 0; p[6] = 0; p[7] = 0; p[8] = 0; s2 = S_b; z = 1; s = S_a; fn_000c005c(this, S_c, 33); }\n','._ZN1DC1Ev')
