#include "wkc2.h"
#include "wkc2.h"
struct S { char z[8]; void* q; int y; bool on; }; extern "C" { void fn_0036223c(S*, int); void fn_0037e4d8(void*, int); u32 fn_0037a4bc(void*, void*); int fn_0037a3fc(void*, void*); extern u8 g_0152df46, g_0152df48; }
extern "C" int fn_003698f4(S* s, void* p) { if (!s->on) fn_0037a3fc(s->q, p); if ((g_0152df46 || g_0152df48) && s->on) { fn_0037e4d8(s->q, 330); fn_0037a4bc(s->q, p); } fn_0036223c(s, 3102); return 1; }
