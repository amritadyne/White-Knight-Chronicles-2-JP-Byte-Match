#include "wkc2.h"
struct S { char p[108]; void* m; u8* b; }; extern "C" { void fn_00bc87a0(u8*, void*); u8* fn_00bccc50(void*, int, int); }
extern "C" {
extern "C" void fn_009688f4(S* s, void* a) { if (!s->m) return; if (!s->b) s->b = fn_00bccc50(s->m, 32, 1); u8* b = s->b; b[0] = 0; b[1] = 0; b[2] = 0; b[3] = 0; b[4] = 0; b[5] = 0; b[6] = 0; b[7] = 0; b[8] = 0; b[9] = 0; b[10] = 0; b[11] = 0; b[12] = 0; b[13] = 0; b[14] = 0; b[15] = 0; b[16] = 0; b[17] = 0; b[18] = 0; b[19] = 0; b[20] = 0; b[21] = 0; b[22] = 0; b[23] = 0; b[24] = 0; b[25] = 0; b[26] = 0; b[27] = 0; b[28] = 0; b[29] = 0; b[30] = 0; b[31] = 0; fn_00bc87a0(s->b, a); }
}
