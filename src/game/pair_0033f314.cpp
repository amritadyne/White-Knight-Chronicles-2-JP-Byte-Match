#include "wkc2.h"
extern int zz_dead, zz_dead2;
struct R { char p[16]; float v[4]; }; struct G { char p[132]; void* o; }; extern "C" { extern G* g_0033f314_0; int fn_0003f9e4(void*); R* fn_00527454(void*, void*); void fn_0003facc(void*, float); }
extern "C" {
extern "C" int fn_0033f314(char* s) { { int k_ = zz_dead; k_++; } { int k_ = zz_dead; k_++; } { int k_ = zz_dead; k_++; } { int k_ = zz_dead; k_++; } { int k_ = zz_dead; k_++; } void* o = g_0033f314_0->o; float d = 0.0f, a = d, b = d, c = d; char* t = s + 8; R* r = fn_00527454(o, (void*)fn_0003f9e4(s)); char* u = t + 8; char* w = u + 8; if (r) { a = r->v[0]; b = r->v[1]; c = r->v[2]; d = r->v[3];} fn_0003facc(t, a); fn_0003facc(u, b); fn_0003facc(w, c); fn_0003facc(w + 8, d); return 1; }
}
