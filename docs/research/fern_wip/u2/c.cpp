#include "wkc2.h"
extern "C" {
#define ST2(r,n,a,b) static r __attribute__((noinline)) n(a p0, b p1) { r x; __asm__ volatile ("" : "=r"(x) : "r"(p0), "r"(p1) : "memory"); return x; }
#define SV2(n,a,b) static void __attribute__((noinline)) n(a p0, b p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1) : "memory"); }
int fn_00a95398(int, int, int);
void fn_00aa5d44(u32, const char*, int, const char*, int, int);
static int __attribute__((noinline)) stub_00aa150c(int p0, int p1, int p2, int p3, int p4, int p5) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); return r; }
extern u32 g_0141b690_[1], g_0143156c_[1];
int fn_00aa2204(int a, int b, int c) {
    if (fn_00a95398(a, b, 0) != 0) return stub_00aa150c(0, a, b, 0, c, 0);
    if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 1109, "unknown wave (%d,%d)\n", a, b);
    return -2;
}
int fn_00bc97a0(const char*, const char*);
struct E20 { const char* n; u32 z[4]; };
int fn_00a7bb04(E20* e, int n, const char* s) {
    for (int i = 0; i < n; i++) if (fn_00bc97a0(e[i].n, s) == 0) return i;
    return -1;
}
struct Tb { u32 z[13]; const char** d; int n; };
extern Tb g_01534ab0_;
int fn_00a7ba50(const char* s) {
    if (g_01534ab0_.n > 0) {
        int n = g_01534ab0_.n; const char** d = g_01534ab0_.d; int i = 0;
        while (fn_00bc97a0(*d++, s) != 0) { if (n == i + 1) return -1; i = i + 1; }
        return i;
    }
    return -1;
}
struct Hk { u32 z[11]; int (*f)(int, int, int, int, int, int, int, int, int); };
extern Hk g_0135441c_;
int fn_00a567a4(int a, int b) { return g_0135441c_.f(b, 4, 44, 16, a, 0, 0, 0, 0); }
int fn_00a54988(int a, int b) { return g_0135441c_.f(b, 1, 73, 24, a, 0, 0, a, 0); }
void fn_00a9dd18(int);
void fn_00a8a228(s64 k) { int v; if (k == 321) v = 1; else if (k == 322) v = 0; else return; fn_00a9dd18(v); }
struct Rg { char* p; u32 n; };
SV2(stub_00a7338c, int, Rg*)
void fn_00a4163c(int, char*); void fn_00a4189c(int, char*); void fn_00a41278(int, char*, int); void fn_00a413ac(int, int);
void fn_00a73e54(int o, char** q) {
    char* p = *q; Rg r = { p, 172 };
    stub_00a7338c(o, &r);
    fn_00a41278(o, (p + 172), 256);
    fn_00a4163c(o, (p + 428));
    fn_00a41278(o, (p + 432), 21);
    fn_00a4189c(o, (p + 453));
    fn_00a413ac(o, 2);
}
void fn_00a75ffc(int o, char** q) {
    char* p = *q; Rg r = { p, 172 };
    stub_00a7338c(o, &r);
    fn_00a4163c(o, (p + 172));
    fn_00a41278(o, (p + 176), 21);
    fn_00a4189c(o, (p + 197));
    fn_00a413ac(o, 2);
}
struct Py { char z[164]; int m_164; s64 m_168; };
ST2(Py*, stub_00a841f8, int, const char*)
s64 fn_00a84348(int id) { Py* p = stub_00a841f8(id, "GetPlayCurPos"); if (p) return p->m_164 + p->m_168; return -1; }
void fn_00ab515c(char* d, const char* s, int n) { while (*s && n > 1) { *d++ = *s++; n--; } *d = 0; }
void fn_00aa483c(char* d, const char* s, int n) { while (*s && n > 1) { *d++ = *s++; n--; } *d = 0; }
u32 fn_00a4a400_(void*, void*) __asm__(".fn_00a4a400");
static u32 __attribute__((noinline)) stub_00a4a400(void* a) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(a)); return r; }
static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); }
struct Ob { char z[140]; u32 (*m_140)(void*, void*); char y[28]; u32 (*m_172)(void*, void*); };
Ob* fn_00a4957c(void*);
u32 fn_00a4c090(u32 a, void* b) {
    u32 r = stub_00a4a400((void*)a);
    if (r != 0) return r;
    u32 q = 2;
    Ob* o = fn_00a4957c((void*)a);
    if (o) { q = 3; if (o->m_140) q = o->m_140((void*)a, b); }
    stub_00a4a448();
    return q;
}
u32 fn_00a4ae24(u32 a, void* b) {
    u32 r = stub_00a4a400((void*)a);
    if (r != 0) return r;
    u32 q = 2;
    Ob* o = fn_00a4957c((void*)a);
    if (o) q = o->m_172(o, b);
    stub_00a4a448();
    return q;
}
struct E8 { u32 z[2]; u32 v; }; struct Wv { char z[40]; E8* m_40; E8* m_44; int m_48; };
ST2(Wv*, stub_00a93b0c, int, const char*)
static inline u32 bsw(u32 v) { return (v << 24) | ((v << 8) & 0xff0000) | (v >> 24) | ((v >> 8) & 0xff00); }
int fn_00a942e4(int id, int i) { Wv* w = stub_00a93b0c(id, "GetWaveSurroundCount"); int r = 0; if (w && w->m_44 && i >= 0 && i <= w->m_48 - 1) { r = bsw(((E8*)((u32)w->m_44 + i * 8))->v); } return r; }
int fn_00a93f0c(int id, int i) { Wv* w = stub_00a93b0c(id, "GetWaveMarkerCount"); int r = 0; if (w && w->m_40 && i >= 0 && i <= w->m_48 - 1) { r = bsw(((E8*)((u32)w->m_40 + i * 8))->v); } return r; }
struct Vs { u32 z[4]; u32 m_16; u32 y[5]; u32 n, m_44; };
u32 fn_00b63984(Vs* t, u32 k) { const u32 n = t->n; const u32* p = (const u32*)((u32)t + t->m_44 + t->m_16); u32 i; for (i = 0; i < n; i++) if (p[i] == k) return i; return 0; }
void* fn_00bc80a0(void*, int, u32);
struct Zx { u32 z[11]; u32 m_44; u32 y[3]; u32 m_60; u64 m_64; u32 m_72, m_76, x[2]; };
void fn_00b329e8(Zx* t) { fn_00bc80a0(t, 255, 88); t->m_60 = 0; t->m_64 = 0; t->m_44 = 0x80000000; t->m_76 = 0; }
struct Ct { u32 z; char* d; int n; };
extern Ct g_0153abd0_; extern u32 g_0141c3d0_[1], g_014324a8_[1], g_014324b0_[1];
void fn_00ab5c10(u32, const char*, int, const char*, u32, const char*, int);
void* fn_00aa97c4(int id, const char* s) {
    void* r = 0;
    if (id >= 0 && id <= g_0153abd0_.n - 1) r = g_0153abd0_.d + id * 16;
    else if (s && (g_0141c3d0_[0] & 1)) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/filectxt.c", 165, "'%s%s' unknown context ID (%d)\n", g_014324b0_[0], s, id);
    return r;
}
}
