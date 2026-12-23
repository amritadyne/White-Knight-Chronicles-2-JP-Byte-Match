from dt34 import *
if __name__=='__main__':
  X=X0%12
  pre=R+X+'struct N { char p[16]; u64 f : 18, g : 1, h : 45; };\nextern void* g_p;\n'+loc('u8','0023a83c','void*, void*, N**, N**, X*')+loc('u8','002468d8','void*, N*, N*, X*, u8, u8')
  for d in ('N* m = 0; N* n = 0;','N* n = 0; N* m = 0;','N* n; N* m; m = 0; n = 0;','N* m; N* n; m = 0; n = 0;'):
   for b in ('r = stub_0023a83c(p, a, &m, &n, &x) && CALL;','r = stub_0023a83c(p, a, &n, &m, &x) && CALL2;'):
    b=b.replace('CALL2','stub_002468d8(p, n, m, &x, b, @)').replace('CALL','stub_002468d8(p, m, n, &x, b, @)')
    g='m->g' if '&n, &m' in b else 'n->g'
    D('0024722c',pre+'extern "C" int fn_0024722c(void* a, u8 b) { int r = 0; void* p = g_p; if (p) { '+d+' X x; '+b.replace('@',g)+' } return r; }\n','.fn_0024722c')
    D('00247120',pre+'extern "C" int fn_00247120(void* a, u8 b, u8 c) { int r = 0; void* p = g_p; if (p) { '+d+' X x; '+b.replace('@','c')+' } return r; }\n','.fn_00247120')
  for w in ('','char w[4];','char w[8];'):
   D('0056b8cc',R+X0%12+'extern "C" u16 fn_00559934(void*);\n'+loc('int','005648d0','void*')+loc('int','0056b89c','void*, X*, u32')+loc('int','0055ea14','void*, void*')+'struct T { int a; u8 b; };\nstruct Ms { u32 a; u8 b; void* c; u16 d; '+w+' Ms(void* t, u8 k, u16 i) { a = 3; b = k; c = t; d = i; } };\nextern "C" void fn_0056b8cc(T* t) { int n = stub_005648d0(t); for (int i = 0; i != n; i++) { X x; stub_0056b89c(t, &x, i); Ms m(t, t->b, fn_00559934(&x)); stub_0055ea14(t, &m); } }\n','.fn_0056b8cc')
  D('0006d0bc',R+'struct O { O() __asm__("fn_00072690"); ~O() __asm__("fn_00072614"); char p[128]; };\nextern "C" { void fn_00072618(void*); u8 fn_00072698(void*, void*, void*); void fn_00bc31f0(void*, void*); }\nextern "C" int fn_0006d0bc(void* a, void* b, void* c, void* d) { int r = 0; if (a && c) { O o; fn_00072618(&o); r = fn_00072698(&o, c, d); fn_00bc31f0(a, &o); } return r; }\n','.fn_0006d0bc')
  for e in ('(P*)(t->off + (char*)t)','(P*)((u32)t + t->off)','(P*)&((char*)t)[t->off]','(P*)(t->p + t->off)','(P*)((u8*)t + (int)t->off)'):
   D('001c3a4c',R+PF+'struct T { char p[14]; u8 off; };\nextern "C" void fn_001c3a4c(T* t) { if (t->off) { P* p = '+e+'; if (p) { *p = P(); t->off = 0; } } }\n','.fn_001c3a4c')
  E3=R+S3
  D('00be792c',E3+F('01057b68','void','int')+'struct O { int h; ~O() { if (h > 0) fn_01057b68(h); h = 0; } };\nvoid f_(void* t, S3 s, O* o) throw() { o->~O(); fn_0002b8ec(s, t, 0); }\n','._Z2f_Pv2S3P1O')
  D('00be792c',E3+F('01057b68','void','int')+'struct O0 { int h; ~O0() { h = 0; } };\nstruct O : O0 { ~O() { if (h > 0) fn_01057b68(h); } };\nvoid f_(void* t, S3 s, O* o) throw() { o->~O(); fn_0002b8ec(s, t, 0); }\n','._Z2f_Pv2S3P1O')
  for z in ('a = 0; b = 0; c = 0;','c = 0; a = 0; b = 0;'):
   D('00c245b4',E3+F('00bc6db0','void','void*')+'struct O0 { int a, b, c; ~O0() { '+z+' } };\nstruct O : O0 { ~O() { fn_00bc6db0(this); } };\nvoid f_(void* t, S3 s, O* o) throw() { o->~O(); fn_0002b8ec(s, t, 0); }\n','._Z2f_Pv2S3P1O')
  for z in ('a = 0; b = 0;','b = 0; a = 0;'):
   D('00c2cee8',E3+F('006a8444','void','void*')+F('0004b3a4','void','void*')+'struct B0 { char p[380]; int a, b; ~B0() { fn_0004b3a4(this); } };\nstruct O : B0 { void cl() { '+z+' fn_006a8444(this); } ~O() { cl(); } };\nvoid f_(void* t, S3 s, O* o) throw() { o->~O(); fn_0002b8ec(s, t, 0); }\n','._Z2f_Pv2S3P1O')
  for q in ('if (r < 0) { e = r; st = 2; } else { st = 2; @e = 0x8002A109; }','if (r < 0) { st = 2; e = r; } else { st = 2; @e = 0x8002A109; }'):
   D('00be7824',E3+'extern "C" { int fn_01057ae8(int); void fn_01057e68(int); }\nstruct O { int st, h, z, e; ~O() { if (st == 1) { int r = fn_01057ae8(h); '+q.replace('@','')+' } fn_01057e68(h); h = 0; } };\nvoid f_(void* t, S3 s, O* o) throw() { o->~O(); fn_0002b8ec(s, t, 0); }\n','._Z2f_Pv2S3P1O')
   D('00be79f4',E3+'extern "C" { int fn_01057fa8(int); void fn_01057fc8(int); }\nstruct O { int st, k, h; char p[492]; int e; ~O() { if (st == 1) { int r = fn_01057fa8(h); '+q.replace('@','k = 0; ')+' } fn_01057fc8(h); h = 0; } };\nvoid f_(void* t, S3 s, O* o) throw() { o->~O(); fn_0002b8ec(s, t, 0); }\n','._Z2f_Pv2S3P1O')
  D('00563cc0',R+X+loc('u8','0055e980','void*')+loc('u8','00563c90','void*, X*, u16')+F('00556f20','void','void*, int')+F('005c5d6c','void','void*, void*, void*')+'struct Q { char p[12]; u8 b; };\nextern "C" void* fn_00563cc0(void* y, char* t, u16 k, Q* q, int f) { if (f) q->b = stub_0055e980(t); X x; if (stub_00563c90(t, &x, k)) fn_00556f20(&x, 0); fn_005c5d6c(y, t + 136252, q); return y; }\n','.fn_00563cc0')
  for ty in ('int','u16'):
   D('0058d900',R+X+B3+'extern "C" { X fn_00563dcc(void*, u16); int fn_00558688(void*); int fn_00433028(void*, int); }\nstruct H1 { char p[8]; u16 h; };\nstruct M1 { int a, b; void** p; int c; H1* h; char z[5446]; u16 n; };\nstruct A { int a, b; u32 c; };\nextern "C" void fn_0058d900(A* a, M1** m) { M1* q = *m; X x = fn_00563dcc(*q->p, q->h->h); if (fn_0055b318(&x)) { u32 l = a->c; '+ty+' r = fn_00433028(&l, fn_00558688(&x)); (*m)->n = r + (*m)->n; } }\n','.fn_0058d900')
  for ab in ('u8 a, b; P c','bool a; u8 b; P c'):
   for i in ('a(1), b(k), c(x), d(y) {}','a(true), b(k), c(x), d(y) {}'):
    D('001c4f00',R+PF+'struct Bs { Bs() __asm__("fn_0003305c"); virtual ~Bs() __asm__("fn_00032ff0"); char q[8]; };\nstruct D : Bs { '+ab+', d; D(u8, const P&, const P&); virtual ~D(); };\nD::D(u8 k, const P& x, const P& y) : '+i+'\n','._ZN1DC1EhRK1PS2_')
  D('0054d6f8',R+X+'extern "C" { int fn_005648d0(void*); u8 fn_0056b89c(void*, X*, u32); s8 fn_00559430(void*); void fn_005a7170(void*); }\n'+loc('void*','0054bb50','')+'extern "C" void fn_0054d6f8() { void* t = stub_0054bb50(); int n = fn_005648d0(t); for (int i = 0; i != n; i++) { X x; if (fn_0056b89c(t, &x, i) && fn_00559430(&x) == 0) fn_005a7170(&x); } }\n','.fn_0054d6f8')
  MA=F('000bf800','void','void*')+'struct Bs { Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); int x; };\nstruct M : Bs { char p[260]; void* o; M(void* q) { o = q; } virtual ~M() { fn_000bf800(this); } };\nstruct N { N() __asm__("fn_00047d7c"); int x; };\n'
  D('0081bc34',R+MA+'struct GG { char p[16]; void* p16; };\nextern GG g_G;\nstruct D { int z; M m; int k; N n; char q[4044]; int a[14]; char w[56]; u8 f; char w2[212]; u8 g; D(); };\nD::D() : m(this) { '+' '.join(f'a[{(i-4328)//4}] = 0;' for i in (4328,4332))+' f = 0; g = 0; '+' '.join(f'a[{(i-4328)//4}] = 0;' for i in (4344,4348,4352,4356,4360,4364,4368,4372,4376,4380))+' g_G.p16 = this; }\n','._ZN1DC1Ev')
  XR='extern "C" { X fn_00563dcc(void*, u16); u8 fn_005598f0(void*); int fn_00558894(void*); void fn_005577d0(void*, u32, int); void fn_0055e700(void*, void*); }\nextern int S_x[];\nstruct T { int a, b; void* p; u16 h; };\n'
  TL='if (fn_0055b318(&x) && fn_005598f0(&x)) { if (fn_00558894(&x) <= 0) fn_005577d0(&x, 0x4DBD6F9C, 1); fn_0055e700(t->p, S_x); } }\n'
  D('005bcb14',R+X+B3+XR+'static inline X get(T* t) { return fn_00563dcc(t->p, t->h); }\nextern "C" void fn_005bcb14(T* t) { X x = get(t); '+TL,'.fn_005bcb14')
  D('005bcb14',R+X+B3+XR+'struct R0 { char p[8]; };\nstruct W : T { void go(); };\nvoid W::go() { T* t = this; X x = fn_00563dcc(p, h); '+TL,'._ZN1W2goEv')
  D('005bcb14',R+X+B3+XR.replace('X fn_00563dcc(void*, u16)','X fn_00563dcc(u32, u16)').replace('void* p; u16','u32 p; u16').replace('fn_0055e700(void*','fn_0055e700(u32')+'extern "C" void fn_005bcb14(T* t) { X x = fn_00563dcc(t->p, t->h); '+TL,'.fn_005bcb14')
