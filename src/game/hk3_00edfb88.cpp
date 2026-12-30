#include "wkc2.h"
struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; }
struct E3 { const char* n; u32 t; u32 w; }; static inline void tm(const char* n) { MSt* s = tms; if (s->m_48 > s->m_16) { E3* e = (E3*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } }
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct Qu { union { u64 a; u32 h; }; u64 b; };
struct Rw { u32 z[4]; Qu q; char pr; u8 y[47]; };
struct Di { u8 z[6944]; Rw r[8]; };
typedef vector float V4;
struct Ou { u8* c; u32 z[3]; void* mg; u32 z0[3]; V4 bv[0]; u8 b[3104]; float t; u32 z1[11]; struct Cs { float a, b; Cs() : a(0), b(0) {} } cs; u32 z2[10]; int n; bool em() const { return c == b; } void rs() { c = b; t = 3.40282e+38f; n = 0; } Ou(void* m) { mg = m; } };
struct PV { const Rw* p; void operator=(const Rw* q) { p = q; } const Rw* operator->() const { return p; } };
struct In { Di* d; u32 z[19]; Qu q; u32 y[28]; PV f; };
struct Mg { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void pr(const void* a, const void* b, const In& i, Ou& o); };
struct Bo { u8 z[16]; s8 of; void* ow() const { return (char*)this + of; } };
struct En { u32 z[2]; Mg* m; s8 ty; const Bo* a; const Bo* b; };
struct Mm { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20(); virtual void v21(); virtual void v22(); virtual void v23(); virtual void v24(); virtual void v25(); virtual hkBool ok(int n); int st; };
extern Mm* g_01557290;
struct Tm { void dc(void* p, int n, int k) __asm__("fn_00c8f930"); };
extern __thread Tm* tls_m __asm__("hkThreadMemory__s_threadMemoryInstance");
extern "C" void fn_00c86620(void* a, int s);
template<class T> struct Aa { T* d; int n; int c; Aa() { d = 0; n = 0; c = 0x80000000; } ~Aa() { if (c >= 0) tls_m->dc(d, (c & 0x3fffffff) * sizeof(T), 24); } int gs() const { return n; } T& operator[](int i) { return d[i]; } T& xo() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); return d[n++]; } void pb(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } };
struct Il;
struct Cb { u8 z[148]; };
struct Ey { u8 z0[16]; Cb cb; u8 z2[36]; Il* il; u8 z3[28]; u8 ty; bool f0() const { return ty == 5; } hkBool f1() const { return ty == 5; } int f2() const { return ty == 5; } u8 z4[99]; float im; void rr() __asm__("fn_00c922e8"); };
struct O2 : Ou { O2(Il* m) : Ou(m) {} }; struct I2 : In { }; struct E2 : En { };
struct Cx { E2* e; const Bo* c; };
extern "C" Aa<Cx>& fn_00e85e58(Cb& c);
struct Pe { int k; Ey* v; };
typedef u32 It;
struct Mb { const Pe& at(int i) const { return *(const Pe*)((u32)e + i * 8); } const Pe* ap(int i) const { return e + i; } int ek(int i) const { return e[i].k; } Pe* e; int n; int h; int fi() const { int i = 0; for (; i <= h; i++) if (*(const int*)&((const u64*)e)[i] != -1) break; return (int)i; }int nx(int j) const { int i; for (i = j + 1; i <= h; i++) { if (*(const int*)&((const u64*)e)[i] != -1) break; } return i; }void cl() __asm__("fn_00cb8300"); bool iv(int i) const { return i <= h; } Ey* gv(int i) const { return e[i].v; } }; struct M2 : Mb { bool iv(It i) const { return Mb::iv((int)i); } Ey* gv(It i) const { return Mb::gv((int)i); } It fi() const { return (It)Mb::fi(); } It nx(It i) const { return (It)Mb::nx((int)i); } };
struct Pm { void iq(void* k) { in(k, 0); } u32 z[3]; Pm() __asm__("fn_00cb8350"); ~Pm() __asm__("fn_00cb8e40");int hk(void* k, int d) const __asm__("fn_00cb88d8"); bool in(void* k, int v) __asm__("fn_00cb92e4"); };
struct Pr { E2* e; Il* il; };
struct Wd { u8 z[124]; Di* d; u32 z1[2]; int p1, p2, lk; u32 z3; u8 bz; u8 z4[7]; int fl; void u1() __asm__("fn_00e05e24"); void u2() __asm__("fn_00e05df0"); void lo() { lk++; } void ul() { if (--lk == 0 && !bz) { if (p1) u1(); if (fl == 1 && p2) u2(); } } };
extern "C" void fn_00e842a8(const En& e, In& i, Ou& o, Mg* m);
struct Si { u32 z[3]; Wd* w; void go(In& i, M2& m) __asm__("xg"); };
static inline bool pp(En& e, In& i, Ou& o) { fn_00e842a8(e, i, o, e.m); { Mm* m = g_01557290; if (!m->ok(0)) { m->st = 1; return false; } if (m->st == 1) return false; } if (!o.em()) e.m->pr(e.a, e.b, i, o); return true; }
static inline void pq(En& e, In& i, Ou& o) { fn_00e842a8(e, i, o, e.m); }
static inline void pr8(En& e, In& i, Ou& o) { if (!o.em()) e.m->pr(e.a, e.b, i, o); }
void Si::go(In& i, M2& m) { tm("TtRecollide PSI"); w->lo(); Pm p; Aa<Pr> ar;
 for (It k = m.fi(); m.iv(k); k = m.nx(k)) { Ey* y = m.gv(k); Aa<Cx>& cs = fn_00e85e58(y->cb); const int n = cs.gs();
  for (int j = 0; j < n; j++) { E2* e = cs[j].e; if (p.hk(e, 0)) continue; const Rw& r = w->d->r[e->ty]; const u32 qa = r.q.h; const char qb = r.pr; const float im = y->im; if (qa && !(qb && im == 0.0f)) continue;
   Il* il = y->il; if (y->f0()) { const u32 z8 = (u32)y; Ey* z = (Ey*)(z8 ^ (u32)e->a->ow() ^ (u32)e->b->ow()); il = z->il; }
   p.in(e, 0); Pr& q = ar.xo(); q.e = e; q.il = il; }
  y->rr(); }
 m.cl();
 for (int k = 0; k < ar.gs(); k++) { Pr& q = ar[k]; E2& e = *q.e; O2 o(q.il); o.rs(); i.f = &i.d->r[e.ty]; i.q = i.f->q; pq(e, i, o); { Mm* m = g_01557290; if (!m->ok(0)) { m->st = 1; return; } if (m->st == 1) return; } if (!o.em()) e.m->pr(e.a, e.b, i, o); }
 w->ul(); tm("Et"); }
// as .xg 00edfb88
