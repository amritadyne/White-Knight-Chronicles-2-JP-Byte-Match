// Destroys an object and frees its block (one template of the engine's allocator).
#include "wkc2.h"
struct K { void* a; u32 b, c; };
extern "C" void fn_0002b8ec(K, void*, u32);
extern "C" { int fn_01057ae8(long); int fn_01057e68(long); }
enum E { E0, E1, E2, E3 = 0x7fffffff, E4 = -1 };
struct T { enum E st; int h; u32 z; int err; bool isOpen() const { return st == E1; } void fail(int e) { st = E2; err = (int)e; } void stop() { if (isOpen()) { int r = fn_01057ae8(h); if (r < 0) fail(r); else fail(0x8002a109); } } ~T() { stop(); fn_01057e68(h); h = 0; } };
extern "C" void fn_00be7824(void* q, K k, T* p) throw() { p->~T(); fn_0002b8ec(k, q, 0); }
