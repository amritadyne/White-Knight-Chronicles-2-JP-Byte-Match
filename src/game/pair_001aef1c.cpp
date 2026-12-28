#include "wkc2.h"
extern "C" static void __attribute__((noinline)) stub_001ae668(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
struct S { char p[244]; u32 a; char b[452]; u64 f;  }; extern "C" bool fn_00be83a8(void*);
extern "C" {
extern "C" void fn_001aef1c(S* s) { if ((int)(s->f >> 63)) return; stub_001ae668(s); if (s->a || (u8)fn_00be83a8(s->b)) s->f |= (u64)-1 << 63; }
}
