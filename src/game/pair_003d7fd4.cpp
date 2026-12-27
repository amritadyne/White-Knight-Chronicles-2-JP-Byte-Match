#include "wkc2.h"

extern "C" { extern u32 g_any; struct G1; extern G1* g_014a54b8; extern u32* g_014fae3c; struct G1 { char p[108]; struct G2* c; }; struct G2 { char p[8]; struct G3* c; }; struct G3 { char p[24]; void* h; }; void* fn_002e4124(u32); bool fn_00320a64(void*); struct E { char p[8]; u16 id; };
E* fn_00455a7c(void*, void*, int);
E* fn_00457444(void*, void*, int);
E* fn_004540b4(void*, void*, int);
E* fn_00456634(void*, void*, int);
E* fn_00454c6c(void*, void*, int);
float __attribute__((noinline)) stub_003d5970(void*, u16) { g_any++; return (float)g_any; }
float __attribute__((noinline)) stub_003d53c0(void*, u16) { g_any++; return (float)g_any; }
float __attribute__((noinline)) stub_003d5e80(void*, u16) { g_any++; return (float)g_any; }
float __attribute__((noinline)) stub_003d5784(void*, u16) { g_any++; return (float)g_any; }
float __attribute__((noinline)) stub_003d5c64(void*, u16) { g_any++; return (float)g_any; }
extern "C" float fn_003d7fd4(void* a, void* b) { void* h = g_014a54b8->c->c->h; if (!fn_00320a64(fn_002e4124(*g_014fae3c))) { { E* e = fn_00455a7c(h, b, 0); if (e) return stub_003d5970(a, e->id); } { E* e = fn_00457444(h, b, 0); if (e) return stub_003d53c0(a, e->id); } { E* e = fn_004540b4(h, b, 0); if (e) return stub_003d5e80(a, e->id); } { E* e = fn_00456634(h, b, 1); if (e) return stub_003d5784(a, e->id); } return 0.0f; } { E* e = fn_00454c6c(h, b, 0); if (e) return stub_003d5c64(a, e->id); } { E* e = fn_00455a7c(h, b, 0); if (e) return stub_003d5970(a, e->id); } { E* e = fn_004540b4(h, b, 0); if (e) return stub_003d5e80(a, e->id); } { E* e = fn_00457444(h, b, 0); if (e) return stub_003d53c0(a, e->id); } { E* e = fn_00456634(h, b, 1); if (e) return stub_003d5784(a, e->id); } return 0.0f; } }
