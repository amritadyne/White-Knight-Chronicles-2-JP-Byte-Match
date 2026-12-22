// Hand-written: a clamped sum passed to a member's setter (20 copies).
#include "wkc2.h"

struct Q_0041499c { char p[264]; void* m; };
struct R_0041499c { char p[8]; Q_0041499c* q; };
struct T_0041499c { char p[108]; R_0041499c* r; };
struct G_0041499c { char p[64]; u32 v; };
extern "C" {

extern T_0041499c* g_0041499c_0;

extern G_0041499c g_0041499c_1;

void fn_003d8e68(void*, u32, short);

static u16 __attribute__((noinline)) stub_0041492c(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

void fn_0041499c(int a, u16 b) {
    u16 x = stub_0041492c(a);
    R_0041499c* r = g_0041499c_0->r;
    if (!r) return;
    Q_0041499c* q = r->q;
    if (!q) return;
    void* m = q->m;
    if (!m) return;
    int s = x + b;
    if (s > 65535) s = 65535;
    fn_003d8e68(m, g_0041499c_1.v, s);
}

}
