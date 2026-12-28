#include "wkc2.h"
struct V { vector float v; }; extern "C" { extern void* g_00064188_0; int fn_0003f9e4(char*); void fn_0003facc(char*, float); V fn_0004def4(void*, u32, u32); }
extern "C" {
#include "wkc2_ppu.h"
extern "C" int fn_00064188(char* s) { void* m = g_00064188_0; char* s1 = s + 8; char* s2 = s1 + 8; char* s3 = s2 + 8; char* s4 = s3 + 8; if (m) { int a = fn_0003f9e4(s); int b = fn_0003f9e4(s1); vector float v = fn_0004def4(m, a, b).v; fn_0003facc(s2, vec_extract(v, 0)); fn_0003facc(s3, vec_extract(v, 1)); fn_0003facc(s4, vec_extract(v, 2)); fn_0003facc(s4 + 8, vec_extract(v, 3)); } return 0; }
}
