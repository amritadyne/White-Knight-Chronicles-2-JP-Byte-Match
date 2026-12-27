#include "wkc2.h"
struct V { int t; V(const V& o); };
extern "C" { extern int g_any;
static int __attribute__((noinline)) stub_0003ac68(const V& s, const V& o) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s), "r"(&o)); return r; }
static s8 __attribute__((noinline)) stub_00039b00(const V& s) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s)); return r; }
static int __attribute__((noinline)) stub_00039fe8(V& s, int v) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s), "r"(v)); return r; }
static u8 __attribute__((noinline)) stub_00039ba4(const V& s) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s)); return r; }
static int __attribute__((noinline)) stub_0003a040(V& s, int v) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s), "r"(v)); return r; }
static s16 __attribute__((noinline)) stub_00039c38(const V& s) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s)); return r; }
static int __attribute__((noinline)) stub_0003a08c(V& s, int v) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s), "r"(v)); return r; }
static u16 __attribute__((noinline)) stub_00039ce0(const V& s) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s)); return r; }
static int __attribute__((noinline)) stub_0003a0e0(V& s, int v) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s), "r"(v)); return r; }
static s32 __attribute__((noinline)) stub_00039d80(const V& s) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s)); return r; }
static int __attribute__((noinline)) stub_0003a104(V& s, int v) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s), "r"(v)); return r; }
static u32 __attribute__((noinline)) stub_00039e24(const V& s) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s)); return r; }
static int __attribute__((noinline)) stub_0003a14c(V& s, u32 v) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s), "r"(v)); return r; }
static float __attribute__((noinline)) stub_00039ec4(const V& s) { float r; __asm__ volatile ("" : "=f"(r) : "r"(&s)); return r; }
static int __attribute__((noinline)) stub_0003a198(V& s, float v) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s), "f"(v)); return r; }
static int __attribute__((noinline)) stub_0003a15c(V& s, int v) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s), "r"(v)); return r; }
static int __attribute__((noinline)) stub_0003ab1c_(const V& s) { int r; __asm__ volatile ("" : "=r"(r) : "r"(&s)); return r; }
}
extern "C" V* fn_0003cdc4(V& a, const V& b) { switch ((u8)stub_0003ac68(a, b)) { case 0: stub_0003a104(a, stub_00039b00(a) == stub_00039b00(b)); break; case 1: stub_0003a104(a, stub_00039ba4(a) == stub_00039ba4(b)); break; case 2: stub_0003a104(a, stub_00039c38(a) == stub_00039c38(b)); break; case 3: stub_0003a104(a, stub_00039ce0(a) == stub_00039ce0(b)); break; case 4: stub_0003a104(a, stub_00039d80(a) == stub_00039d80(b)); break; case 5: stub_0003a104(a, stub_00039e24(a) == stub_00039e24(b)); break; case 6: stub_0003a104(a, stub_00039ec4(a) == stub_00039ec4(b)); break; } return &a; }
