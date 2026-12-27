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
extern "C" V* fn_0003c0e4(V& a, const V& b) { switch ((u8)stub_0003ac68(a, b)) { case 0: { s8 y = stub_00039b00(b); if (y != 0) stub_00039fe8(a, stub_00039b00(a) / y); else stub_00039fe8(a, 0); } break; case 1: { u8 y = stub_00039ba4(b); if (y != 0) stub_0003a040(a, stub_00039ba4(a) / y); else stub_0003a040(a, 0); } break; case 2: { s16 y = stub_00039c38(b); if (y != 0) stub_0003a08c(a, stub_00039c38(a) / y); else stub_0003a08c(a, 0); } break; case 3: { u16 y = stub_00039ce0(b); if (y != 0) stub_0003a0e0(a, stub_00039ce0(a) / y); else stub_0003a0e0(a, 0); } break; case 4: { s32 y = stub_00039d80(b); if (y != 0) stub_0003a104(a, stub_00039d80(a) / y); else stub_0003a104(a, 0); } break; case 5: { u32 y = stub_00039e24(b); if (y != 0) stub_0003a14c(a, stub_00039e24(a) / y); else stub_0003a15c(a, 0); } break; case 6: { float y = stub_00039ec4(b); if (y != 0) stub_0003a198(a, stub_00039ec4(a) / y); else stub_0003a198(a, 0); } break; } return &a; }
