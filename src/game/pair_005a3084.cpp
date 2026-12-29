#include "wkc2.h"
struct L { u8 k0; int v[7]; };
extern "C" static struct G1* stub_005a28fc() __attribute__((pure));
extern "C" static struct G1* __attribute__((noinline)) stub_005a28fc() { struct G1* r; __asm__ volatile ("" : "=r"(r) : ); return r; }
extern "C" struct H1* fn_0059a0f4(struct E*);
extern "C" void fn_0042b0a8(G1*, L*, H1*, H1*);
extern "C" int fn_0059a34c(E*);
extern "C" s16 fn_0059a36c(E*, u32);
extern "C" bool fn_005a3084(E* a, E* b) { G1* g = stub_005a28fc(); L l; fn_0042b0a8(g, &l, fn_0059a0f4(a), fn_0059a0f4(b)); if (l.k0) return true; int n = fn_0059a34c(a); for (int i = 0; i != n; i++) { float x = fn_0059a36c(a, i) * l.v[i]; float y = fn_0059a36c(b, i) * l.v[i]; if (y < x) return true; } return false; }
