#include "wkc2.h"
extern "C" { void fn_00c86d2c(void*, const void*, int); }
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkThreadMemory { void* ac(int n, int c) __asm__("fn_00c8f588"); };
extern __thread hkThreadMemory* TM;
struct Ro { u16 ms; u16 rc; void rr() const __asm__("fn_00c922e8"); };
struct Vb { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual int ty() const; virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual struct Cd* cl() const; };
struct Cd : Vb { u16 ms, rc; u32 ud; void* operator new(__SIZE_TYPE__ n) { Cd* c = (Cd*)TM->ac(n, 44); c->ms = n; return c; } void rr() const __asm__("fn_00c922e8"); };
struct A0 : Cd { struct At { char d[56]; } __attribute__((aligned(16))) at;  A0() __asm__("fn_00e565f4"); };
struct A1 : Cd { struct At { char d[156]; } __attribute__((aligned(16))) at;  A1() __asm__("fn_00e56840"); };
struct A2 : Cd { struct At { char d[204]; } __attribute__((aligned(16))) at;  A2() __asm__("fn_00e573c0"); };
struct A6 : Cd { struct At { char d[192]; } __attribute__((aligned(16))) at;  A6() __asm__("fn_00e5aee8"); };
struct A7 : Cd { struct At { char d[304]; } __attribute__((aligned(16))) at;  A7() __asm__("fn_00ded964"); };
struct A8 : Cd { struct At { char d[56]; } __attribute__((aligned(16))) at;  A8() __asm__("fn_00e5bbec"); };
struct A9 : Cd { struct At { char d[292]; } __attribute__((aligned(16))) at; char z[32]; A9() __asm__("fn_00e5ca98"); };
struct A14 : Cd { struct At { char d[148]; } __attribute__((aligned(16))) at;  A14() __asm__("fn_00e5aa78"); };
struct A15 : Cd { struct At { char d[112]; } __attribute__((aligned(16))) at;  A15() __asm__("fn_00e66230"); };
struct A18 : Cd { struct At { char d[132]; } __attribute__((aligned(16))) at;  A18() __asm__("fn_00e5ef84"); };
struct A19 : Cd { struct At { char d[172]; } __attribute__((aligned(16))) at;  A19() __asm__("fn_00e60fb4"); };
struct Pp : Cd { char at[12]; Cd* pa; char z[148]; Pp() __asm__("fn_00e5a194"); void sp(Cd* p) __asm__("fn_00e5950c"); };
struct hkB { char v; hkB() {} hkB(const hkB& o) { v = o.v; } hkB& operator=(const hkB& o) { v = o.v; return *this; } };
struct Br : Cd { char z[12]; Cd* c; char y[4]; int m32; char b36, b37; Br(Cd* c) __asm__("fn_00e5d038"); };
struct Ml : Cd { char z[12]; Cd* c; float f; Ml(Cd* c) __asm__("fn_00e657f8"); Cd* gw() __asm__("fn_00e655e4"); };
Cd* xg(Cd* d) __asm__("xg");
Cd* xg(Cd* d) { switch (d->ty()) {
case 0: { A0* n = new A0; fn_00c86d2c(&n->at, &((A0*)d)->at, 56); return n; }
case 1: { A1* n = new A1; fn_00c86d2c(&n->at, &((A1*)d)->at, 156); return n; }
case 2: { A2* n = new A2; fn_00c86d2c(&n->at, &((A2*)d)->at, 204); return n; }
case 3: { Pp* n = new Pp; fn_00c86d2c(n->at, ((Pp*)d)->at, 12); Cd* p = ((Pp*)d)->pa; Cd* q = p->cl(); n->sp(p); q->rr(); return n; }
case 6: { A6* n = new A6; fn_00c86d2c(&n->at, &((A6*)d)->at, 192); return n; }
case 7: { A7* n = new A7; fn_00c86d2c(&n->at, &((A7*)d)->at, 304); return n; }
case 8: { A8* n = new A8; fn_00c86d2c(&n->at, &((A8*)d)->at, 56); return n; }
case 9: { A9* n = new A9; fn_00c86d2c(&n->at, &((A9*)d)->at, 292); return n; }
case 12: { Br* b = (Br*)d; Cd* c = xg(b->c); if (!c) return 0; Br* n = new Br(c); c->rr(); n->b36 = b->b36; n->b37 = b->b37; n->m32 = 0; n->ud = b->ud; return n; }
case 13: { Ml* b = (Ml*)d; Cd* c = xg(b->gw()); if (!c) return 0; Ml* n = new Ml(c); c->rr(); n->ud = b->ud; n->f = b->f; return n; }
case 14: { A14* n = new A14; fn_00c86d2c(&n->at, &((A14*)d)->at, 148); return n; }
case 15: { A15* n = new A15; fn_00c86d2c(&n->at, &((A15*)d)->at, 112); return n; }
case 18: { A18* n = new A18; fn_00c86d2c(&n->at, &((A18*)d)->at, 132); return n; }
case 19: { A19* n = new A19; fn_00c86d2c(&n->at, &((A19*)d)->at, 172); return n; }
} return 0; }
// as .xg 00df1118
