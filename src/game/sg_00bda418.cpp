// Destroys an object and frees its block (one template of the engine's allocator).
#include "wkc2.h"
struct K { void* a; u32 b, c; };
extern "C" void fn_0002b8ec(K, void*, u32);
extern "C" void fn_000bf800(void*);
extern void* g_vt[];
struct Zv { void** vt; ~Zv() __asm__("fn_000bf80c"); };
struct Z : Zv { ~Z() { vt = g_vt; fn_000bf800(this); } };
struct M1 { char c[164]; ~M1() __asm__("fn_00032978"); };
struct M2 { char c[116]; ~M2() __asm__("fn_00bd12d0"); };
struct M3 { char c[16]; ~M3() __asm__("fn_00032978"); };
struct T : Z { char p0[4888]; M1 a; M2 b; M3 c; };
extern "C" void fn_00bda418(void* q, K k, T* p) throw() { p->~T(); fn_0002b8ec(k, q, 0); }
