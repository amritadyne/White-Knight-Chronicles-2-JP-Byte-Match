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
static __attribute__((noinline)) void stub_00039fd0(Object* a, u8 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a010(Object* a, u8 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a074(Object* a, u8 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a0cc(Object* a, u8 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a11c(Object* a, u8 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a170(Object* a, u8 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
static __attribute__((noinline)) void stub_0003a1f8(Object* a, u8 b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }
void fn_0003b380(Object* a, u8 b) {
    Kind wanted;
    Kind kind;
    stub_0003a028(&kind, a->kind);
    stub_0003a124(&wanted, 1);
    switch ((u8)stub_0003ac68(&kind, &wanted)) {
    case 0:
        stub_00039fd0(a, b);
        break;
    case 1:
        stub_0003a010(a, b);
        break;
    case 2:
        stub_0003a074(a, b);
        break;
    case 3:
        stub_0003a0cc(a, b);
        break;
    case 4:
        stub_0003a11c(a, b);
        break;
    case 5:
        stub_0003a170(a, b);
        break;
    case 6:
        stub_0003a1f8(a, b);
        break;
    }
}
}
