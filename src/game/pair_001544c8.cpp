#include "wkc2.h"
struct S { char p[40]; u8 on; char n[1024]; char q[15]; u64 t; }; extern "C" { int fn_00bc2f10(char*, const char*, u32); int fn_0105af68(void*, void (*)(), S*, int, u32, u64, const char*); void fn_001545c8(); extern const char g_001544c8_0[], g_001544c8_1[]; }
extern "C" {
extern "C" int fn_001544c8(S* s, const char* n) { fn_00bc2f10(s->n, n ? n : g_001544c8_0, 1024); s->n[1023] = 0; s->on = 1; return fn_0105af68(&s->t, fn_001545c8, s, 1000, 16384, 1, g_001544c8_1); }
}
