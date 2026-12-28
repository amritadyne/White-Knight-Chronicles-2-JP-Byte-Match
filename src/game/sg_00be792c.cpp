// Destroys an object and frees its block (one template of the engine's allocator).
#include "wkc2.h"
struct K { u32 a, b, c; };
extern "C" void fn_0002b8ec(K, void*, u32);
extern "C" long fn_01057b68(long);
struct T { int h; bool isOpen() const { return h > 0; } ~T() { if (isOpen()) { fn_01057b68(h); h = 0; } } };
extern "C" void fn_00be792c(void* q, K k, T* p) throw() { p->T::~T(); fn_0002b8ec(k, q, 0); }
