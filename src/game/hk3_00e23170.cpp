#include "wkc2.h"
struct hkBool { char v; hkBool(bool b) : v(b) {} hkBool(const hkBool& o) : v(o.v) {} operator bool() const { return v != 0; } };
struct Qu { u64 a, b; };
struct Di { u8 z[6960]; u8 pp[0]; struct Rw { Qu q; u8 y[64]; } r[1]; u8 q[1]; const Qu& gr(int k) const { return *(const Qu*)((const char*)r + k * 80 - 16); } };
struct Ou { u8* c; u32 z[7]; u8 b[3104]; float t; u32 z1[23]; int n; bool em() const { return c == b; } void rs() { t = 3.40282e+38f; n = 0; c = b; } };
struct Dh { Di* p; Di* operator->() const { return p; } operator Di*() const { return p; } }; struct In { Dh d; u32 z[19]; Qu q; u32 y[28]; const void* f; Di* gd() const { return d; } void st(const void* p) { f = p; } void sq(const Qu& p) { q = p; } void s1() { f = &d->r[0].y[48]; } void s2(int t) { q = d->r[t].q; } void sf(int t) { f = &d->r[0].y[48]; q = d->r[t].q; } };
struct En;
struct Mg { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void pr(const void* a, const void* b, const In& i, Ou& o); };
struct En { u32 z[2]; Mg* m; s8 ty; const void* a; const void* b; };
struct Mm { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20(); virtual void v21(); virtual void v22(); virtual void v23(); virtual void v24(); virtual void v25(); virtual hkBool ok(int n); int st; bool c2() { if (!ok(0)) st = 1; return st == 1; } void ck() { if (!ok(0)) st = 1; } };
extern Mm* g_01557290;
struct O2 : Ou { }; struct I2 : In { }; struct E2 : En { };
extern "C" void fn_00e842a8(const En& e, In& i, Ou& o, Mg* m);
extern "C" void xg(void* me, En& e, In& i, O2& o);
static inline void pp(En& e, In& i, Ou& o) { o.rs(); i.f = i.d->r[0].y + 48; i.q = i.d->r[e.ty].q; fn_00e842a8(e, i, o, e.m); if (!g_01557290->ok(0)) g_01557290->st = 1; if (g_01557290->st == 1) return; if (!o.em()) e.m->pr(e.a, e.b, i, o); }
void xg(void* me, En& e, In& i, O2& o) { pp(e, i, o); }
// as .xg 00e23170
