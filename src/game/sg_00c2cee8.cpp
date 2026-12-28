// Destroys an object and frees its block (one template of the engine's allocator).
#include "wkc2.h"
struct K { void* a; u32 b, c; };
extern "C" void fn_0002b8ec(K, void*, u32);
extern "C" void fn_006a8444(void*);
struct Tb { u32 a[95]; ~Tb() __asm__("fn_0004b3a4"); };
struct T : Tb { union { u32 x; void* x_; }; union { u32 y; void* y_; }; ~T() { x = 0; y = 0; fn_006a8444(this); } };
extern "C" void fn_00c2cee8(void* q, K k, T* p) throw() { p->~T(); fn_0002b8ec(k, q, 0); }
