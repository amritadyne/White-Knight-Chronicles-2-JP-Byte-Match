#include "wkc2.h"
#include <ppu_intrinsics.h>
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
extern "C" void stub_any();

struct Nd_00ae4078 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual u32 id(); virtual bool grp(); virtual void v8(); virtual u32 kids(); virtual u32 size(); virtual void v11(); virtual void v12(); virtual const char* n1(); virtual const char* n2(); virtual u32 rd(u8*, int); };
extern "C" { int fn_00bcdc80(const char*); int fn_00bcc1d0(const char*, ...); static __attribute__((noinline)) void stub_fn_00ae4024(int n) { __asm__ volatile("" : : "r"(n) : "memory"); stub_any(); } }

void f_00ae4078(Nd_00ae4078* n, u32 d) { stub_fn_00ae4024(d); fn_00bcdc80("--------------------"); stub_fn_00ae4024(d); if (n->grp()) fn_00bcc1d0("group "); else fn_00bcc1d0("block "); fn_00bcc1d0("id = %d\n", n->id());
if (n->kids() != 0) { stub_fn_00ae4024(d); fn_00bcc1d0("child num = %d\n", n->kids()); } u32 k = n->size(); if (k != 0) { stub_fn_00ae4024(d); fn_00bcc1d0("data size = %d\n", k); }
const char* s = n->n1(); if (s) { stub_fn_00ae4024(d); fn_00bcc1d0("id name = %s\n", s); } const char* s2 = n->n2(); if (s2) { stub_fn_00ae4024(d); fn_00bcc1d0("block name = %s\n", s2); }
if (k != 0) { u8 b[8]; u32 m = n->rd(b, 8); stub_fn_00ae4024(d); fn_00bcc1d0("data = "); for (u32 i = 0; i < m; i++) fn_00bcc1d0("%02x:", b[i]); fn_00bcdc80("...."); } }
// as ._Z10f_00ae4078P11Nd_00ae4078j 00ae4078
