/* A value read as the kind both sides can be converted to. */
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
static __attribute__((noinline)) void stub_00039fe0(Object* a, u16 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a038(Object* a, u16 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a084(Object* a, u16 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a0b4(Object* a, u16 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a114(Object* a, u16 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a164(Object* a, u16 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a1d0(Object* a, u16 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
void fn_0003b130(Object* a, u16 b) {
    Kind wanted;
    Kind kind;
    stub_0003a028(&kind, a->kind);
    stub_0003a124(&wanted, 3);
    switch ((u8)stub_0003ac68(&kind, &wanted)) {
    case 0:
        stub_00039fe0(a, b);
        break;
    case 1:
        stub_0003a038(a, b);
        break;
    case 2:
        stub_0003a084(a, b);
        break;
    case 3:
        stub_0003a0b4(a, b);
        break;
    case 4:
        stub_0003a114(a, b);
        break;
    case 5:
        stub_0003a164(a, b);
        break;
    case 6:
        stub_0003a1d0(a, b);
        break;
    }
}
}
