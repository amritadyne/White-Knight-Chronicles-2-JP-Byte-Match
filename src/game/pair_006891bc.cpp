#include "wkc2.h"
struct W { u32 z; }; extern "C" { u32 fn_00048e64(W*, int, int); void fn_0004dd74(W*, u32, u32, int, u16*, u16*); void fn_0004e6c8(W*, u32, u32, short, short); }
extern "C" {
extern "C" void fn_006891bc(void* s, W* w, u32 v, int x, int y, int c) { if (c) { u16 a, b; fn_0004dd74(w, v, fn_00048e64(w, 149, 0), 1, &a, &b); x -= (int)((float)a * 0.5f); y -= (int)((float)b * 0.5f); } fn_0004e6c8(w, v, fn_00048e64(w, 148, 0), x, y); }
}
