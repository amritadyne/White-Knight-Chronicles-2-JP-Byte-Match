#include "wkc2.h"
extern "C" void* memcpy(void*, const void*, __SIZE_TYPE__) __asm__("fn_00bc2ee0");
#define fn_00bc2ee0(a, b, c) memcpy((void*)(a), (const void*)(b), (__SIZE_TYPE__)(c))
extern "C"  
extern "C" {
extern "C" static inline void mv(void* d, const void* p, u32 n) { fn_00bc2ee0(d, p, n); } void fn_002342ac(u32* t, int n, int i) { u32* p = &t[i]; u32* q = p + 1; u32* e = &t[n - 1]; u32 v = *p; fn_00bc2ee0(p, q, (n - i - 1) * 4); *e = v; }
}
