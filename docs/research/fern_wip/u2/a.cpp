#include "wkc2.h"
extern "C" {
void fn_01056944(void*, const char*, void*);
int fn_00a95f74(const char*);
int fn_00a965e8(const char* fmt, ...) {
    u32 buf[66] __attribute__((aligned(8)));
    __builtin_va_list ap;
    __builtin_va_start(ap, fmt);
    fn_01056944(buf, fmt, ap);
    return fn_00a95f74((const char*)buf);
}
int fn_00aa1e24(int, const char*, int);
int fn_00aa1f14(int id, const char* fmt, int n, ...) {
    u32 buf[256] __attribute__((aligned(8)));
    __builtin_va_list ap;
    __builtin_va_start(ap, n);
    fn_01056944(buf, fmt, ap);
    return fn_00aa1e24(id, (const char*)buf, n);
}
int fn_00a7f074(int, void*, const char*);
int fn_00a7f120(int id, void* p, const char* fmt, ...) {
    u32 buf[256] __attribute__((aligned(8)));
    __builtin_va_list ap;
    __builtin_va_start(ap, fmt);
    fn_01056944(buf, fmt, ap);
    return fn_00a7f074(id, p, (const char*)buf);
}
struct Sz { u32 off; u32 z[3]; u32 size; };
u32 fn_00a3be08(Sz*, u32*);
u32 fn_00a3bf30(Sz* a, u32* out) {
    u32 v;
    if (a && out) {
        v = 0;
        u32 r = fn_00a3be08(a, &v);
        if (r == 0) {
            if (v == 0) return 200;
            *out = a->size + a->off;
        }
        return r;
    }
    return 2;
}
struct Vt { void* f[40]; };
extern Vt* g_0153165c_;
struct Pr { u32 a, b; };
void* fn_00a3ce74(Pr a, Pr b) { return ((void* (*)())g_0153165c_->f[22])(); }
struct Rg { u32 p, n; };
void fn_00a6e14c(void*, Rg*);
void fn_00a4163c(void*, void*);
void fn_00a6e1b4(void* o, u32* q) {
    Rg r;
    u32 p = *q;
    r.p = p; r.n = 28;
    fn_00a6e14c(o, &r);
    fn_00a4163c(o, (void*)(p + 28));
    fn_00a4163c(o, (void*)(p + 32));
    fn_00a4163c(o, (void*)(p + 36));
}
void* fn_00bc8580(void*, const void*, u32);
struct Ls { char* d; u32 n; };
struct Cm { u32 z[4]; Ls a, b; };
void fn_00b64a38(Cm* c) {
    Ls& s = c->b; Ls& t = c->a;
    u32 n = s.n;
    if (n == t.n) fn_00bc8580(s.d, t.d, n * 48);
}
}
