from dt27 import *
if __name__=='__main__':
  X='struct X { char p[16]; X() __asm__("fn_00556538"); X(const X&); ~X() __asm__("fn_00556554"); };\n'; LX='extern "C" X __attribute__((noinline)) stub_00563dcc(void*, u16) { return X(); }\n'
  D('00567000',R+X+F('0055b318','u8','void*')+LX+F('00566f34','void','void*, X*, void*')+'extern "C" void fn_00567000(void* t, u16 k, void* u) { X x = stub_00563dcc(t, k); if (fn_0055b318(&x)) fn_00566f34(t, &x, u); }\n','.fn_00567000')
  D('00564740',R+X+F('0055b318','u8','void*')+LX+'struct M { int a; u16 k; char p[16]; u16 z; };\nextern "C" int fn_00564740(void* t, M* m) { int r = 1; if (m->k == 2) { X x = stub_00563dcc(t, m->z); r = fn_0055b318(&x); } return r; }\n','.fn_00564740')
  m='int '+', '.join('z%d'%i for i in range(16))+'; Z() : '+', '.join('z%d(0)'%i for i in range(16))+' {}'
  DP('007ff17c',R+RT+F('00046278','void','void*')+'struct Z { '+m+' };\nstruct D : Rt { char p[32]; int a; int b[19]; Z z; int c, d; char q[16]; u8 e; u8 e2; u16 f; u32 g; D(); virtual ~D(); };\nD::D() { a = 0; fn_00046278(b); @P@ }\n',['f = 0;','g = 0;','e = 0;','c = 0;','d = 0;'])
  DP('007f9a30',R+RT+F('00046278','void','void*')+'struct Z { '+m+' };\nstruct D : Rt { char p[32]; int a; int b[19]; Z z; char q[72]; int c, d; u16 f; char w[14]; u8 e, g, h; D(); virtual ~D(); };\nD::D() { a = 0; fn_00046278(b); @P@ }\n',['f = 0;','g = 0;','e = 0;','c = 0;','d = 0;','h = 0;'],mx=720)
  for c in ('C() : a(0), b(0) {}','C() : b(0), a(0) {}','C() { b = 0; a = 0; }'):
   for d in ('','C(const C& o) : b(o.b), a(o.a) {}','C(const C& o) : a(o.a), b(o.b) {}'):
    for e in ('t->st = 2; t->h = -1;','t->h = -1; t->st = 2;'):
     D('005ee1ac',R+'extern "C" { int fn_00035700(u32); void fn_00035734(u32, u32*, u32*); void fn_0063acb4(u32, void*); void fn_00035ad4(u32); }\nstruct C : RefBase { u32 a, b; '+c+d+' };\nstruct T { char p[4104]; int st; u32 h; char q[160]; u32 w; };\nextern "C" int fn_005ee1ac(T* t) { if (t->st != 1 || fn_00035700(t->h) != 6) return -1; C c; fn_00035734(t->h, &c.a, &c.b); C d(c); fn_0063acb4(t->w, &d); fn_00035ad4(t->h); '+e+' return 0; }\n','.fn_005ee1ac')
  fl=['a','b','c','d','e','f','g','h','i','j','k','l','m']
  QQ=lambda pre,body:R+NW+'struct Bs { Bs() __asm__("fn_004c5ecc"); virtual ~Bs() __asm__("fn_004c65fc"); char p[32]; };\n'+pre+'struct D : Bs { float f; char q[8]; Q* z; D(); virtual ~D(); };\nD::D() : f(1.0f) { z = new Q; '+body+'}\n'
  R3='struct V3 { int a, b, c; V3() : a(0), b(0), c(0) {} };\nstruct R3 { int a, b; R3() : a(0), b(0) {} };\n'
  for q in ('struct Q { int a, b; V3 v; int f[8]; R3 r; int w[8]; Q() : a(0), b(0) { '+' '.join('f[%d] = 0;'%i for i in range(8))+' } };\n',
    'struct Q { int a, b; int v[3]; int f[8]; R3 r; int w[8]; Q() { v[0] = 0; v[1] = 0; v[2] = 0; a = 0; b = 0; '+' '.join('f[%d] = 0;'%i for i in range(8))+' } };\n',
    'struct Q { int a, b; int v[3]; int f[8]; int r[2]; int w[8]; Q() { v[0] = 0; v[1] = 0; v[2] = 0; a = 0; r[1] = 0; b = 0; '+' '.join('f[%d] = 0;'%i for i in range(8))+' r[0] = 0; } };\n',
    'struct Q { R3 a; V3 v; V3 f; V3 g; R3 h; R3 r; int w[8]; };\n','struct Q { int a, b; V3 v; V3 f; V3 g; R3 h; R3 r; int w[8]; Q() { a = 0; b = 0; } };\n'):
   D('004d392c',QQ(R3+q,''),'._ZN1DC1Ev')
  for sg in (('u32 a, void* h, const void* s, u32 n','._Z2mkjPvPKvj'),('int a, void* h, const void* s, int n','._Z2mkiPvPKvi'),('int a, void* h, const void* s, u32 n','._Z2mkiPvPKvj')):
   for ex in ('q->k = a; q->n = n; char* d = (char*)q + q->k; fn_00bc2ee0(d, s, n);','q->k = a; q->n = n; fn_00bc2ee0((char*)q + (u16)a, s, n);','fn_00bc2ee0((char*)q + (q->k = a), s, q->n = n);','q->k = a; fn_00bc2ee0((char*)q + q->k, s, q->n = n);'):
    D('002267a4',R+'extern "C" void* fn_00bc2ee0(void*, const void*, u32);\n'+F('00032cc0','void*','void*, u32')+'struct Q { char p[12]; u16 k; u32 n; };\nQ* mk('+sg[0]+') throw() { Q* q = (Q*)fn_00032cc0(h, a + n); if (q) { '+ex+' } return q; }\n',sg[1])
