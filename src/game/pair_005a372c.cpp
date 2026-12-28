#include "wkc2.h"
struct G { u32 z; int i; char b[5][128]; char* cur() { return b[i % 5]; } }; extern "C" { G g_005a372c_0; u32 fn_00bc2f00(const char*); void fn_01059a68(const char*, u32*, char*, u32*); }
extern "C" {
extern "C" char* fn_005a372c(const char* s) { u32 a = fn_00bc2f00(s) + 1; u32 z = 128; char (*b)[128] = g_005a372c_0.b; g_005a372c_0.i %= 5; fn_01059a68(s, &a, b[g_005a372c_0.i], &z); return b[g_005a372c_0.i++]; }
}
