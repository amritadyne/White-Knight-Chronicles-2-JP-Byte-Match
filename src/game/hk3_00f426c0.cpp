#include "wkc2.h"
template<class T> struct Ar { T* d; int n; int c; T& operator[](int i) { return d[i]; } int gs() const { return n; } };
struct Sc { int nb; u32 z[3]; char dt[496]; char* be() { return (char*)(this) + 16; } char* en() { return (char*)((u32)this + (nb + 16)); } };
struct Su;
struct Tk { Ar<Sc*> s; Ar<Su*> t; };
struct Su : Tk { int si; int of; };
struct Fe { u32 z[3]; void* gt; u32 y[12]; };
struct Di { char z[5840]; Fe f[1]; };
struct In { Di* d; };
enum CB { CB0, CBL = 255 };
struct En { CB gc() const { return (CB)(int)cm; } u8 cm, ty, nc, sz; u8 r[12]; };
extern "C" int fn_00f2dbe0(void* f);
static inline void sb(u8* a, u8* b) { const u8 t = *a; *a = *b; *b = t; }
static inline void wn(void* p, int n) { u8* c = (u8*)p; u8* d = c + n - 1; for (int i = 0; i < n / 2; i++) sb(c++, d--); }
static inline void w4(void* p) { wn(p, 4); }
static inline void w2(void* p) { u8* c = (u8*)p; const u8 t = c[0]; c[0] = c[1]; c[1] = t; }
typedef __vector float VF; struct V4a { VF q; float& operator()(int i) { return ((float*)&q)[i]; } };
#define sv(p) for (int i = 0; i < 4; i++) w4(&(*(V4a*)(p))(i))
struct Mf { struct P { u8 a, b; u16 id; } c[8]; u8 y, n; u16 w; u32 f; u32 g[2]; u32 v[4]; };
struct Sp { u16 k[4]; u32 f[3]; u32 a, b; };
struct Pq { u8 a, b; u16 id; u32 x; };
struct Gm { u8 na, nb, n, z; typedef Pq P; P c[1]; u16* vt() { return (u16*)((char*)c + n * sizeof(P)); } int nv() const { return na + nb; } int ng() const { return n; } };
struct Gc { u16 v[4]; u8 b[3]; u8 fl; Gm m; };
static inline void wa(u16* v, int k) { for (int i = 0; i < k; i++) { w2(v); v++; } }
static inline void wb(void* p, int k) { u16* v = (u16*)p; for (int i = 0; i < k; i++) { w2(v); v++; } }
static inline void wc(u16* v, int k) { while (k > 0) { w2(v); v++; k--; } }
static inline void sw(u16* v, int k) { for (int j = 0; j < k; j++) { u16& q = v[j]; w2(&q); } }
static inline void sx(int k, u16* v) { for (int j = 0; j < k; j++) { u16& q = v[j]; w2(&q); } }
static inline void sm(Gm* m) { for (int i = 0; i < m->n; i++) { Gm::P* p = m->c + i; w2(&p->id); } const int k = m->nv(); u16* v = m->vt(); for (int j = 0; j < k; j++) { u16& q = v[j]; wn(&q, 2); } }
static inline void wx(void* p) { u8* c = (u8*)p; sb(c, c + 1); }
static inline void wy(void* p) { u8* c = (u8*)p; sb(c + 1, c); }
static inline void wz(void* p) { u8* c = (u8*)p; u8* d = c + 1; sb(c, d); }
static inline void sg(Gc* g) { w2(g->v); w2(g->v + 1); w2(g->v + 2); { u8* d = (u8*)g + 7; u8* c = (u8*)g + 6; const u8 x = *c; *c = *d; *d = x; } sm(&g->m); }
static inline void sm2(Gm* m) { for (int i = 0; i < m->n; i++) w2(&m->c[i].id); int k = m->na + m->nb; u16* v = m->vt(); for (int j = 0; j < k; j++) { u16& q = v[j]; w2(&q); } }
static inline void sg2(Gc* g) { w2(g->v); w2(g->v + 1); w2(g->v + 2); { u8* d = (u8*)g + 7; u8* c = (u8*)g + 6; sb(c, d); } sm2(&g->m); }
struct E2 : En { u32 a, b, c; V4a v; }; struct E5 : En { u32 a, b, c, d, g; u32 f, h; V4a v; }; struct E2f { u32 t; float a, b, c; V4a v; }; struct E5f { u32 t; float a, b, c, d, g; float f, h; V4a v; };
void xg(const In& in, En* e, Tk& tr, char nn, int& sz, char& us) __asm__("xg");
static inline void st(const In& in, Tk& tr, char& us) {
 int ix = -1; Su* u = 0; if (tr.t.gs()) { ix = 0; u = tr.t[0]; }
 char h = 0;
 for (int i = 0; i < tr.s.gs(); i++) { Sc* s = tr.s[i]; char* c = s->be(); char* b = c; char* en = s->en();
  while (c < en) { int z = 0;
   if (u && (u->si != i || u->of < c - b)) { h = 0; u = 0; if (ix + 1 < tr.t.gs()) { ix++; u = tr.t[ix]; } }
   xg(in, (En*)c, *u, 0, z, h); c += z; } }
 us = 1;
}
void xg(const In& in, En* e, Tk& tr, char nn, int& sz, char& us) {
 us = 0; u32 q = (u32)e; char* p; switch (e->gc()) {
 case 2: case 3: case 10: case 11: if (nn) { p = (char*)e + 32; } else { E2f* x = (E2f*)q; w4(&x->a); w4(&x->b); p = (char*)e + 16; } break;
 case 4: case 5: case 6: case 12: case 13: case 14: if (nn) { E5f* x = (E5f*)q; w4(&x->f); sv(&x->v); p = (char*)e + 48; } else { E2f* x = (E2f*)q; w4(&x->a); w4(&x->b); w4(&x->c); sv(&x->v); p = (char*)e + 32; } break;
 case 0: case 1: sz = 16; return;
 default: return; }
 const int ct = fn_00f2dbe0(in.d->f[e->ty].gt); sz = e->sz;
 switch (ct) {
 case 1: { Mf* m = (Mf*)p; for (int i = 0; i < m->n; i++) w2(&m->c[i].id); sv(m->v); w4(&m->f); break; }
 case 2: { Sp* m = (Sp*)p; for (int i = 0; i < 3; i++) { w2(&m->k[i]); w4(&m->f[i]); } w4(&m->a); w4(&m->b); break; }
 case 5: { Gc* g = (Gc*)p; if (g->fl & 0x20) sg(g); else st(in, tr, us); break; }
 case 3: case 4: sg((Gc*)p); break;
 case 6: case 7: case 8: case 9: st(in, tr, us); break;
 }
}

