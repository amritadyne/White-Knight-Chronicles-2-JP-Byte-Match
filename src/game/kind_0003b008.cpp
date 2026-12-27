/* A value written as the kind both sides can be converted to. */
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
static __attribute__((noinline)) void stub_00039fe8(Object* a, int b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a040(Object* a, int b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a08c(Object* a, int b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a0e0(Object* a, int b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a104(Object* a, int b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a15c(Object* a, int b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a1bc(Object* a, int b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
void fn_0003b008(Object* a, int b) {
    Kind wanted;
    Kind kind;
    stub_0003a028(&kind, a->kind);
    stub_0003a124(&wanted, 4);
    switch ((u8)stub_0003ac68(&kind, &wanted)) {
    case 0:
        stub_00039fe8(a, b);
        break;
    case 1:
        stub_0003a040(a, b);
        break;
    case 2:
        stub_0003a08c(a, b);
        break;
    case 3:
        stub_0003a0e0(a, b);
        break;
    case 4:
        stub_0003a104(a, b);
        break;
    case 5:
        stub_0003a15c(a, b);
        break;
    case 6:
        stub_0003a1bc(a, b);
        break;
    }
}
}
