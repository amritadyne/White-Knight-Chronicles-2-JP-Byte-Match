#include "wkc2.h"
struct PI { void* p; operator u32() const { return (u32)p; } void operator=(u32 x) { p = (void*)x; } };
struct R { PI a; }; struct Li { u32 z; R* r; float f; }; struct F1 { u32 z; float f; }; struct S { char p[2672]; char m[1532]; Li* a; F1* b; F1* c; }; extern "C" { extern const char g_0028a624_0[]; void fn_002a6cec(void*, S*); } extern "C" static void __attribute__((noinline)) stub_00285f04(Li* p0, const char* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_0028a43c(Li* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_0028a624(S* s, R* r, float f) { if (!r || !r->a) return; Li* l = s->a; if (l->r != r) return; stub_00285f04(l, g_0028a624_0); fn_002a6cec(s->m, s); l = s->a; s->c->f = f; l->r = r; s->b->f = f; s->c->f = f; l->f = f; stub_0028a43c(l); }
}
