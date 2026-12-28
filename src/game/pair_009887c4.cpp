#include "wkc2.h"
struct K { char p[1336]; u32 id; }; struct H { K* k; }; struct N { u32 z; N* nx; H* h; }; struct S { char p[23056]; N* l; }; struct E { u32 a; char p[32]; u32 id; }; extern "C" static void __attribute__((noinline)) stub_009884d4(S* p0, H* p1, u8 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern "C" {
extern "C" int fn_009887c4(S* s, E* e, u32 f) { if (!e) return 1; if (!e->a) return 0; u32 id = e->id; for (N* n = s->l; n; n = n->nx) { H* h = n->h; if (h && h->k && h->k->id == id) stub_009884d4(s, h, f); } return 1; }
}