static inline void xi(const In& in, En* e, Tk& tr, char nn, int& sz, char& us) {
 us = 0; u32 q = (u32)e; char* p; switch (e->gc()) {
 case 2: case 3: case 10: case 11: if (nn) { p = (char*)e + 32; } else { E2f* x = (E2f*)q; w4(&x->a); w4(&x->b); p = (char*)e + 16; } break;
 case 4: case 5: case 6: case 12: case 13: case 14: if (nn) { E5f* x = (E5f*)q; w4(&x->f); sv(&x->v); p = (char*)e + 48; } else { E2f* x = (E2f*)q; w4(&x->a); w4(&x->b); w4(&x->c); sv(&x->v); p = (char*)e + 32; } break;
 case 0: case 1: sz = 16; return;
 default: return; }
 const int ct = fn_00f2dbe0(in.d->f[e->ty].gt); sz = e->sz;
 switch (ct) {
 case 1: { Mf* m = (Mf*)p; for (int i = 0; i < m->n; i++) w2(&m->c[i].id); sv(m->v); w4(&m->f); break; }
 case 5: { Gc* g = (Gc*)p; if (g->fl & 0x20) sg2(g); else st(in, tr, us); break; }
 case 6: case 7: case 8: case 9: st(in, tr, us); break;
 case 2: { Sp* m = (Sp*)p; for (int i = 0; i < 3; i++) { w2(&m->k[i]); w4(&m->f[i]); } w4(&m->a); w4(&m->b); break; }
 case 3: case 4: sg2((Gc*)p); break;
 }
}
void tg(const In& in, Tk& tr) __asm__("tg");
void tg(const In& in, Tk& tr) {
 int ix = -1; Su* u = 0; if (tr.t.gs()) { ix = 0; u = tr.t[0]; }
 char h = 0;
 for (int i = 0; i < tr.s.gs(); i++) { Sc* s = tr.s[i]; char* c = s->be(); char* b = c; char* en = s->en();
  while (c < en) { int z = 0;
   if (u && (u->si != i || u->of < c - b)) { h = 0; u = 0; if (ix + 1 < tr.t.gs()) { ix++; u = tr.t[ix]; } }
   xi(in, (En*)c, *u, 0, z, h); c += z; } }
}
static inline void sm3(Gm* m) { for (int i = 0; i < m->n; i++) { Gm::P* p = m->c + i; w2(&p->id); } const int k = m->nv(); u16* v = m->vt(); for (int j = 0; j < k; j++) { u16& q = v[j]; wn(&q, 2); } }
static inline void sg3(Gc* g) { w2(g->v); w2(g->v + 1); w2(g->v + 2); { u8* d = (u8*)g + 7; u8* c = (u8*)g + 6; const u8 x = *c; *c = *d; *d = x; } sm3(&g->m); }
static inline void ini(Tk& tr, int& ix, Su*& u) { ix = -1; u = 0; if (tr.t.gs()) { ix = 0; u = tr.t[0]; } }
static inline void rr(const In& in, Tk& tr, Sc* s, int i, Ar<Su*>& T, int& ix, Su*& u, char& h) { char* c = s->be(); char* b = c; char* en = s->en(); while (c < en) { int z = 0; if (u && (u->si != i || u->of < c - b)) { h = 0; u = 0; if (ix + 1 < T.gs()) { ix++; u = T[ix]; } } xg(in, (En*)c, *u, 0, z, h); c += z; } }
static inline void st3(const In& in, Tk& tr, char& us) { Ar<Su*>& T = tr.t; int ix = -1; Su* u = 0; ini(tr, ix, u); char h = 0; { int i; for (i = 0; i < tr.s.gs(); i++) { Sc* s = tr.s[i]; rr(in, tr, s, i, T, ix, u, h); } } us = 1;
}
static inline void xi3(const In& in, En* e, Tk& tr, char nn, int& sz, char& us) {
 us = 0; u32 q = (u32)e; char* p; switch (e->gc()) {
 case 2: case 3: case 10: case 11: if (nn) { p = (char*)e + 32; } else { E2f* x = (E2f*)q; w4(&x->a); w4(&x->b); p = (char*)e + 16; } break;
 case 4: case 5: case 6: case 12: case 13: case 14: if (nn) { E5f* x = (E5f*)q; w4(&x->f); sv(&x->v); p = (char*)e + 48; } else { E2f* x = (E2f*)q; w4(&x->a); w4(&x->b); w4(&x->c); sv(&x->v); p = (char*)e + 32; } break;
 case 0: case 1: sz = 16; return;
 default: return; }
 const int ct = fn_00f2dbe0(in.d->f[e->ty].gt); sz = e->sz;
 switch (ct) {
 case 1: { Mf* m = (Mf*)p; for (int i = 0; i < m->n; i++) w2(&m->c[i].id); sv(m->v); w4(&m->f); break; }
 case 5: if (((u8*)p)[11] & 0x20) sg3((Gc*)p); else st3(in, tr, us); break;
 case 3: case 4: sg3((Gc*)p); break;
 case 6: case 7: case 8: case 9: st3(in, tr, us); break;
 case 2: { Sp* m = (Sp*)p; for (int i = 0; i < 3; i++) { w2(&m->k[i]); w4(&m->f[i]); } w4(&m->a); w4(&m->b); break; }
 }
}
struct Pf { u8 b[4]; };
struct Mg { int nn() const { return ns * 2; } int gn() const { return cp.gs() / st; } u8 z0[40]; u8 ns; u8 z1; u8 st; u8 z2[37]; Ar<char> cp; u8 z3[24]; En e; u8 z4[128 - sizeof(En)]; Tk tr; int zz[2]; };
void mg(const In& in, Mg* m) __asm__("mg");
void mg(const In& in, Mg* m) {
 { int z; char h; xi3(in, &m->e, m->tr, 1, z, h); } *(int*)((char*)m + 268) = 259; Ar<char>* A_ = &m->cp; const int st = m->st; const int n = A_->gs() / st;
 for (int i = 0; i < n; i++) { char* c = A_->d + i * st; w4(c + 16); w4(c); w4(c + 4); w4(c + 8); for (int j = 0; j < m->ns * 2; j++) { sb((u8*)((u32*)(c + 20) + j), (u8*)((u32*)(c + 20) + j) + 3); sb(&((Pf*)(c + 20))[j].b[1], &((Pf*)(c + 20))[j].b[2]); } }
}
// as .tg 00f431c0
// as .xg 00f426c0
// as .mg 00f43d50
