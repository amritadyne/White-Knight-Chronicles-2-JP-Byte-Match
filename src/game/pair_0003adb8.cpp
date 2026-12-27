#include "wkc2.h"
struct Kind {
    u32 v;
    u32 w;
};
struct Object {
    u8 kind;
};
extern "C" {
static __attribute__((noinline)) void stub_0003a028(Kind* k, u8 v) { __asm__ volatile ("" : : "r"(k), "r"(v)); }
static __attribute__((noinline)) void stub_0003a124(Kind* k, int v) { __asm__ volatile ("" : : "r"(k), "r"(v)); }
static __attribute__((noinline)) int stub_0003ac68(const Kind* a, const Kind* b) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a), "r"(b)); return r; }
static __attribute__((noinline)) void stub_00039ff8(Object* a, float b) { __asm__ volatile ("" : : "r"(a), "f"(b)); }
static __attribute__((noinline)) void stub_0003a050(Object* a, float b) { __asm__ volatile ("" : : "r"(a), "f"(b)); }
static __attribute__((noinline)) void stub_0003a09c(Object* a, float b) { __asm__ volatile ("" : : "r"(a), "f"(b)); }
static __attribute__((noinline)) void stub_0003a0f0(Object* a, float b) { __asm__ volatile ("" : : "r"(a), "f"(b)); }
static __attribute__((noinline)) void stub_0003a134(Object* a, float b) { __asm__ volatile ("" : : "r"(a), "f"(b)); }
static __attribute__((noinline)) void stub_0003a184(Object* a, float b) { __asm__ volatile ("" : : "r"(a), "f"(b)); }
static __attribute__((noinline)) void stub_0003a198(Object* a, float b) { __asm__ volatile ("" : : "r"(a), "f"(b)); }
extern "C" void fn_0003adb8(Object* a, float b) {
    Kind wanted;
    Kind kind;
    stub_0003a028(&kind, a->kind);
    stub_0003a124(&wanted, 6);
    switch ((u8)stub_0003ac68(&kind, &wanted)) {
    case 0:
        stub_00039ff8(a, b);
        break;
    case 1:
        stub_0003a050(a, b);
        break;
    case 2:
        stub_0003a09c(a, b);
        break;
    case 3:
        stub_0003a0f0(a, b);
        break;
    case 4:
        stub_0003a134(a, b);
        break;
    case 5:
        stub_0003a184(a, b);
        break;
    case 6:
        stub_0003a198(a, b);
        break;
    }
}
}

