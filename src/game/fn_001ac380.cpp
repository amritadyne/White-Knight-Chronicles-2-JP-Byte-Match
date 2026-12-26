#include "wkc2.h"
#include "wkc2_ref.h"
struct P2 { u32 z; Res a, b; };
extern "C" void fn_000da03c(void*, Res, Res);
extern "C" void stub_any();
extern "C" P2* fn_000737dc(int);
struct Gb { char p[65536 + 721]; u8 b; }; extern "C" Gb g_014cbba0;
extern "C" void fn_001ac380() { P2* o = fn_000737dc(0); Res a(o->a), b(o->b); fn_000da03c(&g_014cbba0, b, a); g_014cbba0.b = 0; }
