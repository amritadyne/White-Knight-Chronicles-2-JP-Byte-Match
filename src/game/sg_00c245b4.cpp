// Destroys an object and frees its block (one template of the engine's allocator).
#include "wkc2.h"
struct K { void* a; u32 b, c; };
extern "C" void fn_0002b8ec(K, void*, u32);
extern "C" void fn_00bc6db0(void*);
struct Tb { u32 a, b, c; ~Tb() { a = 0; b = 0; c = 0; } };
struct T : Tb { ~T() { fn_00bc6db0(this); } };
extern "C" void fn_00c245b4(void* q, K k, T* p) throw() { p->~T(); fn_0002b8ec(k, q, 0); }
