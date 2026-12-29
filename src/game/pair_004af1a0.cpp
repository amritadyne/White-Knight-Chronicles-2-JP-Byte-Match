#include "wkc2.h"
struct W1 { char p[108]; struct T3* k108; char q[16]; struct D8* k128; char q2[20]; struct M152* k152; }; struct T3 { u32 a, b; struct T1* k8; }; extern W1* g_014a54b8;
struct F4 { union { struct { float x, y, z, w; }; float f[4]; }; }; static inline void cp(float* d, const float* s) { d[0] = s[0]; d[1] = s[1]; d[2] = s[2]; d[3] = s[3]; } struct O { u32 a, b; F4 k8; }; extern "C" u32 fn_000331dc(void*, u32, int); struct T1 { char p[40]; void* k40; char q[92]; struct M* k136; }; struct M { char p[28]; void* k28; u32 z; u32 k36; char q[208]; void* k248; u32 z2; u32 k256; }; struct V { union { u32 id; float f[4]; struct { float x, y, z, w; }; }; }; struct E { char p[16]; V v; char q[32]; }; static inline u32 cv(void* h, u32 v, int k) { if (h) return fn_000331dc(h, v, k); return (u32)h; } struct E2 { u32 k0; u32 k4; char p[12]; }; struct S { char p[120]; bool f[4]; };
extern "C" O* fn_00487a48(M*, u32, void*, u32, int);
extern "C" void* fn_004941ac(void*);

extern "C" static E* __attribute__((noinline)) stub_004acd88(S* p0) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_004accf4(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static E2* __attribute__((noinline)) stub_004ac818(S* p0) { E2* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_004ac784(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" int fn_004af1a0(S* s) { s->f[2] = 1; s->f[3] = 1; T1* u = g_014a54b8->k108->k8; M* m = u->k136; E* e = stub_004acd88(s); int n = stub_004accf4(s); V* v = &e->v; for (int i = 0; i != n; i++, v = (V*)((char*)v + 64)) { O* o = fn_00487a48(m, v->id, m->k248, m->k256, 1); if (!o) o = fn_00487a48(m, v->id, m->k28, m->k36, 1); if (o) { v->f[0] = o->k8.f[0]; v->f[1] = o->k8.f[1]; v->f[2] = o->k8.f[2]; v->f[3] = o->k8.f[3]; } else { v->x = 0; v->y = 0; v->z = 0; v->w = 0; } } void* h = fn_004941ac(u->k40); E2* f = stub_004ac818(s); n = stub_004ac784(s); for (int i = 0; i != n; i++, f++) if (h) f->k4 = fn_000331dc(h, f->k4, 1); else f->k4 = 0; return 1; }
