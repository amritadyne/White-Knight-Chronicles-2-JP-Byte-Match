#include "wkc2.h"
struct T { char p[164]; u8 a[3]; u8 b[3]; };
extern "C" u32 fn_0088d334(void* s, int a, int b, const T* t) { u32 r = 0x66E696FF; for (int i = 0; i < 3; i++) if (t->a[i] == a) { s8 d = b - t->b[i]; if (d <= 0) r = d ? 0xEF5555FF : 0xDCD7D2FF; break; } return r; }
