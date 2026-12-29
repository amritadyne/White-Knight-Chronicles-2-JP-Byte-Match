#include "wkc2.h"
struct Q { u32 a; u16 b, c; u32 d, e; union { u8 t; u32 w; }; }; struct St { int k0; u16 h4, h6; int k8; float f12; int k16; };
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) St* stub_000f9420(void* a0, int a1) { St* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_000faf54(void* a0, Q* a1) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static inline bool fail_(void* s, Q* q) { return stub_000faf54(s, q) == 0; }
struct E { u32 t:1, a:13, b:1, c:17, d:32; char p[112]; int gb() const { return b; } int gt() const { return t; } }; struct R { char p[100]; int k; }; struct K8_ { char p[284]; void* k284; }; struct K108 { char p[8]; K8_* k8; }; struct GA { char p[108]; K108* k108; }; extern "C" GA* g_014a54b8; extern "C" { E* fn_003f49ac(void*); R* fn_003f4c58(void*); }
static inline bool fd(E* e) { for (u16 i = 0; i < 16; i++, e++) if (e->t && !(e->gb() & 1)) return e; return 0; }
extern "C" void fn_00106224(void* s) { if (!stub_000f9420(s, 10)) return; void* t = g_014a54b8->k108->k8->k284; if (fd(fn_003f49ac(t)) != 0) fn_003f4c58(t); else { R* r = fn_003f4c58(t); if (r) r->k = 0; } }