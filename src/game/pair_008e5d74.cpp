#include "wkc2.h"
struct S { char p[40]; char* m; char q[80]; u32 k; }; extern "C" { u8 fn_00bc8c60(void*, S*); const char** fn_00bc8100(void*, const char*, int); void fn_008e03dc(void*, const char*); }
extern "C" {
extern "C" int fn_008e5d74(S* s, u32 a, void* b) { int r = 3; if (fn_00bc8c60(b, s)) { s->k = 0; const char** p = fn_00bc8100(s->m + 4288, "gm_text_help_message_00", 1); if (p) { const char* t = *p; fn_008e03dc(s->m, t ? t : ""); } r = 2; } return r; }
}
