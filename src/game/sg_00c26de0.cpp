// Destroys an object and frees its block (one template of the engine's allocator).
#include "wkc2.h"
struct K { void* a; u32 b, c; };
extern "C" void fn_0002b8ec(K, void*, u32);
extern "C" void fn_000bf800(void*);
extern void* g_vt[];
struct Zv { void** vt; ~Zv() __asm__("fn_000bf80c"); };
struct Z : Zv { ~Z() { vt = g_vt; fn_000bf800(this); } };
struct M1 { u32 a, b, c; ~M1() __asm__("fn_005cd1e8"); };
struct M2 { char c[204]; ~M2() __asm__("fn_000cda8c"); };
struct M3 { char c[96]; ~M3() __asm__("fn_0002e4bc"); };
struct M4 { char c[20]; ~M4() __asm__("fn_005cd17c"); };
struct T : Z { char p0[324]; M1 a[3]; char p1[24]; M2 b; M3 c; M4 d, e; };
extern "C" void fn_00c26de0(void* q, K k, T* p) throw() { p->~T(); fn_0002b8ec(k, q, 0); }
